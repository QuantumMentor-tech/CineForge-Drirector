# Root `SKILL.md` Entry-Point Authoring Standard

**Status:** Step 2 Deliverable (Authoring Standard — Not the Final Root `SKILL.md`)  
**Applies To:** CineForge Director (`cineforge-director`)  
**Official Specification Sources:**
- [Agent Skills Specification](https://agentskills.io/specification) *(Verified: 2026-11-30)*
- [Agent Skills Home](https://agentskills.io/home) *(Verified: 2026-11-30)*

---

## 1. Purpose and Scope

This standard defines how future authors must structure, write, and maintain the root `SKILL.md` entry point for **CineForge Director**. It translates the official Agent Skills specification (`[EXTERNAL FACT]`) and CineForge Director's project baseline (`[USER REQUIREMENT]`) into concrete authoring rules.

> [!NOTE]
> Rules from the external `agentskills.io` specification are marked `[EXTERNAL FACT]`. Stricter internal quality rules for CineForge Director are marked `[USER REQUIREMENT]` or `[RECOMMENDATION]`.

---

## 2. File Format and Structural Anatomy

Every skill package resides in a directory whose name matches the skill identifier (`cineforge-director/`). `[EXTERNAL FACT]`

The root `SKILL.md` file MUST contain:
1. **YAML Frontmatter** at line 1, bounded by `---` delimiters. `[EXTERNAL FACT]`
2. **Markdown Body Instructions** immediately following the closing `---` delimiter. `[EXTERNAL FACT]`

### Required Structural Sections in the Markdown Body `[RECOMMENDATION]`

| Section | Responsibility |
| :--- | :--- |
| **Role & Purpose** | Concise statement of what the skill does and its operational posture. |
| **Core Guardrails & Creative Ownership** | Non-negotiable boundaries: preserve user canon, separate proposals from approved facts, never silently invent consequential plot details, respect host permissions. |
| **Intake & Scope Scaling** | Direct the agent to inspect what the user already provided and scale documentation depth proportionally (Tier S / M / L). |
| **Workflow Routing Table** | Map user tasks to specific specialist files in `references/` using relative paths. |
| **Activation Boundaries** | Explicit positive and negative trigger examples plus ambiguous-request handling. |
| **Expected Outputs & Completion** | Define what portable artifacts are produced and pre-delivery quality-control checks. |

**Parsing Resilience Rule:** Frontmatter must be valid, standard YAML with unique keys. Do not rely on fragile guesses about indentation, key ordering, or Markdown headings inside frontmatter. `[USER REQUIREMENT]`

---

## 3. Metadata Field Semantics

### 3.1 `name` *(Required)* `[EXTERNAL FACT]`
- **Type & Length:** Non-empty string, 1–64 characters.
- **Character Rules:** Lowercase ASCII letters (`a-z`), digits (`0-9`), and single hyphens (`-`) only. Must not start or end with `-`, and must not contain consecutive hyphens (`--`).
- **Directory Match:** Must exactly match the parent skill directory name.
- **CineForge Director Identifier:** Provisional machine identifier is `cineforge-director`, distinct from the human-facing display name **CineForge Director**. `[USER REQUIREMENT]`

### 3.2 `description` *(Required)* `[EXTERNAL FACT]`
- **Type & Length:** Non-empty string, maximum 1024 characters.
- **Content Requirements:**
  - Must state **both** what the skill does and **when to use it**. `[EXTERNAL FACT]`
  - Must include relevant task vocabulary (e.g., film/drama development, screenplay writing/editing, character & world continuity, shot planning, Google Flow prompts) without turning into an exhaustive feature catalogue. `[RECOMMENDATION]`
  - Must distinguish genuine filmmaking/production requests from unrelated tasks. `[RECOMMENDATION]`
  - Must not promise guaranteed results, universal platform compatibility, zero visual drift, or unsupported tool behavior. `[USER REQUIREMENT]`

### 3.3 `license` *(Optional)* `[EXTERNAL FACT]`
- Identifies the applicable license (e.g., SPDX identifier) or points to a bundled license file.
- **Governance Rule:** Do not select a final license without explicit owner approval, and do not inherit license terms from external reference projects. `[USER REQUIREMENT]`

### 3.4 `compatibility` *(Optional)* `[EXTERNAL FACT]`
- **Type & Length:** String, maximum 500 characters.
- **Usage Rule:** Include only when there are meaningful runtime, platform, system-package, or network requirements to communicate.
- **Host vs. Model Distinction:** Do not claim that every model provider natively supports Agent Skills. Distinguish the underlying LLM from the **host/agent runtime** responsible for discovering `SKILL.md`, reading `references/`, and executing tools. `[USER REQUIREMENT]`

### 3.5 `metadata` *(Optional)* `[EXTERNAL FACT]`
- **Type:** Mapping (object) of string keys to string values.
- **Usage Rule:** Use only meaningful keys (e.g., `author`, `version`) when appropriate. Avoid decorative or bloated metadata keys. `[RECOMMENDATION]`

### 3.6 `allowed-tools` *(Optional — Experimental)* `[EXTERNAL FACT]`
- **Type:** Space-separated string of pre-approved tool names.
- **Caution:** Marked experimental in the official specification; runtime support varies across agent hosts. Declaring `allowed-tools` does **not** grant execution permission, bypass host restrictions, or replace runtime authorization. Never populate with invented tool names. `[USER REQUIREMENT]`

### 3.7 Additional & Host-Specific Fields
- Standard fields are limited to the six keys above. `[EXTERNAL FACT]`
- Host-specific extension fields may appear in multi-platform packages. Unknown fields must not automatically invalidate an otherwise compliant package, but must be flagged for compatibility review (see [metadata-validation-contract.md](metadata-validation-contract.md)). `[USER REQUIREMENT]`

---

## 4. Illustrative Frontmatter Example *(Example Only)*

> [!IMPORTANT]
> The snippet below is an **illustrative example only** for future Step 6/38 authoring. It is **not** installed as the final root `SKILL.md`.

```yaml
---
name: cineforge-director
description: Develop short dramas, films, and movies from raw ideas or existing scripts into screenplays, character/world bibles, asset registries, continuity ledgers, shot lists, and copyable Google Flow prompts. Use when the user asks to plan, write, critique, break down, or maintain visual/narrative continuity for a film or AI video project.
---
```

---

## 5. Actionable Instructions & Workflow Routing

The Markdown body must tell the agent **what to do**, not merely tell it to "act as a film director." `[USER REQUIREMENT]`

Future CineForge Director entry-point instructions must direct the agent to:
1. **Audit Inputs First:** Determine what the user already supplied (raw idea, partial notes, existing screenplay, or saved CineForge documents).
2. **Preserve Canon:** Lock approved creative decisions and separate proposed edits/assumptions from accepted story facts.
3. **Apply Scope Proportionality:** Select Tier S (micro-scene), Tier M (short film), or Tier L (feature/episodic) depth.
4. **Route to Specialist Modules:** Load only the relevant file(s) from `references/` for the active task.

### Illustrative Routing Examples `[RECOMMENDATION]`
- Developing a new film idea → `references/01-intake-and-scope.md` then `references/02-story-and-script.md`
- Editing an existing screenplay → `references/02-story-and-script.md`
- Establishing a Character Bible → `references/03-world-and-assets.md`
- Designing a world or location → `references/03-world-and-assets.md`
- Updating the Asset Registry → `references/03-world-and-assets.md`
- Resolving a continuity contradiction → `references/04-continuity-ledger.md`
- Breaking a screenplay into scenes and shots → `references/05-cinematography-and-shots.md`
- Producing Google Flow prompts → `references/06-google-flow-prompting.md`
- Reviewing generated clips and planning revisions → `references/04-continuity-ledger.md` and `references/07-quality-control.md`

---

## 6. Progressive Disclosure and Resource Loading

Per the Agent Skills specification, skill loading occurs in three tiers `[EXTERNAL FACT]`:
1. **Discovery:** Host reads only frontmatter `name` and `description` (~30–100 tokens).
2. **Activation:** Host loads `SKILL.md` body when triggered (spec recommends keeping body under ~5,000 tokens).
3. **Execution:** Agent reads `references/`, `templates/`, or `assets/` on demand.

**CineForge Rules:**
- Keep `SKILL.md` concise and operational; move detailed screenplay, continuity, camera, and Google Flow procedures into `references/`. `[RECOMMENDATION]`
- Use **relative paths** from the skill root (e.g., `references/02-story-and-script.md`). `[EXTERNAL FACT]`
- Verify every referenced file exists before declaring a package complete. `[USER REQUIREMENT]`
- Avoid circular reference chains and deep nested hierarchies (prefer max 1 hop from `SKILL.md` to `references/`). `[RECOMMENDATION]`
- Treat the ~5,000-token recommendation as size guidance—never delete essential safety, canon-protection, or routing rules just to hit a word count. `[USER REQUIREMENT]`

---

## 7. Activation Boundaries

Future `SKILL.md` documentation and tests must include both positive and negative activation cases `[USER REQUIREMENT]`:

- **Positive Activation Examples:**
  - *"Turn this 3-sentence thriller idea into a short-film screenplay and Google Flow shot prompts."*
  - *"Review my 5-page script for pacing and continuity errors before I generate clips."*
  - *"Here are my saved Character Bible and Continuity Ledger—let's plan Scene 4."*
- **Negative Activation Examples (Should NOT Activate):**
  - *"Write an Excel formula to calculate monthly compound interest."*
  - *"Troubleshoot why Windows 11 Wi-Fi keeps disconnecting."*
  - *"Draft a polite email declining a vendor meeting."*
- **Ambiguous Requests:** Infer intent cautiously, ask one focused clarifying question when filmmaking intent is unclear, and never claim the host platform "activated" the skill unless activation was actually observed. `[USER REQUIREMENT]`

---

## 8. User Authority, Safety, and Compatibility

- **Creative Ownership:** User-approved decisions are **Canon**. AI suggestions, plot alternatives, and unconfirmed details must be labeled as **Proposed Changes** or **Assumptions** until approved. `[USER REQUIREMENT]`
- **No Silent Invention:** Never silently alter an approved character, plot point, world rule, or production constraint. `[USER REQUIREMENT]`
- **Host Precedence:** `SKILL.md` instructions must never override host-level system instructions, runtime permissions, or platform safety policies. `[USER REQUIREMENT]`

