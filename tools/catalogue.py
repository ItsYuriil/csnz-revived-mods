"""The catalogue's tool. Standard library only; run from the repository's folder.

  catalogue.py check  <event.json> <report.md> [labels]     look at a mod sent in an issue, write what it holds and its labels
  catalogue.py add    <event.json> <report.md> <comments>   the issue was approved: list it, if it's still what was checked
  catalogue.py remove <event.json> <report.md>              take the mod an issue names off the list
  catalogue.py index                                        check every entry and write index.json again

Exit codes: 0 done, 1 refused (the report says why). Everything in an issue and in a mod's file is a stranger's: it's only
read, never run, and goes into the report inside code blocks.
"""
import datetime, hashlib, io, json, os, re, sys, tempfile, urllib.request, zipfile

ALLOWED = {".json", ".md", ".txt", ".bsp", ".nav", ".wad", ".mdl", ".seq", ".spr", ".wav", ".mp3", ".tga", ".bmp", ".png", ".jpg", ".jpeg", ".map", ".rmf", ".jmf"}
ROOTS = {"maps", "models", "sound", "sprites", "gfx", "overviews", "music"}
MAX_FILE, MAX_OUT, MAX_FILES = 500 << 20, 2 << 30, 20000
LINK = re.compile(r"https://github\.com/([A-Za-z0-9-]{1,39})/([A-Za-z0-9._-]{1,100})/releases/download/([A-Za-z0-9._+-]{1,100})/([A-Za-z0-9._+-]{1,150}\.(?:csnzmod|zip))")
# what can be chosen under Tags in the form (.github/ISSUE_TEMPLATE/submit.yml), and the tags a mod's files give by themselves
TAGS = ["Zombie", "Scenario", "Deathmatch", "Classic", "Melee", "Skins", "Characters", "Interface", "Anime", "Horror", "Funny", "Realistic", "Holiday", "Remake"]
KINDS = ["Maps", "Weapons", "Music", "Models", "Sounds", "Sprites", "Textures"]
MARK = re.compile(r"checked: ([0-9a-f]{64})")


class Refused(Exception):
    pass


def clean(text, most):
    """One line of plain text: no control characters, nothing that changes the direction of the text."""
    text = "".join(c if c.isprintable() else " " for c in text or "")
    return re.sub(r"\s+", " ", text).strip()[:most]


def fields(body):
    """The answers of an issue form: '### Question', then the answer. The first answer to a question counts."""
    out, at = {}, None
    for line in (body or "").replace("\r", "").split("\n"):
        if line.startswith("### "):
            at = line[4:].strip()
            at = None if at in out else at
            if at:
                out[at] = []
        elif at:
            out[at].append(line)
    out = {k: "\n".join(v).strip() for k, v in out.items()}
    return {k: "" if v == "_No response_" else v for k, v in out.items()}


def mod_id(text):
    i = clean(text, 60).lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,39}", i):
        raise Refused("The mod's id has to be 2 to 40 letters, digits and dashes, for example `my-first-map`.")
    return i


def new_id(name, by, link):
    """The mod's id, when the request doesn't say one: the one its author's mod already has (the same file name in the same
    repository, or the same name), or a new one made of its name."""
    i = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40].strip("-")
    if len(i) < 2:  # (a name in another alphabet)
        i = re.sub(r"[^a-z0-9]+", "-", (link.group(2) + "-" + by).lower()).strip("-")[:40].strip("-")
    for f in sorted(os.listdir("mods")):
        e = load(os.path.join("mods", f)) if f.endswith(".json") else None
        if e and e["author"].lower() == by.lower():
            was = LINK.fullmatch(e["url"])
            if was and (was.group(2).lower(), was.group(4).lower()) == (link.group(2).lower(), link.group(4).lower()):
                return e["id"]
    old = load(entry_file(i))
    if old and old["author"].lower() != by.lower():
        tail = "-" + re.sub(r"[^a-z0-9]+", "-", by.lower()).strip("-")[:20]
        i = i[:40 - len(tail)].strip("-") + tail
    return mod_id(i)


def entry_file(i):
    return os.path.join("mods", i + ".json")


