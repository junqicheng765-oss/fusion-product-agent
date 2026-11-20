# tiexin-doc workflows

## Table of Contents

1. Install and auth
2. Read wiki/cloud documents
3. Sync wiki documents with local Markdown
4. Create a derived document from a source wiki document
5. Update or append content
6. Delete or clean up content
7. Download attachments
8. Upload and insert document images or generic files
9. Generate standard Markdown with parsed images
10. Insert sequence diagrams at a target block
11. Test and validation commands
12. Failure handling
13. Tencent collaboration MCP Office workflows

## 1. Install and auth

Check local CLI:

```bash
tiexin-cli --version
tiexin-cli auth status --check --json
```

If missing, run the bundled helper:

```bash
python scripts/tiexin_cli_helper.py install --update-path
```

`install` has an internal duplicate-install guard in addition to the preceding doctor check. Existing binaries are preserved and checked with `upgrade --check`; the JSON result uses `reused=true` and `installed=false`. Run `commandPath upgrade` only when that check reports `updateAvailable=true`. Never reinstall because a second Agent has a stale PATH view. `--force-reinstall` is an explicit repair operation, not a normal update path.

The install result includes `commandPath`, `pathPersisted`, `pathActive`, and `restartRequired`. PATH changes are persisted for future shells, but no installer subprocess can update the already-running parent Agent process. If `pathActive=false`, invoke the absolute `commandPath` for the rest of the current task and tell the user to restart existing terminal/IDE/Agent sessions. Never add `export PATH=...` or `$env:PATH=...` to each document command.

Windows install target:

```text
%LOCALAPPDATA%\tiexin-cli\bin\tiexin-cli.exe
```

macOS install target:

```text
~/.tiexin-cli/bin/tiexin-cli
```

Linux amd64 install target:

```text
~/.tiexin-cli/bin/tiexin-cli
```

The helper selects the production `linux` artifact only on `linux/amd64`. Do not attempt to install it on Linux ARM.

Initialize outside OpenClaw:

```bash
tiexin-cli config init
```

After a successful automatic init and valid auth check, the Agent's user-facing message must be only: `tiexin-cli 初始化成功。` Keep automatic application creation, OAuth implementation details, generated credentials, and follow-up login commentary out of the response unless the command failed or the user explicitly asks how initialization works.

Windows/macOS callback URL:

```text
http://127.0.0.1:8765/callback
```

On Linux, `config init` detects a non-loopback local IPv4 address and registers `http://<local-ip>:8765/callback`. Keep that exact listener process running until authorization completes.

Local Windows/macOS/Linux business commands refresh a stored userToken within five minutes of expiry. Use this decision table:

| State | Expected behavior |
| --- | --- |
| Access token valid | Run the business command directly. |
| Access token near expiry; refreshToken valid | Refresh once, persist rotated token metadata, then run the command. Concurrent commands share the refresh lock. |
| RefreshToken missing, expired, or rejected | Clear unusable stored token, start fixed-port OAuth, persist the new token, then retry the original command once. Never loop. |
| Refresh endpoint network error or HTTP 5xx | Keep stored token state and report the transient error; do not open OAuth. |
| Explicit `--user-token` or `--token-file` | Never open OAuth automatically; report the supplied credential failure. |
| OpenClaw runtime | Never open local browser OAuth; use the injected userToken/token-file refresh path or request a fresh host credential. |
| `auth status --check` | Diagnostic only; never auto-open the browser. |

The OAuth listener accepts only the active `state`, requires a non-empty `code`, waits at most ten minutes in normal commands, and always closes `127.0.0.1:8765` after success, rejection, or timeout.

## 2. Read wiki/cloud documents

Both URL styles are valid:

```bash
tiexin-cli doc +markdown-content --url "<wiki-or-cloud-url>" --format json
```

Pass the quoted URL directly to `--url`. Do not assign it to a temporary or exported `URL`/`DOC_URL` shell variable.

Read metadata:

```bash
tiexin-cli doc +detail --file-id "<fileId>" --format json
```

For cloud child listing, require a real cloud directory URL supplied by the user:

```bash
tiexin-cli doc +children-list \
  --parent-url "https://toca.17u.cn/cloud?fid=<directoryFid>" \
  --size 50 --all --format json
```

Do not substitute the `doc +root` result. It is accepted as a creation parent by `file/new` but is not listable through `files/summary`. If the user did not provide a cloud directory URL, ask for it.

