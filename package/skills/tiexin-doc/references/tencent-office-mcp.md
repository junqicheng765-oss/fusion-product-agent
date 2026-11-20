# Tencent Collaboration MCP Office Workflows

## Scope

Use this reference only for the additive Tencent collaboration MCP path:

- Sheet: online Excel cells, formulas, styles, dimensions, filters, freeze panes, links, images, and worksheets.
- Doc: fine-grained Word structure and rich-content edits.
- SmartSheet: tables, views, fields, and records.
- SmartCanvas: intelligent-document pages and blocks.
- Manage: image upload and asynchronous Office export.

Keep existing Wiki Markdown, XML, block, attachment, and sync operations on the original `tiexin-cli` path in `../SKILL.md` and `workflows.md`.

## Registration Setup

First verify that the selected CLI actually contains the MCP commands:

```bash
tiexin-cli mcp --help
```

An installed version that lacks this command is too old for MCP integration. Build or install the current CLI before proceeding; do not overwrite a working older binary during source validation.

Register the production profile without an environment override:

```bash
tiexin-cli mcp install tencent-collaboffice-docs \
  --client openclaw \
  --json
```

The CLI selects the built-in production Office endpoint, built-in Office App ID, and built-in token exchange endpoint when no environment override is supplied. It then resolves the current userToken at runtime and performs the exchange. The Office endpoint is `https://office.17u.cn/api/v6/open/agent/mcp`, and the token endpoint is `https://toca.17u.cn/open-api/file/api/office/token?platformVersion`. Never ask the user for `--url`, `--app-id`, or `--token-url`, and never add `--env`, `Authorization`, a userToken, a file token, an app secret, or a tokenized URL to the command, profile, OpenClaw JSON, skill, test, or log.

Check configuration without resolving credentials:

```bash
tiexin-cli mcp status tencent-collaboffice-docs --json
```

Check the complete userToken-to-Office-authorization path:

```bash
tiexin-cli mcp status tencent-collaboffice-docs --check --json
```

Require `registered=true`, `tokenReady=true`, and `check=valid` in the JSON result. The current CLI does not expose a `tokenChecked` field. Fingerprints and expiry are diagnostic metadata, not credentials. If local OAuth is required, keep the one foreground process alive and give the user the exact authorization URL printed by the CLI. Do not start a second login process.

Restart OpenClaw after a new registration so it loads the stdio MCP entry. Discover tools from the live MCP schema. Tool names are grouped by `sheet`, `doc`, `smartsheet`, `smartcanvas`, and `manage`; the live schema wins over examples in this file.

Create isolated Office files with the current CLI before testing MCP edits:

```bash
tiexin-cli doc +create --file-type EXCEL --title "MCP Validation Excel <timestamp>" --yes --format json
tiexin-cli doc +create --file-type WORD --title "MCP Validation Word <timestamp>" --yes --format json
tiexin-cli doc +create --file-type SMART_SHEET --title "MCP Validation SmartSheet <timestamp>" --yes --format json
```

Use the returned `fileId` and `fileUrl`; do not synthesize either value. `--content` and `--content-file` are supported only for `DOCUMENT`, so populate these Office files through MCP after creation. If the current CLI does not expose `--file-type`, it is too old for this path.

## Common Safety Workflow

1. Determine the file subtype and exact `file_id`. Do not infer a type solely from the user's word "table".
2. Discover the target child ID or structure with a read tool.
3. Read the current target range, text, block, fields, or records and retain the identifiers needed for verification.
4. For a destructive clear/delete, show the exact range or IDs and wait for confirmation.
5. Call the narrowest write tool once. Do not automatically repeat a write after an ambiguous timeout or transport failure.
6. Read the same target again and compare the intended value and surrounding structure.
7. Report the file URL or `file_id`, affected sheet/table/record/range, and verification result. Include `trace_id` only for troubleshooting.

Treat MCP responses with a nonzero `error_code` as failures even when the transport call itself succeeded. In particular:

- `400006 Authorization Invalid`: the MCP token is invalid or expired. Refresh the MCP token through the configured token provider; do not start userToken OAuth or change the tool arguments. For the CLI/OpenClaw profile, run `tiexin-cli mcp status <profile> --check --json` to verify that a fresh userToken-to-MCP-token exchange succeeds, then restart or reconnect the MCP client/proxy so it discards the cached token and exchanges a new one. Retry the rejected MCP call at most once after reconnection. If the refresh check fails, report that failure separately and do not loop.
- `-32601`: the requested tool is absent; rediscover the live tool list.
- `400001`, `-32603`, or `11607`: validate parameters against the live schema.
- `402705 file not exist`: stop the MCP write and tell the user exactly: `当前文档不支持 Skill 写入，请将该文档在浏览器打开预览后再重试。` Do not write to another document or another environment. Wait for the user to confirm that the same document was opened and previewed in the browser, then resolve its subtype and structure again before retrying the write once.

## Sheet (Online Excel)

