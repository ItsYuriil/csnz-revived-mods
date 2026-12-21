# Mods for Counter-Strike Nexon: Revived

The list of mods players see in the launcher: **Mods > Get more mods**
(in versions newer than v1.1.84).

The list has the mods of [our space on GameBanana](https://gamebanana.com/games/26744) and the ones in [`mods/`](mods): examples, maps
whose licence allows sharing them, and links to files in other players' own repositories. This is a fan project, not connected with
Nexon, Valve or any mod's author.

## Put your mod here

**[The guide](GUIDE.md)** explains every step, from an empty folder to the launcher's list. In short: pack it in the launcher
(**Mods**, your mod, **Share...**), rename the file to `.zip` and [publish it on GameBanana](https://gamebanana.com/mods/add?gameid=26744).

Step-by-step tutorials, with pictures:

- [Your First Mod, from Folder to GameBanana](https://gamebanana.com/tuts/20623)
- [Make Your Own Weapon with mod.json](https://gamebanana.com/tuts/20624)
- [Characters, Accessories and Pets](https://gamebanana.com/tuts/20625)
- [Add a Map: from CS 1.6 or Made from Scratch](https://gamebanana.com/tuts/20626)
- [Weapon Skins and Replacing the Game's Files](https://gamebanana.com/tuts/20627)

## Examples to start from

- [**Example mod**](example): the smallest one, a song for the lobby and its icon, with all its files here.
- [**Five Reborn: Prison of the Dead**](https://gamebanana.com/mods/760334): a **Counter-Strike 1.6 map brought to this
  game**, with its models, sounds, sprites and textures, its picture, and a navigation mesh for the bots. Install it from the
  launcher's list and open its folder to see how it's laid out. [How to bring a map from 1.6](GUIDE.md#a-map-from-counter-strike-16).
- [**Example Weapon Pack**](https://gamebanana.com/mods/760333) ([its mod.json](example-weapons/mod.json)): a laser, a rocket launcher, a flamethrower, a rifle with a grenade launcher, special
  grenades, a character, accessories and a pet, in one commented `mod.json`. It comes turned off: turn it on in your **Mods**
  window to try them.

## Find a mod by its tags

The search box in the launcher's list finds tags too: write `zombie` or `maps`. Here, each request has its tags as
[labels](../../labels): click one to see the mods that have it.

## Report a mod or ask for its removal

[Report it here](../../issues/new?template=report.yml). See [how removals work](RULES.md#removals).

## How it works

- The list keeps the file's SHA-256. The launcher only installs the exact file that was checked: if its author changes it
  without asking again, the launcher refuses it.
- The launcher never takes programs or scripts out of a mod, only maps, textures, models, sounds, music and settings.
- Being on the list isn't a guarantee. The author of each mod is responsible for it.

### For maintainers

- Label a request `approved` to list it. Look at its report, files and music before.
- Label any issue that names a mod `remove` to take it off the list.
- `blocked.json` has the accounts that can't list mods any more.
