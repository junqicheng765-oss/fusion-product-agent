---
name: tiexin-doc
description: Work with Toca wiki/cloud documents and Tencent collaboration Office files in local Windows, macOS, or Linux environments. Use tiexin-cli for production Wiki Markdown, document blocks, attachments, sync, creation, downloads, local installation, initialization, and OAuth. Use the authenticated Tencent collaboration MCP for online Excel/Sheet cell data and formatting, Word fine-grained editing, SmartSheet tables/fields/views/records, SmartCanvas pages, image upload, and export tasks.
---

# Tiexin Doc

## Core Rule

Use the local `tiexin-cli` binary for wiki/cloud document operations. Do not call private inner document endpoints directly. Current CLI usage is userToken-only; do not ask for or use spaceToken.

Existing Wiki/Markdown/document workflows are production-only. Always omit `--env` for those workflows so the CLI keeps its production default.

Tencent collaboration MCP is an additive Office path. Use only the default production profile for Sheet, Word fine editing, SmartSheet, SmartCanvas, and Manage tools. Do not pass `--env` or redirect an existing production document command to another environment.

For detailed command examples and edge cases, read `references/workflows.md` when the task involves more than a single read.

For any Tencent collaboration MCP task, read `references/tencent-office-mcp.md` before calling a tool. Its live MCP schema is authoritative when a bundled example differs.

For MCP errors `402705 file not exist` and `400006 Authorization Invalid`, follow the exact recovery flow in `references/tencent-office-mcp.md`. Do not fall back to a Wiki/Markdown write path, change the target `file_id`, or treat an MCP token failure as a userToken login failure.

## Write Markdown Contract

For `doc +create`, `doc +append`, `doc +markdown-overwrite`, `doc +block-create`, and `doc +block-update`, use only this verified write whitelist: headings, paragraphs, hard line breaks, bold text, block quotes, horizontal rules, ordered and unordered lists, tables, `<br>` line breaks, fenced code blocks, fenced Mermaid blocks, document attachment images, and raw URLs on standalone lines. Treat every format not explicitly listed here as unsupported.

Before every document write, run the deterministic policy check and require `success=true`:

```bash
python scripts/markdown_write_policy.py --input "./content.md"
```

For short `--content` writes, put the exact content in a temporary Markdown file and validate that file first. `wiki_md_sync.py push` runs the same policy automatically and refuses the write with `requiresMarkdownRewrite=true` when violations exist.

Hard prohibitions:

- Never write Markdown links such as `[Example](https://example.com)`. The platform keeps only the label and loses the href. Put the raw URL on its own line.
- Never write inline code such as `` `const a = 1;` ``. The platform may remove the content. Use plain text or a fenced code block.
- Write Markdown images only as `![alt](attachment-download-url)`, where the URL is a Toca stream attachment download URL containing the target document `fileId` and an uploaded `attachmentId`. Reject external image URLs and incomplete attachment URLs.
- Production readback may rewrite `&attachmentId=` as `random<uuid>%E4%B8%8EattachmentId=` and append that marker to the `fileId` value. Treat this as a platform normalization difference: `wiki_md_sync.py` restores the canonical URL before export, comparison, and writeback.
- Before whole-document overwrite or sync push, preserve every existing attachmentId in the same relative order. Never infer preservation from alt text alone.
- Never write HTML other than `<br>`, angle-bracket autolinks/placeholders, reference links, footnotes, task-list checkboxes, strikethrough, or italic Markdown. Use whitelist formats instead.
- Unsupported syntax is allowed only as literal content inside a properly closed fenced code block.

Do not convert code blocks to quotes or silently remove links or image references. Reject unsupported write content before calling the API.

## Required Preflight

Bundled Python helper scripts target Python 3.9+ and use only standard-library dependencies.

1. From this skill directory, check the CLI before touching documents:

```bash
python scripts/tiexin_cli_helper.py doctor --check-auth
```

On Windows, use:

