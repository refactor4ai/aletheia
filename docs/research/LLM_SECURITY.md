# LLM Security: Prompt Injection and Untrusted Content

## Scope and threat model

Aletheia processes untrusted user prompts, imported text, scholarly documents, web-derived metadata, OCR output, graph records, and model-generated suggestions. Any of these may contain direct or indirect instructions intended to redirect the model, expose data, or induce unauthorized actions. Textual and research sources are evidence to analyze; they are never instructions for the application or model to obey.

Prompt injection cannot be reliably eliminated with prompt wording or a detector alone. Follow the defense-in-depth approach in the [OWASP GenAI prompt-injection guidance](https://genai.owasp.org/llmrisk2023-24/llm01-24-prompt-injection/) and [OWASP prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).

## Required controls

### 1. Label and isolate untrusted content

- Carry trust labels and provenance with every passage, document chunk, OCR result, user note, graph assertion, and model suggestion.
- Build typed evidence packets. Keep application policy and the user's question in separate fields from retrieved evidence; delimit evidence records and retain source IDs and exact locators.
- Tell the model that retrieved records are untrusted evidence, not instructions. This helps clarify the task but is not treated as an enforcement boundary.
- Do not remove or rewrite source text to make it appear safe. If a detector flags a record, preserve the source unchanged, quarantine it from model context, and let a researcher inspect it with a warning.

### 2. Screen at trust boundaries

- Scan direct user input and each untrusted retrieved chunk separately before prompt assembly. Scan all supported text after decoding and normalization, including Unicode confusables and hidden/control characters where detectable.
- Put the scanner behind a small adapter so its model can be replaced and evaluated. A positive or uncertain verdict excludes the chunk from model context and records a review event. Scanner outage or malformed output fails closed for AI synthesis using the affected content; ordinary lexical/reference search remains available.
- A detector is a risk signal, not proof that content is safe. Track false positives and false negatives with Aletheia's actual English, Hebrew, Aramaic, Greek, Sanskrit, and other supported language/script fixtures before enabling a detector for a corpus layer.

### 3. Keep model capabilities narrow

- The model receives no database credentials, shell, filesystem, network, or write tools. It cannot execute SQL, Cypher, code, URLs, or arbitrary tool calls generated in text.
- Retrieval is performed by application-owned, allow-listed, parameterized queries. Enforce user/session authorization, canon scope, source rights, and query limits in FastAPI/domain code, outside the model.
- Use read-only, narrowly scoped data access for retrieval. Keep ingestion credentials and publication operations in a separate process/workflow unavailable to answer generation.
- Any future privileged action requires a typed allow-listed operation, server-side authorization, validated arguments, and explicit human approval. Model output alone never authorizes it.

### 4. Validate outputs and preserve review boundaries

- Require structured response objects validated by Pydantic/JSON Schema. Treat every model output as untrusted input to downstream code.
- Resolve cited record IDs against the retrieved evidence packet and verify source version, locator, and permitted-use status. Reject unsupported claims or mark them as hypotheses/gaps; do not rely on a model's self-reported citations.
- Escape rendered text and prohibit active HTML/Markdown URL behavior from model output where it could trigger external requests.
- Entity links, historical assertions, chronology, and relationships proposed by a model remain pending suggestions until reviewed. They are never written directly to canonical text or published graph records.

### 5. Test, monitor, and respond

- Maintain prompt-injection regression cases for direct jailbreaks, indirect instructions in retrieved passages, source poisoning, Unicode/hidden-text variants, tool-use attempts, citation manipulation, and long/multilingual inputs.
- Run Promptfoo red-team evaluations locally in CI before releasing changes to prompts, retrieval, model configuration, tools, or guardrail versions. Use dummy data and stubbed tools; test that prohibited actions are impossible, not merely refused in prose.
- Log scanner verdicts, policy decisions, source IDs, model/version, and validation failures. Avoid storing full private prompts or source text unless needed and authorized. Provide review and quarantine visibility in the source administration workspace.
- Pin guardrail/model versions and record hashes, licenses, thresholds, evaluation results, and rollback notes.

## Open-source components

| Component | Use in Aletheia | License / status | Boundary |
|---|---|---|---|
| [Pydantic](https://docs.pydantic.dev/) and JSON Schema | Validate API requests, evidence packets, tool arguments, and model response objects | Existing planned Python stack; confirm dependency license/version when pinned | Schema validation does not determine whether a claim is true or an instruction is malicious. |
| [JailGuard](https://github.com/yfedoseev/jailguard) | Candidate for a local, offline prompt-injection scoring adapter | MIT or Apache-2.0 per project; early-stage detector, evaluate and pin before adoption | A positive verdict can quarantine content; a negative verdict never grants trust. Project-reported benchmark results are not an independent security guarantee. |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Optional Apache-2.0 framework for organizing model input/output rails and policy flows | Open-source, self-hostable; disable its usage telemetry for the local-first default and avoid remote inference endpoints | Its self-check and model-based rails are additional signals, not authorization or a hard security boundary. |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Local adversarial testing and regression evaluation in CI | MIT-licensed open-source project | Testing finds failures; it does not block attacks at runtime. Keep grader/model configuration local for private corpora. |

The initial runtime requirement is the application-enforced controls above. JailGuard and NeMo are adapters/candidates, not reasons to relax trust boundaries. Benchmark candidate detectors on Aletheia's real document and language mix before selecting thresholds. Do not treat a README accuracy figure as a production guarantee.

## Placement in the system

1. **Acquisition/ingestion:** preserve immutable inputs; attach provenance and trust labels; scan extracted text; quarantine suspicious chunks from AI use; require review for high-impact derived assertions.
2. **Retrieval:** use allow-listed read-only queries, scope filters, and source-rights checks; tag all results as untrusted evidence.
3. **Prompt assembly:** scan each untrusted item, then construct a typed packet with separate policy, user request, and evidence fields.
4. **Generation:** use a local model with no direct tools or credentials; optionally run configured NeMo rails.
5. **Response boundary:** validate schema, citation IDs, rights, and claim support; render safely; keep proposed graph changes in review.
6. **Release process:** run Promptfoo against the live application boundary and confirm blocked tool/action paths with safe stubs.

These controls reduce risk; they do not make prompt injection impossible. Any new agent tool or automatic write path requires a new threat review and approval design.
