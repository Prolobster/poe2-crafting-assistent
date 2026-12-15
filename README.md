# PoE2 Crafting Assistant

**English** | [Deutsch](README.de.md)

A crafting assistant for **Path of Exile 2 (version 1.0)** that runs entirely in your browser. Copy an item in game with Ctrl+Alt+C, paste it, and see in seconds whether it fits your build, whether it beats what you are wearing and the cheapest way to improve it.

**Open the app:** https://prolobster.github.io/poe2-crafting-assistent/

No install, no account, no tracking, no ads. Works with the English and German game client.

## Versions

| Version | Where | AI features |
|---|---|---|
| **Web** | [GitHub Pages](https://prolobster.github.io/poe2-crafting-assistent/) | No |
| **claude.ai** | [claude.ai app](https://claude.ai/artifact/LW3s6SDatWdTwJUidu8U1p) | Yes (via Claude, in your own copy) |

The web version is rebuilt automatically on every approved change to `main`. Everything except the AI features works there.

## Features

- **My Build:** set which mods matter per slot, or paste a build guide (e.g. from mobalytics) and let the AI read it (claude.ai version). An example Lightning Arrow bow build is preset.
- **Item check:** paste, pick from dropdowns or dictate an item. Every mod is marked as fits, okay or useless, with a score from 0 to 100, open prefix and suffix slots and crafting tips.
- **Compared to your gear:** save what you wear once, and every new item is compared against it (rings against your weaker ring). Resistance and attribute totals, charm planner, flasks.
- **"What instead?":** which mods could still roll on this exact base that would be better for your build.
- **Crafting plan and probabilities:** pick a target mod and get the steps with orbs and omens, the chance and a rough cost. Covers Exalted, Chaos, essences, bones, omens and the 1.0 methods.
- **Price check and trade:** builds search links for the official trade site and loosens the search step by step. Helper for the in-game market.
- **Loot filter:** rules to paste on top of NeverSink.
- **Leveling helper:** which mods are possible at your current level.
- **Languages:** English, German, Spanish, French, Simplified Chinese.

Full guide (German): [docs/ANLEITUNG.md](docs/ANLEITUNG.md).

## Limits

- No live prices. The app builds the trade search and works with offers you paste.
- Crafting chances assume equal mod weights, because the real weights are not published. Treat them as estimates.
- The app never touches the game client. It only reads text you paste.

## Privacy

No account, no login, no tracking. Builds, items and settings stay in your browser (`localStorage`). A profile code moves your profile to another device.

No cookies, no analytics, no third-party connections on load: the fonts (Cinzel, Inter, SIL Open Font License) live in `app/fonts/`. Full details are in the app under "Privacy and contact" at the bottom.

## Repository layout

```
app/            The app (static page, no build step)
  index.html    UI, logic and crafting data (JSON block id="db")
  i18n.js       UI texts in all languages, key = German text
  gloss.js      Beginner tooltips
  mods.json     Base types and mod pools per item class
  de.json       German mod texts
  trade.json    Trade stat IDs
  thumb.jpg     Preview image
tools/          Converters that build mods.json, de.json and trade.json
docs/           Player guide and third-party notices
```

### Run locally

```bash
cd app
python3 -m http.server 8000
# then open http://localhost:8000
```

The page needs a web server because `mods.json` is loaded with `fetch`.

### Rebuild mods.json

`mods.json` comes from the data of [Path of Building PoE2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) (`src/Data`). The converter reads the Lua files as text only:

```bash
python3 tools/conv.py <PathOfBuilding-PoE2>/src/Data app/mods.json
```

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first (German). In short: report bugs and ideas as an issue, submit changes as a pull request with a reason. Nothing reaches `main` before the maintainer approves it. Issues and pull requests in English are fine.

## Roadmap

- [ ] Test the trade search against the 1.0 trade site
- [ ] Price check with live offers fetched by a small server instead of pasted
- [ ] **Own website with AI** (later), with three options players can choose from:
  1. **Browser model:** a free AI model running locally in the browser. No key, no server, enough for simple tasks.
  2. **Your own API key:** players enter their own key and pay for their own use. The key stays in the browser.
  3. **Server proxy:** requests go through a server with the operator's key, with a daily limit per user, funded by voluntary donations. When the budget is empty, option 1 takes over.

## Notes

This is a fan project and is not affiliated with or endorsed by Grinding Gear Games. Path of Exile is a trademark of Grinding Gear Games. Mod and base data come from Path of Building PoE2 (MIT license). German mod texts and trade stat IDs come from Exiled-Exchange-2 (MIT license), see [docs/THIRD_PARTY.md](docs/THIRD_PARTY.md). Crafting probabilities are estimates, because the real mod weights are not published.

## License

MIT, see [LICENSE](LICENSE).

Maintainer: [@Prolobster](https://github.com/Prolobster)