```powershell
python .\scripts\tiexin_cli_helper.py doctor --check-auth
```

2. If `tiexin-cli` is missing, install it with the helper:

```bash
python scripts/tiexin_cli_helper.py install --update-path
```

The install command is idempotent and performs its own second CLI check. When any existing CLI is found at the requested target, on PATH, or at the canonical user install path, it must not download or overwrite the binary. It returns `installed=false`, `reused=true`, and the result of `upgrade --check`. If `upgradeCheck.data.updateAvailable=true`, run `"<commandPath>" upgrade --format json`; otherwise reuse it unchanged. Never call install again merely because another Agent installed the CLI. Use `--force-reinstall` only for explicit repair after the user confirms that the existing binary is damaged.

The helper detects Windows, macOS, and Linux. On macOS it maps Apple Silicon by machine prefix (`arm*` or `aarch64*`) and Intel by x86 prefixes. On Linux, the published artifact currently supports `linux/amd64`; report other Linux architectures as unsupported instead of downloading the wrong binary.

Read the install JSON before running another command. `commandPath` is the absolute executable path; `pathPersisted` reports whether future shells were configured; `pathActive` reports whether the current Agent process already sees the install directory; and `restartRequired` means existing terminal/IDE/Agent processes still have the old PATH. A child installer cannot mutate its parent process environment.

When `pathActive=false`, use the returned absolute `commandPath` for every remaining command in the current task, for example `~/.tiexin-cli/bin/tiexin-cli` on macOS/Linux or `%LOCALAPPDATA%\tiexin-cli\bin\tiexin-cli.exe` on Windows. Do not prepend `export PATH=...`, modify `$env:PATH`, or repeatedly source shell profiles in business commands. Tell the user once that PATH is persisted and existing terminal/IDE/Agent sessions must be restarted; new sessions should use plain `tiexin-cli`.

After installation, verify either plain `tiexin-cli --version` when `pathActive=true`, or `"<commandPath>" --version` otherwise. Do not report the CLI as ready until one of those checks succeeds.

3. If auth is missing or invalid, run:

```bash
tiexin-cli config init
tiexin-cli auth status --check --json
```

Run `config init` as one foreground process with an execution timeout of at least 21 minutes: up to 10 minutes for the user to finish browser authorization, followed by a 10-minute callback-result availability window. If the execution tool yields a running process or session ID, keep waiting on that same process. Do not terminate it, relaunch `config init`, close its terminal, or report success while it is still running. Windows/macOS listen on `127.0.0.1:8765`; Linux uses a detected non-loopback IPv4 address on port `8765`. The callback listener belongs to that process.

When automatic `config init` exits successfully and the auth check is valid, keep the user-facing result concise: say only `tiexin-cli 初始化成功。` Do not explain that an application was created, narrate the browser OAuth steps, display generated application credentials, or discuss whether a separate `auth login` command is needed unless initialization failed or the user explicitly asks for those details.

On local Windows/macOS/Linux, normal business commands such as `doc`, `wiki`, `drive`, and `person` refresh a stored userToken before it expires. If the token cannot be refreshed because the refreshToken is missing, expired, or rejected, the command starts the local OAuth callback flow and retries the original command once. It must not loop. A transient refresh network/5xx failure is reported without clearing the stored token or opening OAuth. Explicit `--user-token` and `--token-file` inputs never trigger browser OAuth.

OpenClaw usually injects userToken and should not need manual login. Do not start browser OAuth in OpenClaw; ask for a fresh injected userToken if auth fails there.

If a business API returns HTTP 401 after a locally valid token was resolved, run `auth status --check` before deciding what failed. Until the platform exposes distinct errors for invalid token and missing permission, do not blindly re-login on every 401; report the requestId and permission context.

For MCP setup, require a current CLI whose `tiexin-cli mcp --help` succeeds. The CLI selects its built-in production Office endpoint, App ID, and token exchange endpoint when `--env` is omitted; never ask the user for any of those values and never add `--url`, `--app-id`, `--token-url`, or `--env`. Do not treat an older published binary as MCP-capable merely because `tiexin-cli --version` succeeds. Register only non-sensitive profile data; never put an Authorization value, userToken, app secret, or tokenized URL in this skill or an MCP profile.

