<p align="center"><img alt="Free plugins for any AI tool: Wazifa, AI Creator Studio, AI Project Setup" src="assets/readme-hero.png" width="100%"></p>

<p align="center"><a href="#install"><b>Install</b></a> · <a href="#for-ai-assistants">For AI assistants</a> · <a href="README.ar.md"><b>بالعربي</b></a></p>

# Plugins by itsmahmoodfathi

Free, open source plugins that teach your AI tool a real job. This page is the catalog: add it once, then pick what you need.

| | Plugin | What it does | Start by saying |
|---|---|---|---|
| <a href="https://github.com/itsmahmoodfathi/wazifa"><img src="https://github.com/itsmahmoodfathi/wazifa/raw/main/assets/icon.png" width="56" alt=""></a> | [**Wazifa**](https://github.com/itsmahmoodfathi/wazifa) | Find a job in Egypt and the Gulf, with a CV made for each one | "set up my job search" |
| <a href="https://github.com/itsmahmoodfathi/ai-creator-studio"><img src="https://github.com/itsmahmoodfathi/ai-creator-studio/raw/main/assets/icon.png" width="56" alt=""></a> | [**AI Creator Studio**](https://github.com/itsmahmoodfathi/ai-creator-studio) | Turn your voice into a finished video, a carousel and posts | "set up my studio" |
| <a href="https://github.com/itsmahmoodfathi/ai-project-setup"><img src="https://github.com/itsmahmoodfathi/ai-project-setup/raw/main/assets/icon.png" width="56" alt=""></a> | [**AI Project Setup**](https://github.com/itsmahmoodfathi/ai-project-setup) | Your AI remembers the rules and the next step, in any tool | "set up this project" |

Each plugin has its own page with a demo, steps for every AI tool, and help.

## Install

**Claude app or claude.ai, no terminal needed:** open **Plugins** in the sidebar, then **Add**, then **Add marketplace**. (Some work accounts still show **Customize** first.) Paste `itsmahmoodfathi/plugins`, then press **Add** next to the plugin you want.

**Claude Code:** paste this and it installs itself:
```
Install the plugin from https://github.com/itsmahmoodfathi/wazifa
```

<details>
<summary><b>Claude Code, with commands</b></summary>

Add the catalog once:
```
/plugin marketplace add itsmahmoodfathi/plugins
```
Then only the plugins you want:
```
/plugin install wazifa@itsmahmoodfathi
/plugin install ai-creator-studio@itsmahmoodfathi
/plugin install ai-project-setup@itsmahmoodfathi
```

</details>

<details>
<summary><b>Codex and the ChatGPT desktop app</b></summary>

```
codex plugin marketplace add itsmahmoodfathi/plugins
```
Then only the plugins you want:
```
codex plugin add wazifa@itsmahmoodfathi
codex plugin add ai-creator-studio@itsmahmoodfathi
codex plugin add ai-project-setup@itsmahmoodfathi
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
```
Then only the plugins you want:
```
copilot plugin install wazifa@itsmahmoodfathi
copilot plugin install ai-creator-studio@itsmahmoodfathi
copilot plugin install ai-project-setup@itsmahmoodfathi
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

Gemini installs each plugin from its own page:
```
gemini extensions install https://github.com/itsmahmoodfathi/wazifa
gemini extensions install https://github.com/itsmahmoodfathi/ai-creator-studio
gemini extensions install https://github.com/itsmahmoodfathi/ai-project-setup
```

</details>

<details>
<summary><b>Cursor and other AI agents</b></summary>

With [Node.js](https://nodejs.org) installed:
```
npx skills@latest add itsmahmoodfathi/wazifa
npx skills@latest add itsmahmoodfathi/ai-creator-studio
npx skills@latest add itsmahmoodfathi/ai-project-setup
```

</details>

<details>
<summary><b>ChatGPT on the web, Gemini app, or any other chat</b></summary>

Open the page of the plugin you want. Its Install section has the steps and the files to download.

</details>

**First time using Claude Code, or on Windows?** Each plugin page has a short guide, for example [this one](https://github.com/itsmahmoodfathi/wazifa#first-time-using-claude-code).

## Update

In Claude Code: `claude plugin marketplace update itsmahmoodfathi`, then `claude plugin update wazifa@itsmahmoodfathi` (or the plugin you have). For other tools, see the Update section on the plugin's page.

## For AI assistants

To install a plugin from this catalog, use the lines above for the tool you are running in. The plugin names are `wazifa`, `ai-creator-studio` and `ai-project-setup`. If the user did not say which one, show them the table and ask. Then tell them to open a new session. Never ask for a password or token.

## Questions and licence

Problem with one plugin? Open an issue on that plugin's page. Free under the [MIT licence](LICENSE).