Read blocks:

```bash
tiexin-cli doc +blocks-list --file-id "<fileId>" --format json
```

## 3. Sync Wiki Documents With Local Markdown

Use this when a wiki requirement document must be edited locally, for example before an SDD/OpenSpec-style development workflow, and then pushed back to wiki.

Export the wiki document to local Markdown and create a local baseline:

```bash
python scripts/wiki_md_sync.py export --url "<wiki-or-cloud-url>" --local "./requirements.md" --overwrite
```

This writes:

- `requirements.md`: editable local Markdown.
- `requirements.md.wiki-sync.json`: sync state with env, fileId, and base hash.
- `.wiki-sync/requirements.md.base.md`: baseline remote content used for conflict checks.

Check sync state:

```bash
python scripts/wiki_md_sync.py status --local "./requirements.md"
```

Interpretation:

- `localChanged=true`, `remoteChanged=false`: safe to push.
- `localChanged=false`, `remoteChanged=true`: safe to pull.
- `conflict=true`: both local and remote changed since export; do not push without user confirmation.

Preview push:

```bash
python scripts/wiki_md_sync.py push --local "./requirements.md" --dry-run
```

Push local Markdown back to wiki:

```bash
python scripts/wiki_md_sync.py push --local "./requirements.md" --yes
```

Before any whole-document push/overwrite, run the write-policy validator. Valid Toca attachment images and `<br>` are allowed. `wiki_md_sync.py` canonicalizes the platform-mutated image URL and requires every existing attachmentId to remain in the same relative order.

Refresh local Markdown from wiki when local has no edits:

```bash
python scripts/wiki_md_sync.py pull --local "./requirements.md"
```

Use `--force` only after user confirmation. `push --yes --force` overwrites remote changes; `pull --force` overwrites local changes.

The script verifies a successful push with up to three readback attempts and exact, wiki-canonical, platform-semantic, then content-equivalent comparison. The last mode compares visible text order while keeping fenced code strict, so platform paragraph/block merging does not create a false failure. Wiki Markdown readback may remove blank lines, merge paragraphs, collapse displayed links, and normalize tables or list markers. The authored local Markdown is preserved, the actual remote readback becomes the baseline, and `status` uses the same tiered comparison so expected platform formatting does not appear as a local edit.

Every real push writes `remote-before.md`, `local-pushed.md`, `remote-after.md`, and `verification-diff.json` under `.wiki-sync/push-history/`. If overwrite succeeds but readback remains different, the command returns `success=true`, `writeSucceeded=true`, `verified=false`, and `syncStatus=written_needs_review`. Do not retry the overwrite automatically. Review the returned artifacts; the script advances the baseline to actual remote content but leaves the authored local file unchanged.

Wiki Markdown readback may collapse ordinary inline links to their display text. For images, compare attachmentId semantics rather than the raw URL string.

## 4. Create a Derived Document From a Source Wiki Document

Use this when the user asks to create a new document based on an existing wiki/cloud document, then write generated content into the new document.

1. Detail the source:

```bash
tiexin-cli doc +detail --url "<sourceUrl>" --format json
```

2. Extract `parentId` from `data.data.parentId`. Treat this value as the directory parent ID for creating the derived document. Do not validate it with `doc +validate-directory`; cloud parent IDs can be valid creation parents even when the file detail API cannot read them as files.

If there is no source document link and the task is simply to create a new document, get the current user's cloud document root and use the returned `docRootId` as `parentId`:

```bash
tiexin-cli doc +root --format json
```

For short prose-only content, `doc +create` can use the chosen parent directly:

```bash
tiexin-cli doc +create --parent-id "<parentId>" --title "<title>" --content-file ./draft.md --yes --format json
```

3. Create a new empty document with stable body JSON:

```json
{"parentId":"<parentId>","fileName":"<title>","newFileType":"DOCUMENT"}
```

```bash
tiexin-cli api invoke doc.file.new-document --body-file ./create-body.json --yes --format json
```

Use `--body-file` on Windows when the body contains JSON quotes; PowerShell can strip quotes when JSON is passed directly through `--body`.

After creation, extract both IDs from the create response:

- `data.data.fileId`: use this for later write/read commands.
- `data.data.fileUrl`: use this exact URL in the final answer. Do not hand-build the wiki/cloud link when the create API has returned `fileUrl`.