## URL Handling

Extract `fid` from both URL forms:

```text
https://<wiki-host>/wiki?fid=<fileId>
https://<cloud-host>/cloud?fid=<fileId>
```

Use the URL directly when a command supports `--url`; otherwise pass `--file-id <fileId>`.

Pass document URLs directly as quoted `--url` arguments. Do not create or export `URL`, `DOC_URL`, or similar shell/environment variables for one-off commands.

## Workflow

### Capability Routing

Keep the original path for Wiki discovery, Markdown/XML reads, document blocks, attachment-preserving sync, Toca attachment handling, and `DOCUMENT` creation. These rules remain unchanged throughout this skill.

Route these additive scenarios through the Tencent collaboration MCP:

| User intent | Route |
| --- | --- |
| Read/write/style cells, formulas, rows, columns, filters, freeze panes, links, images, or worksheets | Sheet tools |
| Find/replace text, inspect outline/structure/images, insert rich content, comments, tasks, tables, or page breaks in Word | Doc tools |
| Manage structured tables, views, fields, and records | SmartSheet tools |
| Read or edit page/block-based intelligent documents | SmartCanvas tools |
| Upload an image for an MCP write or export an Office file | Manage tools |

Do not route ordinary Wiki Markdown edits to Doc or SmartCanvas merely because both can edit text. Do not use local spreadsheet libraries to mutate a Tencent online Sheet when its MCP tools are available.

Before every MCP write, resolve the exact `file_id` and subtype, then call the corresponding read/structure tool. After the write, call the matching read tool and verify the targeted value, structure, or record. For delete/clear operations, snapshot the affected IDs or range, state the exact impact, obtain user confirmation, and do not expand the requested scope.

### Read/View

Use:

```bash
tiexin-cli doc +detail --url "<wiki-or-cloud-url>" --format json
tiexin-cli doc +markdown-content --url "<wiki-or-cloud-url>" --format json
tiexin-cli doc +blocks-list --url "<wiki-or-cloud-url>" --format json
```

When a user asks to generate cases from a wiki document, read Markdown first, then generate the cases in conversation or write them to a new wiki document.

### Wiki Discovery, Children, And History

All commands in this flow use the current `userToken`; results are limited to Wiki content the signed-in user can access.

Fuzzy-search directories or documents across every accessible Wiki space:

```bash
tiexin-cli wiki +search \
  --query "<directory-or-document-name>" \
  --search-type NAME \
  --size 50 --all --format json
```

Do not require `--wiki-space-id` for the normal discovery flow. Only pass it when the user explicitly asks to constrain the search to one known knowledge base. Use `oriFileName` as the clean title because `fileName` may contain search-highlight HTML.

Resolve knowledge-base metadata from a known Wiki node:

```bash
tiexin-cli wiki +space-info --url "https://wiki.17u.cn/wiki?fid=<fileId>" --format json
```

List direct children of a known Wiki directory:

```bash
tiexin-cli wiki +children-list \
  --parent-url "https://wiki.17u.cn/wiki?fid=<parentFid>" \
  --format json
```

This command is not paginated. To traverse descendants, repeat it for entries where `hasChild=true` and deduplicate by `fileId`.

For cloud document directories, use the paginated child summary command:

```bash
tiexin-cli doc +children-list \
  --parent-url "https://toca.17u.cn/cloud?fid=<parentFid>" \
  --size 50 --all --format json
```

Require the user to provide a real cloud directory URL for this flow. Extract its `fid` through `--parent-url`; do not call `doc +root` to discover or enumerate children. The `doc +root` ID is a create-only parent accepted by `file/new` but rejected by `files/summary`. If no cloud directory URL is available, ask the user for one instead of guessing a parentId from a document or root response.

