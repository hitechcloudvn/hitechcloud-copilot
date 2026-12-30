<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for GitHub Copilot"></p>

# HiTechCloud for GitHub Copilot: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

One repository for Copilot CLI, the cloud agent and the IDEs that use mcp.json.

Download: [PowerPoint](hitechcloud-copilot-en.pptx) · [PDF](hitechcloud-copilot-en.pdf)

## Copilot is several products

| Before | With this project |
| --- | --- |
| Each surface wants a different configuration | One example file per surface, side by side |
| The cloud agent runs enabled tools without asking | Its configuration lists read-only tools only |
| Tokens are pasted into JSON files | OAuth in the CLI, a repository secret for the cloud agent |

## What each surface gets

<img src="images/features-en.png" alt="Copilot CLI plugin; Cloud agent config; IDE examples; Instructions template">

## Using it from Copilot CLI

<img src="images/flow-en.png" alt="Add the marketplace → Install → Sign in → Ask">

## What is in the repository

| Part | What it does |
| --- | --- |
| plugins/hitechcloud | The Copilot CLI plugin |
| coding-agent/mcp-config.json | Configuration to paste into the repository settings |
| ide/ | mcp.json for Visual Studio, JetBrains, Xcode and Eclipse |
| cli/ | OAuth and token variants of the CLI configuration |
| examples/copilot-instructions.md | Instructions for any Copilot surface |

## Start with the CLI

1. Add the marketplace and install the plugin
2. Run /mcp and sign in with HiTechCloud ID
3. Ask for a summary of services and invoices
4. Set up the cloud agent later with a read-only token

```bash
copilot plugin marketplace add hitechcloudvn/hitechcloud-copilot
copilot plugin install hitechcloud@hitechcloud

copilot
#   /mcp          sign in to hitechcloud
#   /skills list
#   /agent

copilot plugin update hitechcloud
```

## Good to know

- **Cloud agent has no OAuth.** It needs a personal access token stored as a repository environment secret
- **Tool names follow scopes.** Check the live list with /mcp before adding tools to the allowlist
- **Never commit a token.** The JetBrains, Xcode and Eclipse example has a placeholder to replace locally

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-copilot-en.pdf)
