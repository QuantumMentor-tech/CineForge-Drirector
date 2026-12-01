# Metadata Validation Contract: `SKILL.md` Frontmatter & Package Checks

**Status:** Step 2 Deliverable (Validation Contract — No Runtime Validator Implemented)  
**JSON Schema:** [skill-frontmatter.schema.json](../schemas/skill-frontmatter.schema.json) (`Draft 2020-12`)  
**Test Fixtures:** [skill-frontmatter-cases.json](../tests/fixtures/skill-frontmatter-cases.json)  
**Official Specification:** [https://agentskills.io/specification](https://agentskills.io/specification) *(Verified: 2026-11-30)*

---

## 1. Purpose and Validation Architecture

Validating a `SKILL.md` entry point requires **five distinct validation layers**. A single JSON Schema can validate a parsed YAML frontmatter object, but cannot verify directory names, YAML syntax integrity, broken file links, or semantic quality. `[USER REQUIREMENT]`

| Layer | What It Checks | Automated by JSON Schema? |
| :--- | :--- | :--- |
| **1. Schema Validation** | Required keys, types, lengths, regex patterns on parsed frontmatter object. | **Yes** (`skill-frontmatter.schema.json`) |
| **2. Structural Validation** | `---` frontmatter delimiters, valid YAML syntax, no duplicate keys, directory-name match. | **No** (Requires file/YAML/repo inspection) |
| **3. Resource-Path Validation** | Relative paths from skill root resolve to existing files; no circular references. | **No** (Requires filesystem traversal) |
| **4. Semantic Review** | Description states what + when to use; non-vague trigger language; no false guarantees. | **No** (Requires human/LLM rubric review) |
| **5. Compatibility & Extension Review** | Experimental `allowed-tools` warnings; host-specific extensions vs. unknown fields. | **No** (Requires host-policy awareness) |

---

## 2. Outcome Taxonomy

Every check must report one of five explicit outcomes `[USER REQUIREMENT]`:

- **`PASS`:** Check executed and satisfied all required constraints.
- **`FAIL`:** Hard violation of the `agentskills.io` specification, schema contract, or structural integrity (e.g., missing `name`, broken resource path, directory mismatch).
- **`WARNING`:** Package is structurally/schema-valid, but has a semantic weakness, experimental field (`allowed-tools`), or unverified/unknown extension field requiring human or host review.
- **`BLOCKED`:** Check could not run due to missing prerequisite (e.g., no YAML parser or schema validator available in environment).
- **`NOT RUN`:** Check was intentionally out of scope for the current step/run.

---

## 3. Field-Level Contract & Evidence

| Field | Requirement | Origin | Schema Constraint | Non-Schema Checks |
| :--- | :--- | :--- | :--- | :--- |
| **`name`** | **Required** | `[EXTERNAL FACT]` (`agentskills.io`) | `string`, `minLength: 1`, `maxLength: 64`, `pattern: ^[a-z0-9]+(-[a-z0-9]+)*$` | Must exactly match parent directory name (Structural `FAIL` if mismatched). |
| **`description`** | **Required** | `[EXTERNAL FACT]` (`agentskills.io`) | `string`, `minLength: 1`, `maxLength: 1024`, `pattern: \S` | Must state what skill does + when to use it; must not be vague or overpromise (Semantic `WARNING`). |
| **`license`** | Optional | `[EXTERNAL FACT]` (`agentskills.io`) | `string`, `minLength: 1` | If referencing a bundled file (e.g., `LICENSE.md`), verify file exists (Resource-Path `FAIL` if missing). |
| **`compatibility`** | Optional | `[EXTERNAL FACT]` (`agentskills.io`) | `string`, `minLength: 1`, `maxLength: 500` | Verify claims do not overstate universal host/model support (Semantic `WARNING`). |
| **`metadata`** | Optional | `[EXTERNAL FACT]` (`agentskills.io`) | `object` with non-empty string keys and `string` values | Review for unnecessary/bloated keys (Semantic `WARNING`). |
| **`allowed-tools`** | Optional *(Experimental)* | `[EXTERNAL FACT]` (`agentskills.io`) | `string` (space-separated tool names) | Always emit Compatibility `WARNING` noting experimental status and host-dependent enforcement. |
| **Additional Fields** | Optional *(Extensions)* | `[INFERENCE]` / `[USER REQUIREMENT]` | Allowed by schema (`additionalProperties: true`) so host extensions are not falsely rejected | Unknown fields emit Compatibility `WARNING` unless explicitly allowlisted for target host(s). |

---

## 4. Handling Malformed, Unsupported, and Unknown Metadata

1. **Duplicate YAML Keys or Missing `---` Delimiters:** Must be caught in **Structural Validation** (`FAIL`) before passing an object to JSON Schema, because JSON parsers silently overwrite duplicate keys.
2. **Non-String `metadata` Values (e.g., numbers, booleans, nested objects):** Caught by **Schema Validation** (`FAIL`), because `agentskills.io` requires string-to-string mappings.
3. **Semantically Weak `description` (e.g., `"Helps with movies."`):** Passes **Schema Validation** (`PASS`), but triggers **Semantic Review** (`WARNING`) for lacking activation criteria and workflow scope. Do **not** misclassify this as a schema failure.
4. **Directory Name Mismatch (e.g., `name: cineforge-director` inside `my-folder/`):** Passes **Schema Validation** (`PASS`), triggers **Structural Validation** (`FAIL`).
5. **Broken Relative Links in Body:** Passes **Schema Validation** (`PASS`), triggers **Resource-Path Validation** (`FAIL`).
6. **Experimental `allowed-tools` or Unknown Host Extensions:** Passes **Schema Validation** (`PASS`), triggers **Compatibility Review** (`WARNING`) documenting uncertainty and host verification need.

---

## 5. JSON Schema Version Choice

- **Selected Version:** JSON Schema **Draft 2020-12** (`https://json-schema.org/draft/2020-12/schema`). `[RECOMMENDATION]`
- **Rationale:** Current standard supported by modern Python (`jsonschema`) and Node.js (`ajv`) validators without relying on deprecated Draft-04/Draft-07 semantics. No runtime validator is installed or required in Step 2.