Only self-developed entries with `contentType=DOCUMENT` support XML/Markdown content and history reads. List history, select a returned `versionId`, then fetch that exact version:

```bash
tiexin-cli doc +history-list --file-id "<fileId>" --size 100 --all --format json
tiexin-cli doc +markdown-content --file-id "<fileId>" --version-id "<versionId>" --format json
tiexin-cli doc +xml-content --file-id "<fileId>" --version-id "<versionId>" --format json
```

Concrete versions may be nested under `history[].dailyVersions[].userVersions[]`. The CLI does not expose a version-diff command; fetch the required versions and compare their returned content only when the user asks.

Download `EXCEL`, `PPT`, uploaded files, and other non-`DOCUMENT` entries:

```bash
tiexin-cli stream +download --file-id "<fileId>" --out "./downloads" --format json
```

Some Wiki-hosted office nodes download as a small Windows Internet Shortcut containing the original document URL, while native office uploads download as the actual binary. Treat the downloaded artifact as authoritative and do not parse a shortcut as Excel or PPT content.

### Wiki Local Markdown Sync

Use this workflow when the user wants to paste a wiki URL, save the requirement document as local Markdown, edit it locally for SDD/OpenSpec-style work, and push the edited Markdown back to the wiki.

Export wiki to local Markdown and create sync state:

```bash
python scripts/wiki_md_sync.py export --url "<wiki-or-cloud-url>" --local "./requirements.md" --overwrite
```

Check whether local or remote changed:

```bash
python scripts/wiki_md_sync.py status --local "./requirements.md"
```

Preview the push request:

```bash
python scripts/wiki_md_sync.py push --local "./requirements.md" --dry-run
```

Push local Markdown back to wiki:

```bash
python scripts/wiki_md_sync.py push --local "./requirements.md" --yes
```

The sync file is the attachment-preserving writeback source of truth. `wiki_md_sync.py` canonicalizes platform-mutated attachment URLs during every read, then compares ordered attachmentIds before and after a push. It allows new uploaded attachment images and blocks a push that removes or reorders an existing attachment.

Platform Markdown readback may prepend a synthetic `<br>` to every non-separator table cell. Always use `wiki_md_sync.py` for synchronized export, pull, status, and post-push verification: it removes only delimiter-leading table-cell `<br>` values outside fenced code. It preserves authored line breaks inside a cell such as `A<br>B`, non-table `<br>`, and literal examples inside fenced code. Never globally remove `<br>` from document Markdown.

Before any whole-document push/overwrite, require the write-policy validator to pass. Valid Toca document attachment images and `<br>` are allowed; ordinary Markdown links, external image URLs, and HTML other than `<br>` remain blocked.

For image-aware verification, require all of these:

1. The write response succeeds and returns current blockIds.
2. `blocks-list` contains an `image` block at the expected position.
3. Markdown or XML readback still contains the expected attachmentId after URL normalization.
4. The original `fileId + attachmentId` download succeeds. When byte identity matters, compare SHA-256 before and after writeback.

The sync script retries readback and compares exact, wiki-canonical, platform-semantic, then content-equivalent content. The final mode verifies visible text order and fenced code while tolerating platform paragraph/block merging. After a push, it preserves the authored local Markdown and stores the actual remote readback as the baseline; `status` uses the same tiered comparison so platform formatting does not appear as a local edit. Every real push saves the remote-before, local-pushed, remote-after, and verification report under `.wiki-sync/push-history/`.

For every export, pull, status, and post-push verification read, the sync script reads both `doc +markdown-content` and `doc +xml-content`. It replaces fenced code bodies with the corresponding XML `<codeblock>` or `<mermaid>` text before saving or comparing Markdown. Both XML element types participate in their original document order, and `<mermaid>` is treated as language `mermaid`. This removes platform-added Markdown escaping such as `!\[x\](url)` without touching legitimate backslashes in Java, regular expressions, Windows paths, or Mermaid source. Code block count and language must align; otherwise stop instead of guessing.