def load(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def download(url):
    sha, size = hashlib.sha256(), 0
    out = tempfile.TemporaryFile()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "mods-catalogue"})
        with urllib.request.urlopen(req, timeout=60) as r:
            while True:
                part = r.read(1 << 20)
                if not part:
                    break
                size += len(part)
                if size > MAX_FILE:
                    raise Refused("The file is bigger than %d MB." % (MAX_FILE >> 20))
                sha.update(part)
                out.write(part)
    except OSError as e:
        out.close()
        raise Refused("The file couldn't be downloaded (%s). Is the release published and its repository public?" % clean(str(e), 120))
    except Refused:
        out.close()
        raise
    out.seek(0)
    return out, size, sha.hexdigest()


def song(data):
    """The artist and title an MP3 says it has: a hint of commercial music."""
    if data[:3] != b"ID3" or len(data) < 20 or data[3] not in (3, 4):
        return ""
    found, at = {}, 10
    while at + 10 < len(data) and data[at:at + 4].strip(b"\0"):
        name, n = data[at:at + 4], data[at + 4:at + 8]
        size = int.from_bytes(n, "big") if data[3] == 3 else (n[0] & 127) << 21 | (n[1] & 127) << 14 | (n[2] & 127) << 7 | n[3] & 127
        if name in (b"TPE1", b"TIT2") and 1 < size < 2000:
            raw = data[at + 11:at + 10 + size]
            found[name] = clean(raw.decode(["latin1", "utf-16", "utf-16-be", "utf-8"][min(data[at + 10], 3)], "replace").strip("\0\ufeff"), 80)
        at += 10 + size
    return " - ".join(found[k] for k in (b"TPE1", b"TIT2") if found.get(k))


def inspect(f):
    """What the mod holds, by the launcher's own rules (launcher/Mods.cs)."""
    try:
        z = zipfile.ZipFile(f)
        infos = [i for i in z.infolist() if not i.is_dir()]
    except (zipfile.BadZipFile, ValueError, NotImplementedError) as e:
        raise Refused("The file isn't a mod: it can't be read as a .csnzmod or .zip (%s)." % clean(str(e), 100))
    if len(infos) > MAX_FILES or sum(i.file_size for i in infos) > MAX_OUT:
        raise Refused("The file holds too much for a mod.")
    names = [i.filename.replace("\\", "/") for i in infos]
    bad = [n for n in names if n.startswith("/") or ":" in n or ".." in n.split("/")]
    if bad:
        raise Refused("The file has names that leave the mod's folder.")
    jsons = sorted((n for n in names if n.split("/")[-1].lower() == "mod.json"), key=lambda n: n.count("/"))
    if not jsons:
        raise Refused("There's no `mod.json` in it. Pack the mod with the launcher: Mods > Share...")
    top = jsons[0][:-len("mod.json")]
    info = infos[names.index(jsons[0])]
    if info.file_size > 1 << 20:
        raise Refused("Its `mod.json` is too big.")
    try:
        text = z.read(info).decode("utf-8-sig")
        about = json.loads(re.sub(r'("(?:[^"\\]|\\.)*")|//[^\r\n]*', lambda m: m.group(1) or "", text))
        assert isinstance(about, dict)
    except Exception as e:
        raise Refused("Its `mod.json` can't be read (%s)." % clean(str(e), 100))
    holds = {"maps": 0, "weapons": len(about["weapons"]) if isinstance(about.get("weapons"), list) else 0, "songs": 0, "files": 0}
    left, songs, inside, kinds = [], [], 0, set()
    for i, n in zip(infos, names):
        rel = n[len(top):] if n.startswith(top) else n
        ext = os.path.splitext(n)[1].lower()
        if ext not in ALLOWED or not n.startswith(top) and ext != ".wad":
            left.append(n)
            continue
        holds["files"] += 1
        inside += rel.split("/")[0].lower() in ROOTS or ext in (".wad", ".bsp")
        kinds.add({".mdl": "Models", ".spr": "Sprites", ".wad": "Textures"}.get(ext) or ("Sounds" if ext in (".wav", ".mp3") and rel.lower().startswith("sound/") else ""))
        if ext == ".bsp":
            holds["maps"] += 1
        if ext == ".mp3":
            holds["songs"] += rel.lower().startswith("music/")
            try:
                with z.open(i) as s:
                    songs.append((n, song(s.read(1 << 16))))
            except Exception:
                raise Refused("`%s` in it is damaged." % clean(n, 100).replace("`", ""))
    if not inside and not holds["weapons"]:
        raise Refused("It has no maps, models, sound, sprites, gfx or music folder and no weapons.")
    # its labels, as the launcher gives them: what it adds, then its author's own ("tags" in mod.json)
    tags = [t for t, n in (("Maps", holds["maps"]), ("Weapons", holds["weapons"]), ("Music", holds["songs"])) if n]
    tags += [t for t in ("Models", "Sounds", "Sprites", "Textures") if t in kinds]
    own = about.get("tags")
    for t in own if isinstance(own, list) else []:
        t = clean(t, 21) if isinstance(t, str) else ""
        if 0 < len(t) <= 20 and t.lower() not in (x.lower() for x in tags) and len(tags) < 12:
            tags.append(t)
    return about, holds, tags, names, left, songs