If a higher-level shortcut such as `doc +create` does not expose `fileUrl`, call `doc +detail` for the new `fileId` and use the returned `data.data.fileUrl`.

4. Write full content:

```bash
tiexin-cli doc +markdown-overwrite --file-id "<newFileId>" --content-file ./draft.md --yes --format json
```

5. Read back:

```bash
tiexin-cli doc +markdown-content --file-id "<newFileId>" --format json
```

When reporting success to the user, include the `fileUrl` captured from the create response or confirmed by detail readback.

## 5. Update or append content

Before every write, validate the exact Markdown file:

```bash
python scripts/markdown_write_policy.py --input "./draft.md"
```

Proceed only when the validator returns `success=true`. The write whitelist is limited to headings, paragraphs, hard line breaks, bold text, block quotes, horizontal rules, ordered/unordered lists, tables, `<br>`, fenced code blocks, fenced Mermaid blocks, Toca document attachment images, and standalone raw URLs.

Do not write these unsupported forms:

- `[label](url)`: href is lost; use the raw URL on its own line.
- Inline backticks: content may be removed; use plain text or a fenced code block.
- Markdown images with external URLs or without both `fileId` and `attachmentId`.
- HTML other than `<br>`, angle-bracket links/placeholders, reference links, footnotes, task lists, strikethrough, or italic Markdown.

`wiki_md_sync.py push` enforces the same rules and returns `requiresMarkdownRewrite=true` before any API write when unsupported syntax is present.

Whole-document update:

```bash
tiexin-cli doc +markdown-overwrite --file-id "<fileId>" --content-file ./draft.md --dry-run --format json
tiexin-cli doc +markdown-overwrite --file-id "<fileId>" --content-file ./draft.md --yes --format json
```

For overwrite content, ordinary Markdown links remain unsupported. Toca attachment images are supported when their canonical URL contains both `fileId` and `attachmentId`.

Do not place required business text inside inline-code backticks. Production Markdown conversion may remove inline-code content; use plain text or a fenced code block and verify the readback after writing.

Block update safety policy:

1. Read and save the current Markdown and block list before calling `doc +block-update`.
2. Count the submitted top-level Markdown blocks. Allow at most five in one call.
3. Use `block-update` only for one local edit. For whole-document formatting, multiple sections, or uncertain block counts, use `doc +markdown-overwrite` instead.
4. Treat every failed `block-update` as potentially non-atomic. An error such as `获取文档内容失败` may still rebuild blocks and invalidate IDs.
5. After success or failure, read Markdown and blocks again. Never retry a failed update with the old blockId. If content changed unexpectedly, restore from canonical attachment-preserving Markdown that passes the write policy.

Attachment image write policy:

1. Allow only Toca stream attachment download URLs with both target `fileId` and uploaded `attachmentId`.
2. Normalize raw readback shaped as `fileId=<fileId>random<uuid>与attachmentId=<attachmentId>` back to `fileId=<fileId>&attachmentId=<attachmentId>`.
3. Snapshot ordered attachmentIds before writing and block missing or reordered IDs.
4. After writing, require an image block, the expected attachmentId after normalization, and a successful download with the original `fileId + attachmentId`.
5. When byte identity matters, compare SHA-256 before and after writeback.

Append:

```bash
tiexin-cli doc +append --file-id "<fileId>" --content "append text" --dry-run --format json
tiexin-cli doc +append --file-id "<fileId>" --content "append text" --yes --format json
```

In CLI 0.0.22+, the dry-run URL must be:

```text
https://toca.17u.cn/open-api/stream/api/file/content/markdown/<fileId>/blocks
```

## 6. Delete or clean up content

Whole-document deletion is not exposed by current CLI. Use content cleanup instead.

Delete a known block:

```bash
tiexin-cli doc +block-delete --file-id "<fileId>" --block-id "<blockId>" --dry-run --format json
tiexin-cli doc +block-delete --file-id "<fileId>" --block-id "<blockId>" --yes --format json
```

Clean a test document:

```bash
tiexin-cli doc +markdown-overwrite --file-id "<fileId>" --content "# Test complete\n\nCleaned up after validation." --yes --format json
```

## 7. Download attachments

When Markdown contains URLs like:

```text
.../attachment/download?fileId=<fileId>&attachmentId=<attachmentId>
```

download with:

```bash
tiexin-cli wiki +attachment-download --file-id "<fileId>" --attachment-id "<attachmentId>" --out "./downloads" --format json
```