If code block reconciliation fails, do not fall back to a hand-written shell pipeline, interpolate CLI JSON into Python source, or save only `markdown-content` as a synchronized local file. Report the reconciliation error and the Markdown/XML code block counts or language mismatch. A raw Markdown snapshot has no sync baseline, no XML code recovery, no conflict detection, and must not be presented as a successful `wiki_md_sync export`.

Wiki Markdown readback may collapse ordinary inline links to their display text. Attachment images are verified separately by attachmentId and are never considered preserved from alt text alone.

If the overwrite API succeeds but readback still differs, treat `success=true`, `writeSucceeded=true`, `verified=false`, and `syncStatus=written_needs_review` as a successful write that needs human review. Do not retry the overwrite automatically. Use the returned artifact paths to review the difference; the script advances the baseline to the actual remote readback while preserving the authored local file.

If `status` reports `conflict=true`, do not push blindly. Pull the latest remote into a separate review flow or ask the user before using `--force`.

### Standard Markdown With Parsed Images

When the downstream task needs complete document meaning, do not leave image attachments as raw wiki links. Generate standard Markdown:

1. Read the full Markdown and save `data.data` as `raw.md`. Keep this attachment-preserving source unchanged; `standard.md` is a separate analysis artifact.
2. Extract image attachment positions:

```bash
python scripts/standardize_markdown_images.py extract --input raw.md --output image-manifest.json
```

3. Download each image in the manifest with `wiki +attachment-download`. If every endpoint returns `code=116 文件不存在`, tell the business user that the source attachment is missing or damaged and ask them to check the original document. Keep the original image reference at the same position and do not invent its content.
4. Inspect each downloaded image with the available visual inspection tool. For screenshots, transcribe important visible text; for diagrams, preserve node labels and flow meaning. When vision is available, the parsed text replaces the image only in `standard.md` at the same logical position.
5. Create `replacements.json` with `attachmentId` or `index` and `replacementMarkdown`.
6. Replace the original image Markdown in-place:

```bash
python scripts/standardize_markdown_images.py replace --input raw.md --replacements replacements.json --output standard.md --require-no-images
```

If the current model or runtime has no visual inspection capability, do not invent image content. Keep the original image Markdown at the same position:

```bash
python scripts/standardize_markdown_images.py replace --input raw.md --output standard.md --unresolved keep
```

Do not claim the standard Markdown is complete until every image attachment is downloaded or explicitly marked unresolved at its original position.

`standard.md` with parsed image replacements is analysis-only and must never be passed directly to `wiki_md_sync.py push` or `doc +markdown-overwrite`. Apply text edits to the canonical attachment-preserving sync Markdown instead.

### Diagram Insertion

When asked to draw a sequence diagram and put it at a specified position, prefer Mermaid Markdown over a rendered bitmap:

1. Read the document with `doc +markdown-content` and inspect blocks:

```bash
tiexin-cli doc +blocks-list --file-id "<fileId>" --format json
```

If the block array is empty, retry the command every two seconds for up to 30 seconds. Newer CLI builds may expose `--wait-timeout`, `--poll-interval`, and `--require-ready`; use them only when `doc +blocks-list --help` lists them. A normalized newer response uses `data.data` as the block array, adds `blockId` as an alias for the platform `id`, and reports readiness under `data.blockIndex`.
2. Resolve the specified position to a `targetBlockId`. If the user only gives a heading or nearby text, use `blocks-list` and, if needed, `block-get` to identify the target.
3. Create a fenced Mermaid block such as:

````markdown
```mermaid
sequenceDiagram
    participant User as 用户
    participant Biz as 业务系统
    participant SSO as 统一登录
    User->>Biz: 访问受保护页面
    Biz-->>User: 跳转授权地址
    User->>SSO: 登录并授权
    SSO-->>Biz: 回调 code + state
    Biz->>SSO: code 换 access_token
    Biz->>SSO: access_token 获取用户信息
    Biz-->>User: 建立登录态并返回原页面
```
````

