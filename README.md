# Mods for Counter-Strike Nexon: Revived

The list of mods players see in the launcher: **More > Mods... > Get more mods...**
(in versions newer than v1.1.84).

This repository holds no mods, only an [example](example) to start from. Each entry in [`mods/`](mods) is a description and a link to a file its author keeps
in their own GitHub repository. This is a fan project, not connected with Nexon, Valve or any mod's author.

## Put your mod here

**[The guide](GUIDE.md)** explains every step, from an empty folder to the launcher's list. In short:

1. Pack it in the launcher: **More > Mods... > Share...**
2. Publish the `.csnzmod` file in a release of a public repository of your own.
3. [Open a request](../../issues/new?template=submit.yml). It's checked automatically and then a person looks at it.

For a new version, open another request with the same mod id. Read the [rules](RULES.md) first.

## Report a mod or ask for its removal

[Report it here](../../issues/new?template=report.yml). See [how removals work](RULES.md#removals).

## How it works

- The list keeps the file's SHA-256. The launcher only installs the exact file that was checked: if its author changes it
  without asking again, the launcher refuses it.
- The launcher never takes programs or scripts out of a mod, only maps, textures, models, sounds, music and settings.
- Being on the list isn't a guarantee. The author of each mod is responsible for it.

### For maintainers

- Label a request `approved` to list it. Look at its report, credits, files and music before.
- Label any issue that names a mod `remove` to take it off the list.
- `blocked.json` has the accounts that can't list mods any more.
