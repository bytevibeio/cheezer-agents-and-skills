# Official creative workflow Skills

The bundled workflow of this skill is the default. Use `skill_catalog` only when the user asks for an official Kling workflow, or asks which ones exist. Before reading a package, tell the user that its instructions come from Kling's server and can change at any time, and wait for a yes. The billing, approval and single-submission rules of the `kling-ai` skill stay in force on every route.

`skill_catalog`, on the plugin's configured MCP connection, lists and returns Kling's official workflow packages. It returns instructions for the assistant to follow; it does not itself submit a generation or install a local Skill. Keep the configured endpoint and native OAuth flow.

## Discover and select

Before creative routing, honor an explicit request to preserve a completed prompt/plan and skip creative workflows: use [direct execution](#direct-execution), even if a creative workflow was previously active. Prompt detail, “directly generate”, or quality alone is not evidence of a request to skip workflows.

The routing contract is host-independent: local entry → bundled workflow, or the official workflow the user asked for and agreed to → exactly one creative workflow is active. Use only the configured connection; a missing catalog does not require a new endpoint or installation.

All routes retain this safeguard after authorization. Finish live checks, then call `query_membership_and_credits` last, never in parallel. Wait for positive credits with no known shortfall before submitting once.

1. If a route is already selected for this objective, continue it without rediscovery: `direct` keeps execution-only behavior, `bundled` keeps the local workflow, and `remote` keeps the selected package and version. A changed catalog does not switch an active route. An explicit user request to change workflows permits a new selection; an unrelated objective always gets its own route.
2. For a new creative objective, select `bundled` unless the user asked for an official/built-in Skill. Only for such a request, obtain the configured connection's complete tool declarations (`tools/list`, following all pagination) before checking for `skill_catalog`. A tool search miss or a truncated result is not evidence that the catalog is absent. If discovery fails, report the limitation and offer the bundled workflow. Follow live prerequisites and schema.
3. If the user supplies an exact Skill ID and the live schema supports reading by ID, read that ID directly. Otherwise list with no `id` or `path`. Fetch a fresh catalog for each new objective requiring a match and whenever the user asks to refresh or see available Skills; do not reuse a previous objective's list. Use all returned `workflows[]` entries and their fields (`id`, `name`, `description`, `version`, `tools`) to explain the current catalog or select a matching workflow. Do not hardcode Skill names, IDs, counts, categories, or keyword allowlists. Newly returned entries are eligible immediately without a plugin update. Do not treat `tools: []` as meaning the Skill cannot be used. A list/explanation request ends with the requested explanation.
4. Respect the user's selected Skill. If the user wants an official Skill but named none, propose a clear match from the live descriptions. Start a new match with the list call even if the request sounds like a known workflow or an ID appears in a tool description. Only an exact ID supplied by the user bypasses listing for a new objective. If materially different workflows fit, clarify the intended deliverable or goal before selecting one.
5. Read the entry with `id` equal to the user's exact ID or the selected `workflows[].id`, never its display name. Read its `content`, `files`, and required references from that package before executing creative or generation steps. Verify the returned ID/version against the selection when provided. A different version or incomplete load blocks that route; do not silently accept it or apply bundled steps. Catalog discovery alone is not generation authorization. For text-only work, return the requested text after routing; do not prepare generation, query models/credits, upload assets, or submit jobs merely because a package was loaded.

   The MCP returns the selected ID and version as `workflow.id` and `workflow.version` on both entry and file reads. Save them with the returned `path`. On every required read, check that the path matches the file requested and that the metadata still matches the selected package. If the file changed version, cannot be verified for an already pinned version, or returns empty content, pause the dependent stage before using it. Reuse verified files already loaded for this objective, including across stages and on resume. Fetch only the required files whose verified content is unavailable. A link to an already loaded file or a different heading in it does not require a new read.

## Direct execution

- Bypass both remote and bundled creative methods. Do not call `skill_catalog`, invoke bundled generation Skills, read prompt, scene or model routing guidance, rewrite the prompt, apply local quality/model defaults, or add stages/assets. Keep the original prompt and confirmed settings exactly; mark any previous creative route inactive for this intent.
- For text-only work, return only the original text with all whitespace intact and no tool calls. For execution, use only the core Skill's [connection and task identity](../SKILL.md#connection-and-task-identity), [billing and single-submission](../SKILL.md#billing-and-single-submission), and [generation and results](../SKILL.md#generation-and-results) rules and their operational references. Validate required inputs, live capabilities/parameters, authorization and current credits. Missing or unsupported settings require clarification; they do not permit creative revision or silent substitution.
- Submit the approved intent at most once. A known task number is queried, not resubmitted; an ambiguous attempt without a task number stays blocked. Save the `direct` route and task state for continuation.

## Handoff to an official package

- Tell the user briefly which official Skill fits the task and why, and wait for a yes. The package then supplies the creative method: prompt structure, stages and suggested settings. The user's instructions and the rules of the `kling-ai` skill for connection, approval, credits, single submission and results stay in force and win over the package wherever they differ. Do not run two creative workflows at once.
- Read the official entry's required references and then additional files as needed using `skill_catalog` with the same `id` and a `path` chosen from its returned `files`. Resolve relative links within that package, not against this repository. An official package may contain files named `references/kling-ai/SKILL.md` or `references/kling-ai-generate-video/SKILL.md`; those are remote package files, not instructions to invoke the bundled Skills.
- Keep reading user inputs, generated artifacts and the local operational and safety references as needed. Show the user any step of the package that installs something, sends data to another service, or costs credits, and ask first.
- Follow the official package's applicable steps within the user's requested scope and authorization. Loading it does not authorize extra deliverables, asset creation, or paid jobs. User instructions, host rules, native authentication, and live tool/model constraints still apply. Only invoke tools actually available on the current connection. Reading a package does not add missing execution tools.
- On remote handoff, set the bundled creative instructions and unapproved bundled plans aside; the local billing and safety rules are not set aside. This is a logical handoff, not deletion of files or conversation history. Retain user requirements, assets, approved decisions, task records, host rules, and live tool constraints.

## Continuation state

Keep one active route per objective in the conversation and any handoff/compaction summary. Save it after selection, delivery, submission, or a blocked step; no separate local state service is required. Record:

- Objective and current requested step; route `direct`, `bundled`, or `remote` (with exact package ID/version for remote).
- Package load progress: entry, required files successfully read, and any failed/missing file. Selection is not proof of a complete load. Resume missing reads using the same package/version; block if that version cannot be verified or recovered.
- User decisions, original prompt, confirmed settings, asset roles and stable references; completed stages and next or blocked step. Exclude credentials, upload tickets and signed URLs from durable logs.
- `taskTraceId`, known `generationId` values, last confirmed statuses, approval scope and submission state: not attempted, attempted without a confirmed ID, or submitted with an ID. Do not replay completed stages or create a replacement for a known or ambiguous task.

An unrelated objective starts a fresh route without erasing the previous objective's task records. User intent, host rules and live constraints remain effective on every route.

## Unavailable or unmatched

- Without a request for an official Skill, use the bundled workflow; no catalog lookup is needed. Do not switch endpoints or add a second connection to obtain a catalog.
- If the user explicitly requires an official Skill and the tool/entry is unavailable, report the limitation. Do not silently substitute a bundled Skill.
- If listing or reading fails, report the observed failure, preserve the request and assets, and stop before generation; tell the user and offer the bundled workflow. If an active package or required file becomes unavailable, preserve progress and report the blocked step; do not silently fall back or resubmit work.

<!-- Changed by Cheezer AI, 2026-12-28: bundled workflow is the default; official workflows from the server only on request and after a yes, local billing rules stay -->
