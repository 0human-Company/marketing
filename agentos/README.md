# AgentOS marketing skills

Ten ready-to-import Markdown skills for the AEO Engine team. These files are **portable AgentOS content**. No company configuration or live agent has been changed.

## Choose the right files

| Agent | Company-shared skills | Role-specific skills |
| --- | --- | --- |
| Sentinel | marketing-evidence, marketing-measurement | growth-workstream |
| Scout | marketing-evidence, marketing-measurement | search-opportunity, ai-visibility-review |
| Rally | marketing-evidence, marketing-measurement | campaign-positioning, conversion-editorial |
| Pixel | marketing-evidence, marketing-measurement | marketing-creative-brief |
| Patch | marketing-evidence, marketing-measurement | technical-search-triage |
| Storm | marketing-evidence, marketing-measurement | deal-evidence-prep |

Shared files under `skills/` belong at AgentOS company paths `skills/<name>/SKILL.md`. Role files under `agents/<role>/skills/` belong at the corresponding actual deployment-key paths. Verify the live key before importing; a display name or runtime UUID is not the deployment key. [manifest.json](manifest.json) gives every exact path, source hash and assignment. Do not import all role files as company-shared skills.

## What is ready, and what is not

Each SKILL.md has concrete triggers, working methods, deliverables, source pins and evidence limits. Portable frontmatter contains only `name` and `description`; generation-system metadata is excluded. Generated procedural content is preserved unchanged.

The bundle preserves company facts in BrainOS rather than baking in prices, clients, credentials or promises. It adds expertise, not tools, sending rights, spending authority or release permissions. The source corpus remains intact. Coverage is practical selected-method synthesis, not an exhaustive deep review of all 116 upstream skill entries; specialized app-store and platform-specific tactics remain in the source library.

## Compatibility and acceptance

[Validation results](VALIDATION.md): all ten skills loaded through the local source-based harness; six independent synthetic role exercises passed. These are not managed-cloud runs.

Each skill has one Markdown file, no scripts, dependencies or required support files. Static checks verify name/description/main-size bounds and byte-for-byte generated-procedure preservation. Shared and per-role additions stay small: three to four new effective skills per specialist. Before import, combine these with the actual existing catalog to check the 24-entry and 120,000-character launch-input limits; storage acceptance alone does not prove runtime loading.

A future authorized import should preserve existing versions for rollback, use the supported tenant-scoped file interface with conflict/version protection, read back the exact content, and verify a fresh run can call `skill_read` for the right skill and produce a useful representative result. AgentOS loading and current-cloud behavior are separate from static file validity. This repository delivery does not claim live installation or an agent acceptance run.

[Third-party notices](THIRD-PARTY-NOTICES.txt) preserve the three named upstream MIT notices. The original corpus and [canonical knowledge](../knowledge/README.md) retain broader provenance.