def request(event):
    """The mod an issue asks to list: its entry and what to tell the one who looks at it."""
    issue = event["issue"]
    by, f = issue["user"]["login"], fields(issue["body"])
    blocked = load("blocked.json", [])
    if by.lower() in (b.lower() for b in blocked):
        raise Refused("This account can't list mods here.")
    link = LINK.fullmatch(f.get("File link", "").strip())
    if not link:
        raise Refused("The file has to be in a release of your own GitHub repository: `https://github.com/you/your-mod/releases/download/v1.0/your-mod.csnzmod`")
    if link.group(1).lower() != by.lower():
        raise Refused("The file has to be in a repository of the account that sends it (`%s`)." % by)
    file, size, sha = download(link.group(0))
    with file:
        about, holds, tags, names, left, songs = inspect(file)
    # only the link is asked for: the rest comes from the mod (older requests say more, and that counts first)
    said = lambda field, key, most: clean(f.get(field), most) or clean(about[key] if isinstance(about.get(key), str) else "", most)
    name = said("Name", "name", 60) or clean(re.sub(r"[-_.]+", " ", os.path.splitext(link.group(4))[0]), 60) or "Mod"
    version = said("Version", "version", 20) or clean(re.sub(r"^[vV](?=\d)", "", link.group(3)), 20)
    i = mod_id(f["Mod id"]) if f.get("Mod id") else new_id(name, by, link)
    old = load(entry_file(i))
    if old and old["author"].lower() != by.lower():
        raise Refused("There's already a mod with the id `%s`, by someone else. Choose another." % i)
    chosen = {t.strip().lower() for t in f.get("Tags", "").split(",")}
    own = [t for t in tags if t not in KINDS and t.lower() not in (x.lower() for x in TAGS)]
    asked = chosen | {t.lower() for t in tags}
    tags = ([t for t in KINDS if t in tags] + [t for t in TAGS if t.lower() in asked] + own)[:12]
    e = {"id": i, "name": name, "author": by, "version": version, "description": said("Description", "description", 400),
         "url": link.group(0), "page": "https://github.com/%s/%s" % link.group(1, 2), "size": size, "sha256": sha, "holds": holds, "tags": tags,
         "issue": issue["number"], "updated": datetime.date.today().isoformat()}
    return e, old, names, left, songs


def seal(event, entry):
    """Says it's the same request and the same file: an edit after the check makes it another."""
    return hashlib.sha256((entry["sha256"] + "\n" + (event["issue"]["body"] or "")).encode("utf-8")).hexdigest()


def block(lines):
    return "```text\n" + "\n".join(clean(str(l), 200).replace("`", "'") for l in lines) + "\n```"