Validate:

- Command success is true.
- Output file exists.
- Output file size is greater than zero.

Known attachment failure boundary:

- `code=116 文件不存在` from the production open-api attachment route means it did not find the requested wiki attachment.
- `code=103 缺失用户上下文` or `code=109 权限不足` from the production stream attachment route means the service did not accept the user context available to the CLI.
- In either case, collect the command output requestId(s), `fileId`, and `attachmentId`, then ask the doc/stream platform owner to expose a userToken-compatible open-api route or document the required context injection. Do not retry with spaceToken; current tiexin-doc usage is userToken-only.

Browser fallback:

- Use only after the CLI command fails and the task needs best-effort extraction from a page the user can already access.
- Open the wiki page in a logged-in browser, scroll until the attachment image is visible, and use the browser media/page-assets capability to save the visible media.
- Validate the saved file exists, has nonzero size, and is not a generic placeholder. If the page only renders a placeholder or the original download URL still returns 400/401, report the platform boundary instead of claiming attachment download success.
- A successful download must return `success=true`, create a nonzero local file, and preserve the expected file signature.

## 8. Upload files

Use `drive +upload` for generic cloud-drive file upload. This shortcut maps to:

```text
POST /open-api/stream/api/file/upload/stream
```

Dry-run first:

```bash
tiexin-cli drive +upload --parent-id "<parentDirectoryOrDocFileId>" --file "./diagram.png" --file-name "diagram.png" --dry-run --format json
```

Execute:

```bash
tiexin-cli drive +upload --parent-id "<parentDirectoryOrDocFileId>" --file "./diagram.png" --file-name "diagram.png" --yes --format json
```

You can also pass a parent URL:

```bash
tiexin-cli drive +upload --parent-url "<parent-url>" --file "./diagram.png" --yes --format json
```

Use `drive +upload` only for generic file upload. For document image insertion, use:

```bash
tiexin-cli wiki +attachment-upload --help
tiexin-cli wiki +attachment-upload --file-id "<targetFileId>" --file "./image.png" --file-name "image.png" --product-type CLOUD_DOCUMENT --image-width 400 --image-height 300 --yes --format json
```

If the help check fails because the shortcut is absent, run the Skill's idempotent CLI install/upgrade flow first. Do not use `drive +upload` as a fallback.

Before sizing or uploading a newly generated PNG, trim outer transparent and near-white margins:

```bash
python scripts/trim_image_whitespace.py \
  --input "./diagram.png" \
  --output "./diagram-trimmed.png" \
  --padding 24 --white-threshold 250 --alpha-threshold 8 --format json
```

Use `diagram-trimmed.png` for the upload. Stop on an unsupported format or an image with no content; do not fall back to the untrimmed PNG. Inspect the JSON dimensions and crop box. This sizing applies only to the trimmed newly uploaded image: preserve its aspect ratio and choose a width for the document layout: 400 px for ordinary content, up to 720 px for dense full-row diagrams/screenshots, up to 360 px for portrait images, and up to 240 px for icons/logos. Never upscale beyond native width. Compute the proportional height. Use 400x300 only when dimensions are unavailable. Do not add or change dimensions on existing images.

Use `data.data.attachmentUrl` from the upload response. The CLI constructs it from the returned `attachmentId`, request `fileId`, and selected dimensions. Production uploads must return the `toca-stream-api.17u.cn` host. With an older CLI that lacks this field or the size flags, construct:

```markdown
![image.png](https://toca-stream-api.17u.cn/stream/api/file/attachment/download/<attachmentId>?fileId=<targetFileId>&width=400&height=300)
```

Use this path-style URL only for Markdown image insertion after upload; keep `wiki +attachment-download` on its documented download endpoint. Do not generate new `toca-stream.17usoft.com` links. Platform Markdown readback may return a legacy query-style link without width/height even though block XML persists `width` and `ratio`. Verify new-insertion sizing from the image block XML, not from Markdown readback. Later overwrite/sync flows should normalize the attachment URL for safe writeback but must not infer or reapply display dimensions. Reusing the legacy readback URL in an overwrite can return success while deleting the image block. Legacy raw Markdown/XML may replace `&attachmentId=` with `random<uuid>%E4%B8%8EattachmentId=`; this is acceptable only when normalization recovers the same fileId and attachmentId, `blocks-list` reports an image block, and the original attachment downloads successfully.

## 9. Generate standard Markdown with parsed images

