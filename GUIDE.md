# How to make a mod and share it

You need a version of Counter-Strike Nexon: Revived with the **Mods** button in its launcher (newer than v1.1.84).

The [`example`](example) folder is a whole mod: one song for the lobby, and its icon. It was made and listed with the steps below, and
you can see [its first request](../../issues/1) and [the one for its new version](../../issues/2).

## 1. Make the mod

In the launcher, **Mods > New mod...** asks for a name and opens the new mod's folder. A mod is a folder with
everything it needs inside, laid out like the game's own files:

```text
My mod\
  mod.json            its name, author, version, description and tags
  icon.png            its picture in the launcher's list, a square one is best
  maps\               Counter-Strike 1.6 maps (.bsp), with their .nav, .txt and picture (.png or .jpg)
  music\Lobby\        MP3 songs for the lobby, one at random each time
  models\  sound\  sprites\  gfx\  overviews\
  *.wad               the textures your maps use
```

Put in only what your mod uses, and fill in `mod.json` with a text editor. This is the example's:

```json
{
  "name": "Example mod",
  "author": "ItsYuri",
  "version": "1.1",
  "description": "A small example: one song for the lobby, and an icon.",
  "created": "2026-12-19",
  "tags": ["example"]
}
```

**Edit details** in the mods window opens `mod.json`, and **Choose an icon...** makes the icon from any picture of yours. The
launcher labels the mod by itself with what it adds (maps, weapons, music...). `tags` adds labels of your own, up to six, for
example `["zombie", "night"]`.

### A song

Put an `.mp3` in `music\Lobby`, like the example does. To replace one of the game's tracks instead, name your file
like that track (the `.mp3` files in the game's `Bin` folder) and put it in `music`, for example
`music\Zombi_Ambience.mp3`.

### A map

Put `de_mymap.bsp` in `maps`, and its `.wad` files in the mod's folder if it uses any the game doesn't have. A picture
called `de_mymap.png` next to the map is shown in the room window. To choose its title, players and modes, add this to
`mod.json`:

```json
"maps": {
  "de_mymap": { "name": "My Map", "description": "A short text.", "players": 20, "modes": [0, 1, 2, 3] }
}
```

`Mods\README.txt` in the game's folder lists the modes' numbers. Bots need a navigation mesh: **More > Navigation mesh
editor...**, choose your map, **Generate**, **Save**. To make a map from nothing, use the launcher's
**Map Editor** button: [the mapping guide](https://github.com/ElSerbe/Counter-Strike-Nexon-Revived/blob/main/mod/tools/hammer/MAPPING.md)
explains every step.

### A map from Counter-Strike 1.6

Most 1.6 maps work as they are. [Five Reborn: Prison of the Dead](../../releases/tag/prison-of-the-dead-v1.0) is one, to
copy from:

1. Check its licence, or ask its author. "No derivatives" means that the `.bsp` has to stay as the author made it.
2. Drop the map's folder on the **Mods** window, with everything that came with it (`maps`, `models`, `sound`, `sprites`, `gfx`,
   the `.wad` files). If it's a `.rar` or a `.7z`, extract it first.
   In v1.1.87 and older, press **New mod...** and copy those folders into it yourself.
3. In **Map Editor**, press **Check the maps**: it says which files the map asks for that are missing, and whether it's wider than the game takes.
4. Add a picture, `maps\the_map.png`, and its title, players and modes in `mod.json`, as above.
5. Make the bots' navigation mesh. Without one, bots can't find their way.
6. Play it once with bots before you share it, and name the map's author and its licence in the `description`.

### A weapon, a character, an accessory or a pet

Guns, rocket launchers, lasers, flamethrowers, grenades, knives, player models, hats, wings, pets: models go in `models`,
sounds in `sound`, and what each one does in `mod.json`.
[Every setting, with examples, is here](https://github.com/ElSerbe/Counter-Strike-Nexon-Revived/blob/main/mod/tools/botassist/mods/README.md).

- The mod **Examples** has one of each to try and to copy from, with a comment on each. It's in your **Mods** window, or in
  **Get more mods**. [Its `mod.json` can be read here too](example-weapons/mod.json).
- `"startsOff": true` in a `mod.json` makes the launcher install the mod turned off (in versions newer than v1.1.87).
- To balance a weapon for the zombie modes there are two optional settings: `zombieDamage`, its damage to zombies, and
  `balancedDamage`, the same in rooms with the weapon balance on.
- If you have a weapon or a player model made for Counter-Strike 1.6, drop its `.zip` or folder on the **Mods** window, and
  the launcher makes the mod: as new weapons next to the game's, or in place of them, as you choose. If it isn't yours,
  ask its author before you share it.

They are in your inventory, like the game's own: put them on there, or buy the weapons in a match. `/mods` in the chat has them all too. An `"icon"` (a .png of the mod, 235 x 81) gives each its own picture.

### Try it

Turn the mod on in the **Mods** window and press Play. Changes are taken each time you press Play. If something is missing
in the game, the launcher's Activity tab says which files it left out and why.

## 2. Pack it

**Mods**, your mod, **Share...** makes a `.csnzmod` file. Give the file a name with only letters, digits,
dots and dashes, for example `my-mod.csnzmod`: the list doesn't take spaces in links.

## 3. Put the file on GitHub

The list only has links, so the file stays in your own account. You need a [GitHub account](https://github.com/signup)
(it's free).

1. Make a [new repository](https://github.com/new). Any name works, for example `my-mod`. It has to be **Public**.
   Tick **Add a README file**, because a repository with nothing in it can't have releases.
2. On the repository's page, click **Releases**, then **Create a new release**.
3. In **Choose a tag**, write `v1.0` and choose **Create new tag**.
4. Drag your `.csnzmod` file to the box for files, and wait until it has finished uploading.
5. Click **Publish release**.
6. In the release, right-click your file and copy its link. It looks like this:
   `https://github.com/you/my-mod/releases/download/v1.0/my-mod.csnzmod`

## 4. Ask for it to be listed

[Fill in the form](../../issues/new?template=submit.yml). Only the link is needed (these are the [rules](RULES.md)):

| Question | What to write |
|---|---|
| File link | the link from step 3 |
| Tags | optional: choose the ones that fit, so players find your mod |
| Description | optional: if it's empty, the one in your `mod.json` is used |

The name and the version come from your `mod.json`. Tags like Maps, Weapons or Music are added by themselves.

In a minute or two an answer says whether something has to be fixed. If so, edit your request and it's checked again. Then
a person looks at it, and once it's approved, players see it in the launcher.

**Don't replace the file afterwards.** The launcher only installs the exact file that was checked.

## A new version

1. Raise `version` in `mod.json` and pack it again.
2. Make a **new release** in your repository, for example `v1.1`.
3. Send the form again with the new link. Keep the same name for the mod or for its file, so the list knows it's the same one.

Players who have the mod get the new version the next time they open the launcher.

## Take it off the list

[Report it](../../issues/new?template=report.yml) with your own account and choose "I'm its author and want it off the
list".