def report(event, e, old, names, left, songs):
    out = ["**%s** of `%s`, ready for someone to look at." % ("New version" if old else "New mod", e["id"]), "",
           block(["%s %s, by %s" % (e["name"], e["version"], e["author"]), "%.1f MB, sha256 %s" % (e["size"] / 1048576, e["sha256"]),
                  ", ".join("%s: %d" % kv for kv in e["holds"].items()), "tags: " + ", ".join(e["tags"])]), "",
           "<details><summary>Files</summary>", "", block(names[:400] + (["... and %d more" % (len(names) - 400)] if len(names) > 400 else [])), "", "</details>"]
    if left:
        out += ["", "**Not a mod's kind of file** (the launcher leaves them out):", "", block(left[:50])]
    if songs:
        out += ["", "**Music**:", "", block("%s: %s" % (n, s or "no artist or title in the file") for n, s in songs[:100])]
    out += ["", "A maintainer who adds the label `approved` lists it. Editing the request or the file after this asks for a new check.", "",
            "checked: " + seal(event, e)]
    return "\n".join(out)


def labels(event, tags):
    """The issue's labels: the known tags to put on and those to take off, a line each. Never a word of the author's own."""
    known = KINDS + TAGS
    has = {l["name"] for l in event["issue"].get("labels", [])}
    want = [t for t in known if t in tags]
    return "%s\n%s\n" % (",".join(t for t in want if t not in has), ",".join(t for t in known if t in has and t not in want))


def index():
    mods = []
    for f in sorted(os.listdir("mods")):
        if not f.endswith(".json"):
            continue
        e = load(os.path.join("mods", f))
        link = LINK.fullmatch(e["url"])
        assert mod_id(e["id"]) + ".json" == f, f + ": its id isn't its file's name"
        assert link and re.fullmatch("[0-9a-f]{64}", e["sha256"]) and 0 < e["size"] <= MAX_FILE, f + ": a wrong link, sha256 or size"
        mods.append({k: e[k] for k in ("id", "name", "author", "version", "description", "url", "page", "size", "sha256", "holds", "tags", "updated") if k in e})
    mods.sort(key=lambda m: (m["updated"], m["id"]), reverse=True)
    # moved.json: the entries that have a page on GameBanana now, id -> its number there. The launcher (2.0.3 and newer) shows that one instead
    moved = load("moved.json", {})
    assert all(mod_id(k) and re.fullmatch("[1-9][0-9]{0,9}", str(v)) for k, v in moved.items()), "moved.json: a wrong id or number"
    save("index.json", {"format": 1, "mods": mods, "removed": sorted(set(load("removed.json", [])) - {m["id"] for m in mods}), "moved": moved})
    return len(mods)


def main(a):
    if a[0] == "index":
        print("%d mods" % index())
        return 0
    event = load(a[1])
    code = 0
    try:
        if a[0] == "remove":
            i = mod_id(fields(event["issue"]["body"]).get("Mod id"))
            if not os.path.exists(entry_file(i)):
                raise Refused("There's no mod `%s` on the list." % i)
            os.remove(entry_file(i))
            save("removed.json", sorted(set(load("removed.json", [])) | {i}))
            index()
            text = "`%s` is off the list. The launcher stops offering it and updating it within minutes." % i
        else:
            found = request(event)
            text = report(event, *found)
            if a[0] == "check" and len(a) > 3:
                with open(a[3], "w", encoding="utf-8", newline="\n") as f:
                    f.write(labels(event, found[0]["tags"]))
            if a[0] == "add":
                seals = [m for c in load(a[3]) if c["user"]["login"] == "github-actions[bot]" for m in MARK.findall(c["body"])]
                if not seals or seals[-1] != seal(event, found[0]):
                    code, text = 1, "**The request or its file changed since it was checked: not listed.** This is what it is now; add `approved` again after looking at it.\n\n" + text
                else:
                    e = found[0]
                    save(entry_file(e["id"]), e)
                    save("removed.json", sorted(set(load("removed.json", [])) - {e["id"]}))
                    index()
                    text = "`%s` %s is on the list. Players see it in the launcher within minutes: Mods > Get more mods" % (e["id"], e["version"].replace("`", ""))
    except Refused as r:
        code, text = 1, "**Not possible yet.** %s\n\nEdit the request above and it's checked again." % r
    with open(a[2], "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(text)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
