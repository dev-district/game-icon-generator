<div align="center">

<a href="https://devdistrict.xyz"><img src="https://raw.githubusercontent.com/dev-district/roblox-sound-engineer/main/assets/dev-district-logo.png" width="420" alt="Dev District" /></a>

# Game Icon Generator

</div>

Game Icon Generator is a professional game icon and logo skill for Roblox games, by [Dev District](https://devdistrict.xyz).

Give this skill to your AI assistant and it creates original Roblox-style and arcade game logos: glossy 3D title lettering, transparent PNG wordmarks, and square game icons that stay readable at thumbnail size.

## Examples

| Holster | Head Tap | Dev District |
| --- | --- | --- |
| <img src="assets/examples/example-holster.png" width="260" alt="Holster example game icon" /> | <img src="assets/examples/example-headtap.png" width="260" alt="Head Tap example game icon" /> | <img src="assets/examples/example-devdistrict.png" width="260" alt="Dev District example game icon" /> |

## How it works

1. Locks the exact title, format, and style first: square icon or wide wordmark, with the spelling confirmed before any art is made.
2. Directs the art from the bundled reference sheets in `assets/`, favouring stacked, nested, readable title lettering.
3. Builds glossy 3D lettering with a transparent background, using the prompt workshop in `references/`.
4. Revises like a professional: spelling, silhouette, margins, and transparency are checked on every pass.
5. Finishes and verifies the PNG locally with `scripts/check_png.py`, including transparency and square-size checks.

## Use it

Copy this repository into your agent skills directory (`SKILL.md` sits at the root, with `agents/`, `references/`, `scripts/`, and `assets/` alongside it), then ask your agent for a game logo or icon with the exact title, for example:

> Make a transparent square game icon for "Pull a Meteor", glossy 3D lettering, no background.

## What's included

- `SKILL.md`: main skill instructions
- `agents/`: agent configuration
- `references/`: art direction, prompt workshop, revision and delivery checks
- `assets/`: reference sheets and finished examples, including `assets/examples/`
- `scripts/check_png.py`: local transparency and square-size checker

## Credit

Made by Dev District. We build tools and games for Roblox creators.

- Website: https://devdistrict.xyz
- Discord: https://discord.gg/devdistrict