4. Dry-run the insert:

```bash
tiexin-cli doc +block-create --file-id "<fileId>" --target-block-id "<targetBlockId>" --content-file ./diagram.md --dry-run --format json
```

5. Execute with `--yes`. In the normalized CLI response, `data.blockId` is the first block created by this request and ordered `data.blockIds` contains every block created by this request. Pair `data.blockIds` positionally with the submitted top-level Markdown blocks; for a single-block write, use `data.blockId` directly.
6. Read the current Markdown back and verify the diagram appears at the requested anchor. If `data.blockIds` is absent or its count differs from the submitted top-level block count, fall back to `blocks-list`; never invent an ID.

If polling returns `BLOCK_INDEX_NOT_READY`, the Markdown body may still be fully available. Do not invent a block ID and do not treat the document as empty. Read the whole Markdown, insert the Mermaid fence after the exact requested heading or nearby text in a local working copy, then use the local sync workflow or `doc +markdown-overwrite` to write it back. Dry-run first, preserve conflict checks, and verify the Mermaid fence and surrounding anchor text by reading the whole Markdown again. Ask the user only when the textual insertion position is ambiguous.

For an editable diagram, prefer Mermaid. For a rendered PNG/JPG/SVG or screenshot, use the document attachment upload workflow below and insert the canonical attachment download URL as Markdown image syntax. Do not use `drive +upload`, OSS URLs, external image URLs, or HTML `<img>`.

### Create/Add

Create a new document according to the available context:

- If there is a source wiki/cloud document, get source detail and read `data.data.parentId`. Treat that value as a directory parent ID and use it directly when creating the new document. Do not call `doc +validate-directory` on it first; some valid cloud parent IDs are directory IDs that cannot be read by the file detail API.
- If the user only asks to create a document and there is no source document link, get the current user's cloud document root and use its `docRootId` as the create parent:

```bash
tiexin-cli doc +root --format json
```

For short prose-only content with no explicit parent, `doc +create` is acceptable and will create under the cloud document root:

```bash
tiexin-cli doc +create --title "<title>" --content-file ./draft.md --yes --format json
```

For short prose-only source-derived content, pass the source `parentId` directly:

```bash
tiexin-cli doc +create --parent-id "<parentId>" --title "<title>" --content-file ./draft.md --yes --format json
```

For source-derived documents, long content, or code-heavy content, create the document first with `api invoke doc.file.new-document` using the chosen parent ID, then write full Markdown with `doc +markdown-overwrite`. This avoids Markdown/code sanitation in create/append paths.

After any document creation, read the document URL from the create response instead of synthesizing it. For `api invoke doc.file.new-document`, use `data.data.fileUrl`; for `doc +create`, use the returned `fileUrl` when present. If a shortcut response does not include a URL, follow up with `doc +detail` and use the returned `fileUrl`. Include that URL in the final answer.

### Update

For whole-document replacement:

```bash
tiexin-cli doc +markdown-overwrite --url "<wiki-or-cloud-url>" --content-file ./draft.md --yes --format json
```

Document attachment images and `<br>` may be included after the write-policy validator passes. Preserve existing attachment IDs and order.

Use `doc +block-update` only for a small, local replacement. This skill imposes a hard limit of at most five submitted top-level Markdown blocks per `block-update` call. Never use one `block-update` to reformat a whole document, replace multiple sections, or submit content whose top-level block count is uncertain. Use `doc +markdown-overwrite` for those cases.

Before every `block-update`, save the current `doc +markdown-content` response and `doc +blocks-list` result. A failed `block-update` is not guaranteed to be atomic: the platform may return `获取文档内容失败` after rebuilding blocks, invalidating the old blockId, changing block types, or removing adjacent content. After any error, do not retry with the old blockId and do not claim that the document is unchanged. Immediately read Markdown and the block list again and compare them with the snapshot. Restore with `markdown-overwrite` only from attachment-preserving Markdown that passes policy validation.

