# Mods for Counter-Strike Nexon: Revived

The list of mods players see in the launcher: **Mods > Get more mods**
(in versions newer than v1.1.84).

Each entry in [`mods/`](mods) is a description and a link to a file, which players keep in their own GitHub repositories.
This one only has examples and, in its [releases](../../releases), maps whose licence allows sharing them. This is a fan project, not connected with Nexon, Valve or any mod's author.

## Put your mod here

**[The guide](GUIDE.md)** explains every step, from an empty folder to the launcher's list. In short:

1. Pack it in the launcher: **Mods**, your mod, **Share...**
2. Publish the `.csnzmod` file in a release of a public repository of your own.
3. [Paste its link here](../../issues/new?template=submit.yml) and choose some tags. It's checked automatically and then a person looks at it.

For a new version, send the new link the same way. These are the [rules](RULES.md).

## Examples to start from

- [**Example mod**](example): the smallest one, a song for the lobby and its icon, with all its files here.
- [**Five Reborn: Prison of the Dead**](../../releases/tag/prison-of-the-dead-v1.0): a **Counter-Strike 1.6 map brought to this
  game**, with its models, sounds, sprites and textures, its picture, and a navigation mesh for the bots. Install it from the
  launcher's list and open its folder to see how it's laid out. [How to bring a map from 1.6](GUIDE.md#a-map-from-counter-strike-16).
- [**Examples**](example-weapons/mod.json): a laser, a rocket launcher, a flamethrower, a rifle with a grenade launcher, special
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