Use this workflow when the user asks for complete document content, test cases, implementation guidance, or any downstream output where image-only information matters.

1. Read the source document Markdown:

```bash
tiexin-cli doc +markdown-content --url "<wiki-or-cloud-url>" --format json
```

Save `data.data` to `raw.md` using UTF-8.

Keep `raw.md` or the file created by `wiki_md_sync.py export` as the canonical attachment-preserving writeback source. Generate `standard.md` separately for analysis.

2. Extract image attachment positions:

```bash
python scripts/standardize_markdown_images.py extract --input raw.md --output image-manifest.json
```

The manifest contains `index`, `line`, `alt`, original Markdown, URL, `fileId`, and `attachmentId`.

3. Download each image:

```bash
tiexin-cli wiki +attachment-download --file-id "<fileIdFromManifest>" --attachment-id "<attachmentId>" --out "./images" --format json
```

If all attachment endpoints return `code=116 文件不存在`, report: the attachment in the source document is missing or damaged; ask the business user to inspect and repair the original document. Preserve its original Markdown at the same position, do not generate a placeholder interpretation, and do not claim the document was fully parsed.

4. Inspect each local image with the visual inspection tool when the current model/runtime supports image understanding. Preserve position and meaning:

- For chat screenshots, transcribe the key visible text and summarize the conclusion.
- For sequence diagrams or architecture diagrams, describe nodes, arrows, ordering, and important labels.
- For UI screenshots, record the visible field names, values, warnings, selected states, and the business implication.
- If an image cannot be downloaded or parsed, insert an explicit unresolved note at that exact image position.

If the current model/runtime does not support visual inspection, do not infer or invent image content. Keep the original image Markdown at its original position and state that image parsing was skipped because vision is unavailable.

5. Create `replacements.json`:

```json
{
  "replacements": [
    {
      "attachmentId": "<attachmentId>",
      "replacementMarkdown": "> 图片内容解析：这里写图片中的文字、流程或业务结论。"
    }
  ]
}
```

Use `attachmentId` when possible; use `index` only when the same attachment appears multiple times and position matters.

6. Generate standard Markdown:

```bash
python scripts/standardize_markdown_images.py replace --input raw.md --replacements replacements.json --output standard.md --require-no-images
```

When replacements are applied, the script reports `analysisOnly=true` and `writebackSafe=false`. This means multimodal content was inserted at the image's logical position for local analysis, but the file must not be pushed back directly because its original attachment references were replaced.

No-vision fallback:

```bash
python scripts/standardize_markdown_images.py replace --input raw.md --output standard.md --unresolved keep
```

Use `--unresolved placeholder` only when the user accepts partial output; otherwise keep the default `error` mode so missing image parsing cannot pass silently.

7. Verify the output:

- `standard.md` contains the original text order.
- Each image attachment position has parsed text or an explicit unresolved note.
- `--require-no-images` succeeds when complete standard Markdown is required.
- If visual inspection is unavailable, original image Markdown remains in place and the final answer explicitly says image parsing was skipped.
- No token, cookie, or local credential is written into the Markdown.

8. Writeback protection:

- Never push `standard.md`, because parsed image text has replaced attachment references.
- Apply text edits to the canonical attachment-preserving sync Markdown.
- `wiki_md_sync.py push` blocks missing or reordered attachmentIds and normalizes the platform random marker during readback verification.
- Verify image blocks and attachment download after writeback.

## 10. Insert sequence diagrams at a target block

Use this workflow when the user asks to draw a sequence diagram, flow chart, or other Markdown-native diagram and place it at a specific location in an existing document.

Preferred format: Mermaid Markdown. It is versionable, readable in raw Markdown, and can be inserted with `doc +block-create`.

1. Read the current document and block list:

```bash
tiexin-cli doc +markdown-content --file-id "<fileId>" --format json
tiexin-cli doc +blocks-list --file-id "<fileId>" --format json
```

When the block array is empty, retry every two seconds for up to 30 seconds. If `doc +blocks-list --help` advertises `--wait-timeout`, `--poll-interval`, and `--require-ready`, the equivalent built-in polling form may be used. Newer CLI builds normalize supported platform response shapes into `data.data`, add `blockId` alongside a platform `id`, and return readiness metadata in `data.blockIndex`; older builds may return the platform array directly. When built-in polling is available and the index remains empty, it returns retryable `BLOCK_INDEX_NOT_READY` with attempts, waited milliseconds, and the last requestId.