For incremental append, use CLI 0.0.22 or later:

```bash
tiexin-cli doc +append --url "<wiki-or-cloud-url>" --content "追加内容" --yes --format json
```

`doc +append` must dry-run to an open-api URL:

```text
/open-api/stream/api/file/content/markdown/{fileId}/blocks
```

For a non-empty document, the CLI resolves the current last block and sends it as `targetBlockId`, so `+append` adds content at the document end. A block create request without `targetBlockId` is inserted at the beginning by the platform and must not be used as append behavior.

After `doc +block-create` or a policy-compliant `doc +block-update`, use `data.blockId` as the first current block ID and ordered `data.blockIds` as all block IDs produced by that request. Pair the submitted top-level Markdown blocks and returned IDs by array position. The platform replaces an updated block, so discard the old blockId after a successful update. Use `blocks-list` only as a compatibility fallback when `blockIds` is missing or its count differs from the submitted block count.

If it dry-runs to `toca-inner.../yjs-parsing`, upgrade the CLI first.

### Delete/Cleanup

`tiexin-cli` 0.0.22 does not expose whole-document deletion. Do not claim a wiki/cloud file was deleted unless an explicit file-delete API exists and was verified.

Supported cleanup operations:

- Delete a Markdown block when a valid blockId is known:

```bash
tiexin-cli doc +block-delete --file-id "<fileId>" --block-id "<blockId>" --yes --format json
```

- Remove or replace document content with `doc +markdown-overwrite`.
- For test documents, prefer appending a cleanup marker or overwriting with a short "test complete" note.

### Attachment Download

Use:

```bash
tiexin-cli wiki +attachment-download --file-id "<wikiFileId>" --attachment-id "<attachmentId>" --out "./downloads" --format json
```

Only use `wiki +attachment-download` for wiki document attachment IDs. If the raw readback contains the platform `random<uuid>与attachmentId=` form, extract the original attachmentId and use the actual target document fileId for download.

If production returns `code=116 文件不存在` on the open-api endpoint, or `code=103 缺失用户上下文` / `code=109 权限不足` on a `toca-stream.../stream/api/file/attachment/download` fallback, treat it as a platform attachment-contract problem rather than a bad local file path. Report the requestId(s), the fileId, and the attachmentId; do not expose the token. Do not claim the attachment was downloaded until a nonzero local file exists.

If a logged-in browser is available and the wiki page visibly renders the attachment, a browser media fallback may be attempted for an image preview, but it is not equivalent to a verified original attachment download unless the saved file is nonzero and visually matches the intended attachment. A downloaded placeholder image is a failure.

### Document Image Upload

First require `tiexin-cli wiki +attachment-upload --help` to succeed. If the shortcut is missing, run the idempotent helper install flow and apply the reported CLI upgrade before continuing; do not fall back to `drive +upload`.

For a newly uploaded image only, trim outer transparent and near-white margins before determining native dimensions. Use the bundled deterministic PNG preprocessor:

```bash
python scripts/trim_image_whitespace.py \
  --input "./diagram.png" \
  --output "./diagram-trimmed.png" \
  --padding 24 --white-threshold 250 --alpha-threshold 8 --format json
```

Use the trimmed output as the upload input. The script rejects unsupported or empty PNGs and reports the input/output dimensions and crop box. Never upload the untrimmed source when the result reports `trimmed=true`. If the source is not an 8-bit non-interlaced PNG, convert it to PNG first; do not silently skip preprocessing.

Then determine the trimmed image's native pixel dimensions and choose a display size that preserves the aspect ratio:

- Ordinary content image: start from `400` px wide. A 4:3 image therefore uses `width=400&height=300`.
- Dense screenshot, architecture diagram, sequence diagram, or full-row visual: use up to `720` px wide when the text/details would be unreadable at 400 px.
- Portrait image: use up to `360` px wide. Small logo or icon: use up to `240` px wide.
- Never upscale beyond the native image width. Compute `height = round(width * nativeHeight / nativeWidth)` and keep both values between 1 and 4096.
- If native dimensions cannot be determined, use `400x300` as the fallback and tell the user it is a default display size.

