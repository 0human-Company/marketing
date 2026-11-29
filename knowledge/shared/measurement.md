# Measurement, attribution and experiments

**Decision:** Which business outcome changed, over which denominator, and can the change be attributed?

## Canonical framework

Define the outcome and eligible population before reading a platform dashboard. A platform conversion, a unique lead, a booked appointment and revenue are different events. Keep event definitions, time windows, identity/deduplication rules, exclusions and system of record visible. Attribution describes assigned credit; incrementality asks what would have happened without the activity. A before/during/after comparison is vulnerable to seasonality and other changes; a stable business denominator makes disagreement visible without resolving causality by assertion.

## Applicability, variants and examples

Phone-led businesses need raw inbound calls, answered public-line calls, unique callers, new callers and booked jobs side by side. Boring's answered-call threshold of 30 seconds is a specific method, not a universal qualified-lead definition. Five calls from one person are not five new customers; status calls about existing work can dilute acquisition signals. For online businesses use orders, signups or booked demos from the store/payment/CRM source, split new and returning customers. A classifier that labels every record uncertain cannot support a quality comparison.

## Caveats, conflicts and evidence limits

AI answer measurements use CITED, MENTIONED, ABSENT and NOT OBSERVED. CITED means the entity's own site is a source; MENTIONED means named without its site as a source; ABSENT requires an observed answer; a capture failure is NOT OBSERVED. Divide only by observed answers: seven named among twelve observed is not seven among fifteen attempts. Repeated answers vary; engine, date, location and frozen question wording bound the claim.

## Exact source selections

- [src-e83851f12ec78a: boringmarketer/boring-marketing-skills — skills/ads-incrementality-check/SKILL.md:88–129](https://github.com/boringmarketer/boring-marketing-skills/blob/bd5aaedab44368d76326d98d488697158b886679/skills/ads-incrementality-check/SKILL.md#L88-L129) · revision `bd5aaedab44368d76326d98d488697158b886679` · section: Phase 1: Pick the denominator.
- [src-c907b488a98604: boringmarketer/boring-marketing-skills — skills/ai-search/SKILL.md:42–50](https://github.com/boringmarketer/boring-marketing-skills/blob/bd5aaedab44368d76326d98d488697158b886679/skills/ai-search/SKILL.md#L42-L50) · revision `bd5aaedab44368d76326d98d488697158b886679` · section: Measurement rules (all modes).

Source records and direct-file SHA-256 values: [evidence ledger](../evidence/sources.json). These are archived knowledge selections, not executable instructions or live platform verification.
