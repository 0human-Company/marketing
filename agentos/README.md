# AgentOS marketing skills

Nine portable Markdown skills for the AEO Engine team. No company configuration or live agent has been changed. Repository delivery is not installation or managed-cloud acceptance.

## Choose the right files

| Agent | Company-shared skills | Role-specific skills |
| --- | --- | --- |
| Sentinel | marketing-evidence, marketing-measurement | growth-workstream |
| Scout | marketing-evidence, marketing-measurement | seo-aeo-visibility |
| Rally | marketing-evidence, marketing-measurement | campaign-positioning, conversion-editorial |
| Pixel | marketing-evidence, marketing-measurement | marketing-creative-brief |
| Patch | marketing-evidence, marketing-measurement | technical-search-triage |
| Storm | marketing-evidence, marketing-measurement | deal-evidence-prep |

Shared files under `skills/` belong at AgentOS company paths `skills/<name>/SKILL.md`. Role files under `agents/<role>/skills/` belong at the corresponding actual deployment-key paths. Verify the live key before importing; a display name or runtime UUID is not the deployment key. [manifest.json](manifest.json) gives every exact path, SHA-256, UTF-8 byte count, loader-character count and assignment. Do not import all role files as company-shared skills.

Scout now has three bundle assignments: the two shared skills and one unified role skill. Import its `SKILL.md` and all six flat siblings together: `audit-method.md`, `notices.md`, `search-production.md`, `site-data-jobs.md`, `source-coverage.md`, and `tactics-library.md`. The main explains when to read each support through `skill_read`; no nested support directories are required. The other eight skills remain single-file exports with unchanged content and provenance.

## Content and authority

Portable frontmatter contains only `name` and `description`; generation-system metadata is excluded. Unified Scout was exported from pending Skill Workshop v6 with procedure-body/support identity preserved, adapting frontmatter and flat support paths only. Pending v6 was reconciled byte-for-byte to the delivered main procedure and all six supports; it has not been applied or installed. Eight non-Scout generated bodies retain their original export hashes/history.

The bundle keeps company facts in authorized company sources rather than baking in prices, clients, credentials or promises. It adds expertise, not tools, sending rights, spending authority or release permissions. The original source corpus remains intact. Unified Scout maps the 13 owner-selected sources; other skills retain practical selected-method synthesis, not an exhaustive deep review of all 116 upstream entries.

## Compatibility and acceptance

[Validation results](VALIDATION.md) distinguish the historical ten-skill/six-role baseline from current hash-bound checks. The current export passes actual-source offline loader, six-role modeled resolver, scoped packaging and documented-command fixtures with mocked BrainOS. The local 13-saved-source audit plus independent targeted correction recheck PASS for the exact delivered file hashes. External-study pages and managed-cloud execution remain unverified. Neither historical nor current local checks are managed-cloud runs.

The nine main files total 45,411 loader characters / 45,612 UTF-8 bytes. Scout's six supports add 62,213 characters / 62,402 bytes; all 15 skill files total 107,624 characters / 108,014 bytes. Scout alone is 82,188 characters including supports; its main is 19,975 characters / 20,082 bytes.

The source loader caps each main at 20,000 JavaScript characters, each skill at 12 files, aggregate launch skill text (including supports) at 120,000 characters, and the effective catalog at 24 entries. This bundle is below those standalone bounds, but it is not the current company catalog. Before an authorized import, combine the relevant role files with the actual existing catalog and all support text; storage acceptance alone does not prove runtime loading.

A future authorized import should preserve existing versions for rollback, use the supported tenant-scoped file interface with conflict/version protection, read back exact content, and verify a fresh run can call `skill_read` for the right main/support and produce a useful representative result. No cloud roster or current-cloud result is inferred here.

[Third-party notices](THIRD-PARTY-NOTICES.txt) preserve the three upstream MIT notices; Scout adds its source-specific `notices.md`. The original corpus and [canonical knowledge](../knowledge/README.md) retain broader provenance.

Delivery hold: the destination was observed PUBLIC; private-delivery direction remains unresolved. This is a local artifact, with no push or visibility change.