These sizing rules apply only when inserting a newly uploaded image. Do not add or change width/height on existing document images, attachment downloads, exports, or unrelated writeback.

Upload the new image with the selected display size:

```bash
tiexin-cli wiki +attachment-upload --file-id "<targetFileId>" --file "./image.png" --file-name "image.png" --product-type CLOUD_DOCUMENT --image-width 400 --image-height 300 --yes --format json
```

Use `data.data.attachmentUrl` returned by the upload. It is built from the uploaded `attachmentId`, the original command argument `fileId`, and the selected image dimensions. For production, the URL must use `https://toca-stream-api.17u.cn`; never generate a new `toca-stream.17usoft.com` link. When an older CLI does not accept the size flags or return `attachmentUrl`, use the request `fileId`, returned `attachmentId`, and selected width/height to build:

```markdown
![image.png](https://toca-stream-api.17u.cn/stream/api/file/attachment/download/<attachmentId>?fileId=<targetFileId>&width=400&height=300)
```

This path-style URL is for Markdown image insertion after upload. Do not substitute the separate `wiki +attachment-download` request URL. Insert `data.data.attachmentUrl` with `doc +append` or `doc +block-create`. Platform Markdown readback may normalize it to a legacy query-style `toca-stream...` URL and omit width/height even when the image block has persisted them. For this new-insertion flow, verify the image block XML: `width` must equal the selected width and `ratio` must imply the selected height. Do not infer or reapply dimensions during later overwrite/sync flows. Those flows still normalize the attachment URL for safe writeback, but image sizing is outside their scope. Also verify the normalized attachmentId and a successful download using the original `fileId + attachmentId`. Do not fail solely because raw Markdown/XML contains the platform random marker.

### Generic File Upload

Use `drive +upload` only for generic cloud-drive file upload:

```bash
tiexin-cli drive +upload --parent-id "<parentDirectoryOrDocFileId>" --file "./local-file.png" --file-name "local-file.png" --dry-run --format json
tiexin-cli drive +upload --parent-id "<parentDirectoryOrDocFileId>" --file "./local-file.png" --file-name "local-file.png" --yes --format json
```

The shortcut posts the file body as `application/octet-stream` to:

```text
/open-api/stream/api/file/upload/stream
```

`parent-id` may be a directory fileId or a target wiki document fileId. When `parent-id` is a document fileId, the upload response returns a `data.data.files[0].fileId` whose `parentId` is that document. Verify the returned file with `stream +download`.

Do not use a generic drive upload `fileId` or `fileUrl` to insert an image. Document images must use `wiki +attachment-upload`.

## Verification Checklist

For write tasks, verify all of the following before reporting success:

- `auth status --check` is valid for the target env.
- The target fileId and URL are correct.
- Newly created document URLs come from the create/detail response `fileUrl`, not from hand-built URL strings.
- `--dry-run` for write operations points to the expected open-api endpoint.
- Existing attachmentIds remain present in the same relative order; platform-mutated URLs are normalized before comparison.
- The write command returned success and a requestId.
- A follow-up read proves the content changed.
- For attachments, the downloaded file exists and has nonzero size.

## Regression Test Cases

- Image preprocessing: run `python scripts/trim_image_whitespace.py` on a PNG with a large transparent or near-white border; require `trimmed=true`, smaller output dimensions, and a valid output PNG.
- Empty image rejection: run the same script on an all-white or fully transparent PNG; require a nonzero exit code and do not upload the source.
- Upload sizing: calculate `image-width/image-height` from the trimmed output, then verify the image block XML `width` and `ratio` match that trimmed aspect ratio.

## Known References

Production validation reference:

```text
https://wiki.17u.cn/wiki?fid=4fda26b5d14b48779bccab35abe4ab79
```
