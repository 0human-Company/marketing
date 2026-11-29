---
repo: "anthropics/skills"
url: "https://github.com/anthropics/skills"
description: "Public repository for Agent Skills."
commit: "e4bb5d960d87"
source_items: [5, 8, 51]
---

<a id="repo-anthropics-skills"></a>

# anthropics/skills

- **URL:** https://github.com/anthropics/skills
- **Description:** Public repository for Agent Skills.
- **Linked from:** [item 5](../../items/07-video-motion-creative/005-list-of-16-github-repos-that-make-fable-5-2-animations-look.md) — List of 16 GitHub repos that make Fable 5.2 animations look expensive (skills, motion, promos, dubbing, export; [item 8](../../items/07-video-motion-creative/008-20-github-repos-davinci-resolve-mcp-auto-editor-etc-that.md) — 20 GitHub repos (DaVinci Resolve MCP, auto-editor, etc.) that let an agent do the clicking in video editing; q; [item 51](../../items/08-design-ui/051-18-github-repos-that-stop-designs-looking-ai-made-taste.md) — 18 GitHub repos that stop designs looking AI-made (taste, components, colour, icons, canvas); quotes @seeconvm
- **Specific paths linked:** `/tree/main/skills/canvas-design`, `/tree/main/skills/frontend-design`, `/tree/main/skills/pptx`, `/tree/main/skills/theme-factory`
- **Fetched at commit:** `e4bb5d960d87` (2026-11-16T09:22:47-05:00)

##### README (README.md)

> **Note:** This repository contains Anthropic's implementation of skills for Claude. For information about the Agent Skills standard, see [agentskills.io](http://agentskills.io).

[![skills.sh](https://skills.sh/b/anthropics/skills)](https://skills.sh/anthropics/skills)

###### Skills
Skills are folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks. Skills teach Claude how to complete specific tasks in a repeatable way, whether that's creating documents with your company's brand guidelines, analyzing data using your organization's specific workflows, or automating personal tasks.

For more information, check out:
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)
- [Equipping agents for the real world with Agent Skills](https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

###### About This Repository

This repository contains skills that demonstrate what's possible with Claude's skills system. These skills range from creative applications (art, music, design) to technical tasks (testing web apps, MCP server generation) to enterprise workflows (communications, branding, etc.).

Each skill is self-contained in its own folder with a `SKILL.md` file containing the instructions and metadata that Claude uses. Browse through these skills to get inspiration for your own skills or to understand different patterns and approaches.

Many skills in this repo are open source (Apache 2.0). We've also included the document creation & editing skills that power [Claude's document capabilities](https://www.anthropic.com/news/create-files) under the hood in the [`skills/docx`](./skills/docx), [`skills/pdf`](./skills/pdf), [`skills/pptx`](./skills/pptx), and [`skills/xlsx`](./skills/xlsx) subfolders. These are also open source (Apache 2.0), and we wanted to share them with developers as a reference for more complex skills that are actively used in a production AI application.

###### Disclaimer

**These skills are provided for demonstration and educational purposes only.** While some of these capabilities may be available in Claude, the implementations and behaviors you receive from Claude may differ from what is shown in these skills. These skills are meant to illustrate patterns and possibilities. Always test skills thoroughly in your own environment before relying on them for critical tasks.

###### Skill Sets
- [./skills](./skills): Skill examples for Creative & Design, Development & Technical, Enterprise & Communication, and Document Skills
- [./spec](./spec): The Agent Skills specification
- [./template](./template): Skill template

###### Try in Claude Code, Claude.ai, and the API

###### Claude Code
You can register this repository as a Claude Code Plugin marketplace by running the following command in Claude Code:
```
/plugin marketplace add anthropics/skills
```

Then, to install a specific set of skills:
1. Select `Browse and install plugins`
2. Select `anthropic-agent-skills`
3. Select `document-skills` or `example-skills`
4. Select `Install now`

Alternatively, directly install either Plugin via:
```
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
```

After installing the plugin, you can use the skill by just mentioning it. For instance, if you install the `document-skills` plugin from the marketplace, you can ask Claude Code to do something like: "Use the PDF skill to extract the form fields from `path/to/some-file.pdf`"

###### Claude.ai

These example skills are all already available to paid plans in Claude.ai. 

To use any skill from this repository or upload custom skills, follow the instructions in [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude#h_a4222fa77b).

###### Claude API

You can use Anthropic's pre-built skills, and upload custom skills, via the Claude API. See the [Skills API Quickstart](https://docs.claude.com/en/api/skills-guide#creating-a-skill) for more.

###### Creating a Basic Skill

Skills are simple to create - just a folder with a `SKILL.md` file containing YAML frontmatter and instructions. You can use the **template-skill** in this repository as a starting point:

```markdown
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---

# My Skill Name

[Add your instructions here that Claude will follow when this skill is active]

## Examples
- Example usage 1
- Example usage 2

## Guidelines
- Guideline 1
- Guideline 2
```

The frontmatter requires only two fields:
- `name` - A unique identifier for your skill (lowercase, hyphens for spaces)
- `description` - A complete description of what the skill does and when to use it

The markdown content below contains the instructions, examples, and guidelines that Claude will follow. For more details, see [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills).

###### Partner Skills

Skills are a great way to teach Claude how to get better at using specific pieces of software. As we see awesome example skills from partners, we may highlight some of them here:

- **Notion** - [Notion Skills for Claude](https://www.notion.so/notiondevs/Notion-Skills-for-Claude-28da4445d27180c7af1df7d8615723d0)

##### Skill files (20)

- [`skills/academy-guide/SKILL.md`](skills/01-academy-guide.md)
- [`skills/algorithmic-art/SKILL.md`](skills/02-algorithmic-art.md)
- [`skills/brand-guidelines/SKILL.md`](skills/03-brand-guidelines.md)
- [`skills/canvas-design/SKILL.md`](skills/04-canvas-design.md)
- [`skills/claude-api/SKILL.md`](skills/05-claude-api.md)
- [`skills/discernment-nudge/SKILL.md`](skills/06-discernment-nudge.md)
- [`skills/doc-coauthoring/SKILL.md`](skills/07-doc-coauthoring.md)
- [`skills/docx/SKILL.md`](skills/08-docx.md)
- [`skills/frontend-design/SKILL.md`](skills/09-frontend-design.md)
- [`skills/internal-comms/SKILL.md`](skills/10-internal-comms.md)
- [`skills/mcp-builder/SKILL.md`](skills/11-mcp-builder.md)
- [`skills/pdf/SKILL.md`](skills/12-pdf.md)
- [`skills/pptx/SKILL.md`](skills/13-pptx.md)
- [`skills/skill-creator/SKILL.md`](skills/14-skill-creator.md)
- [`skills/slack-gif-creator/SKILL.md`](skills/15-slack-gif-creator.md)
- [`skills/theme-factory/SKILL.md`](skills/16-theme-factory.md)
- [`skills/web-artifacts-builder/SKILL.md`](skills/17-web-artifacts-builder.md)
- [`skills/webapp-testing/SKILL.md`](skills/18-webapp-testing.md)
- [`skills/xlsx/SKILL.md`](skills/19-xlsx.md)
- [`template/SKILL.md`](skills/20-template.md)


---

Linked from: [#5](../../items/07-video-motion-creative/005-list-of-16-github-repos-that-make-fable-5-2-animations-look.md), [#8](../../items/07-video-motion-creative/008-20-github-repos-davinci-resolve-mcp-auto-editor-etc-that.md), [#51](../../items/08-design-ui/051-18-github-repos-that-stop-designs-looking-ai-made-taste.md) · [← All repos](../README.md)