Start every task with `sheet.get_sheet_info`. It returns worksheet IDs, names, types, and dimensions. Cell and range indexes are zero-based.

Read with `sheet.get_cell_data`. One call may cover at most 20,000 cells; split larger reads into deterministic non-overlapping ranges. Prefer structured cells when type/formula fidelity matters and CSV for compact inspection.

Use:

- `set_cell_value` or `set_range_value` for values and formulas.
- `set_cell_style` for font, color, alignment, wrapping, and number formats.
- `insert_dimension`, `delete_dimension`, and `set_dimension_size` for rows/columns.
- `set_freeze`/`unset_freeze`, `set_filter`/`remove_filter`, and `set_link`/`clear_link` for worksheet behavior.
- `merge_cell`, `unmerge_cell`, and `get_merged_cells` for merges.
- `add_sheet`, `rename_sheet`, and `delete_sheet` for worksheets.
- `manage.upload_image` followed by `sheet.insert_image` for large images.

For value/formula writes, read back the exact affected range. For worksheet/merge structural writes, call `get_sheet_info` or `get_merged_cells` again. Never clear a larger rectangle just because it is easier to express.

The current live read schema does not expose cell style or freeze state: `get_cell_data` returns values/formulas and `get_sheet_info` returns worksheet identity and dimensions. For `set_cell_style` and `set_freeze`, require a successful MCP response, but report the state as `accepted_unverified` unless a newer live read tool exposes the relevant metadata or a user-visible inspection confirms it. Never claim readback verification from the write response alone.

## Doc (Word)

Before editing, call `doc.get_outline` or `doc.resolve_document_structure`; use `doc.find` for text replacement targets. Use the returned current version and positions rather than guessed offsets.

Use:

- `insert_text`, `insert_paragraph`, and `insert_markdown` for content.
- `replace_text` for a known range and `find_and_replace` only when replacing every match is intended.
- `update_text_property` for styling.
- `insert_comment`, `insert_task`, `insert_table`, `insert_page_break`, and `insert_image` for rich content.
- `get_images` before `replace_image`.
- `get_last_operable_pos` before appending at the end.

After a write, resolve the structure or find the inserted/replaced text again and verify the returned version advanced. Do not apply these rules to self-developed Wiki `DOCUMENT` Markdown unless the user explicitly requests the MCP Word engine and the file subtype is Word.

## SmartSheet

Start with `smartsheet.list_tables`, then call `list_views` and `list_fields` for the selected `sheet_id`. Use field titles and IDs returned by the server; do not invent them.

Paginate `list_records` with `limit <= 100`, `offset`, `has_more`, and `next` until the requested scope is complete. Translate typed values correctly: text, number, boolean, string/date, option, URL, image, reference, and auto-number are different payload shapes.

Use `add_records`/`update_records` for row data and immediately read the affected `record_id` values back. Use add/update/delete field, view, and table tools only after reading the current schema. Deletes require explicit confirmation and a retained snapshot of the affected IDs.

## SmartCanvas

Call `smartcanvas.get_top_level_pages` to discover pages, then `smartcanvas.read` or `smartcanvas.find` before editing. Use `smartcanvas.edit` with the smallest page/block scope supported by the live schema. Read the target again after the edit.

Do not substitute SmartCanvas for the existing Wiki Markdown path just because both accept Markdown-like content; their storage and write contracts differ.

The current CLI creation whitelist does not include `SMARTCANVAS`. `BOARD` is a separate file subtype and must not be used as a SmartCanvas test target; the live service rejects it with a subtype error. If no isolated SmartCanvas creation path or user-provided SmartCanvas file is available, report the SmartCanvas scenario as unverified instead of editing an unrelated existing file.

## Manage

Use `manage.upload_image` when a Sheet, Doc, SmartSheet, or SmartCanvas tool needs an MCP image ID. Do not substitute the Wiki attachment upload flow; those identifiers are not interchangeable.

For Office export, call `manage.apply_download`, retain the returned task identifier, then poll `manage.query_task` with bounded retries until success or terminal failure. Do not report a download until the returned artifact has been fetched and has nonzero size.

## Verification Matrix

Validate additive capability on isolated files created for testing, never on a business document:

| Area | Minimum verification |
| --- | --- |
| Registration | `mcp status --check` succeeds without exposing a token. |
| Tool discovery | Live tools include Sheet, Doc, SmartSheet, SmartCanvas, and Manage groups. |
| Sheet | Create an isolated Excel file; read back values/formulas. Style/freeze are `accepted_unverified` unless the live schema or visible inspection exposes those states. |
| Doc | Create an isolated Word file; insert/find/replace content; verify version and text. |
| SmartSheet | Create an isolated SmartSheet file; list schema; add/update/read a record. |
| SmartCanvas | Read page structure and perform one isolated edit when creation is available. |
| Manage | Apply an export and verify task completion and a nonzero artifact. |
| Original skill | Run all bundled Python tests and retain the production-default assertions. |

If the current account cannot create a subtype or lacks permission, report that scenario as unverified rather than testing against an unrelated existing file.