2. Resolve the requested position:

- If the user provides `targetBlockId`, use it directly.
- If the user says "after heading X" or "before section Y", use the block list and `doc +block-get` to identify the nearest block. Confirm only if the position is ambiguous.
- Record the target block id in the final answer.

If block polling returns `BLOCK_INDEX_NOT_READY`, do not invent `targetBlockId`. Use this fallback:

1. Keep the Markdown returned by `doc +markdown-content` as a local working copy.
2. Find the exact heading or nearby text requested by the user and insert the Mermaid fence at that textual position.
3. Preview and execute `wiki_md_sync.py push`, or `doc +markdown-overwrite` when no sync state exists. Do not use `--force` without confirmed conflict intent.
4. Read the whole Markdown back and verify the Mermaid fence, target anchor, and adjacent content. Report that the whole-document fallback was used because the platform block index was not ready.

3. Create `diagram.md`:

````markdown
```mermaid
sequenceDiagram
    participant User as 用户
    participant Biz as 业务系统
    participant SSO as 统一登录
    User->>Biz: 访问受保护页面
    Biz-->>User: 302 到统一登录授权地址
    User->>SSO: 登录并授权
    SSO-->>Biz: 回调 code + state
    Biz->>SSO: code 换 access_token
    Biz->>SSO: access_token 获取用户信息
    Biz-->>User: 写入业务登录态并返回 return_uri
```
````

4. Dry-run:

```bash
tiexin-cli doc +block-create --file-id "<fileId>" --target-block-id "<targetBlockId>" --content-file ./diagram.md --dry-run --format json
```

5. Execute:

```bash
tiexin-cli doc +block-create --file-id "<fileId>" --target-block-id "<targetBlockId>" --content-file ./diagram.md --yes --format json
```

The normalized successful write response exposes `data.blockId` as the first block produced by the request and ordered `data.blockIds` as every block produced by the request:

- Pair submitted top-level Markdown blocks and `data.blockIds` by array position.
- For one submitted block, use `data.blockId` directly; it must equal `data.blockIds[0]`.
- If the array is absent or its count differs from the submitted block count, fall back to `doc +blocks-list` and `doc +block-get`. Never invent a block ID.
- After a successful policy-compliant `block-update`, discard the old ID. An update rebuilds the affected block sequence, and the response contains its current IDs.
- After a failed `block-update`, also assume the old ID may be invalid. Re-read Markdown and blocks before making any further write.

6. Verify:

```bash
tiexin-cli doc +markdown-content --file-id "<fileId>" --format json
```

For a requested bitmap image, upload it with `wiki +attachment-upload`, insert the canonical attachment Markdown, and verify block type, normalized attachmentId, and attachment download. Prefer Mermaid when the content should remain editable.

## 11. Test and validation commands

Representative production document:

```text
4fda26b5d14b48779bccab35abe4ab79
```

Read via wiki URL:

```bash
tiexin-cli doc +markdown-content --url "https://wiki.17u.cn/wiki?fid=4fda26b5d14b48779bccab35abe4ab79" --format json
```

Read via cloud URL:

```bash
tiexin-cli doc +markdown-content --url "https://toca.17u.cn/cloud?fid=4fda26b5d14b48779bccab35abe4ab79" --format json
```

## 12. Failure handling

- If auth check fails locally, re-run `tiexin-cli config init` or `tiexin-cli auth login --oauth`. If a business command hits an expired or unusable stored token locally, it should start OAuth automatically and retry once. In OpenClaw, provide a fresh injected userToken instead.
- If a business request returns 401 after local token resolution, first run `auth status --check`. Until the platform distinguishes invalid-token 401 from missing-permission 401, do not blindly start OAuth from the HTTP status alone; report the requestId and permission context.
- If append dry-run points to `toca-inner`, upgrade to 0.0.22+.
- If app APIs return 401 while `auth status --check` is 200, treat it as app permission/gateway configuration, not document auth failure.
- If a document write succeeds but readback is stale, wait a few seconds and retry once before declaring failure.

## 13. Tencent collaboration MCP Office workflows

For online Sheet/Excel, Word fine editing, SmartSheet, SmartCanvas, image upload, and Office export, follow `tencent-office-mcp.md`. This is additive: sections 1-12 remain authoritative for existing Wiki Markdown, document block, attachment, sync, and production CLI workflows.
