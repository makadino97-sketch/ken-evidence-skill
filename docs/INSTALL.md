# Cài đặt & sử dụng / Installation & usage

**1. Tải / Download**
On GitHub choose Code → Download ZIP, extract, or run `git clone https://github.com/makadino97-sketch/ken-evidence-skill.git` after publication. Verify the URL, contents and permissions. Do not copy the entire repository into a rules directory; copy the skill folder only.

**2. Chọn nơi cài / Choose a target**
| AI / environment | Project path or method | Status |
|---|---|---|
| Codex | .agents/skills/ken-evidence-engineering/SKILL.md | Documented; this packaged skill not runtime-tested |
| Claude Code | .claude/skills/ken-evidence-engineering/SKILL.md | Documented; not runtime-tested as package |
| Claude.ai or Cowork | If available, import a ZIP containing the skill; consult official docs | Feature/plan dependent |
| Cursor | use documented skills folder for installed version, commonly .cursor/skills | Verify discovery |
| Gemini CLI and other compatible agents | copy skill into the directory specified by their current Agent Skills docs | Verify discovery |
| ChatGPT, Gemini Web, Claude Web, Muse, other chat-only AI | paste the compact prompt VI/EN in your own conversation/project instructions | Manual prompt fallback; no claimed native installation |

Windows PowerShell, from the downloaded repo, with an existing target project:
```powershell
$target = "D:\your-project\.agents\skills\ken-evidence-engineering"
if (Test-Path $target) { throw "Already exists; back up and review before replacement" }
New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath ".\skills\ken-evidence-engineering" -Destination $target -Recurse
```
macOS/Linux:
```sh
target="/path/to/project/.agents/skills/ken-evidence-engineering"
test ! -e "$target" && mkdir -p "$(dirname "$target")" && cp -R skills/ken-evidence-engineering "$target"
```
Adjust the parent folder for your platform. Never paste shell commands blindly or overwrite existing skills. Keep standard permissions; no admin required.

**3. Kích hoạt / Activate**
Start a new task/session if your runner needs it; verify the AI lists or can locate the skill. Ask explicitly: “Use ken-evidence-engineering for this task.” If it cannot find it, paste the compact prompt instead. Load only relevant references for the current task.

**4. Thực hành / Practice**
Example: “Sửa lỗi giao dịch trùng khi retry. Chỉ sửa file liên quan. Viết test cho replay, conflict và stale version; không sửa bộ chấm. Báo PASS/FAIL và giới hạn.” / “Fix duplicate retry effects; write replay, conflict and stale-version tests; do not change the evaluator.” No real transaction or permission change is part of this example.

**5. Sử dụng lâu dài / Sustained usage**
Keep the user's safety, scope, privacy and approval rules. Use the skill for reasoning, not as a replacement for them. Read the compact rules once per work session; consult only the relevant reference. Save an approved local lesson containing task, evidence, scope and expiry/recheck trigger; never save credentials or raw sensitive logs. Remove the skill directory or stop pasting its prompt to uninstall; do not change other files.

Requirements: AI supports either contextual skills or text prompts. Python 3.10+ only for optional package validation. No dependency, fee, API key or subscription is required by the skill itself. AI provider usage limits may still apply.

## Cài làm quy tắc Markdown thường trực / Standing Markdown rules

Run from this repository; use a real existing project path on your own machine. The installer is dry-run unless --apply. It adds or updates only the clearly marked KEE block, creating a uniquely named backup if the target exists. Restore that backup manually if you want to roll back. Do not erase the project's existing security instructions. Never run an installer on a system folder or another person's project.

| Runner | kind | File |
|---|---|---|
| Codex | codex | AGENTS.md |
| Claude Code | claude | CLAUDE.md |
| Gemini CLI | gemini | GEMINI.md |
| Cursor | cursor | AGENTS.md (verify the version recognizes it; alternatively use the supported rules directory) |
| Other AI | generic | KEE-RULES.md (attach or explicitly instruct it to read) |

Example Windows: `py -3.12 scripts/install_rules.py --project "E:\MyProject" --kind codex --lang vi --apply`.

Example macOS/Linux: `python3 scripts/install_rules.py --project "/home/me/project" --kind claude --lang en --apply`.

Manual alternative: open the appropriate template in templates/ and copy the marked block to your existing rules file. For a clean project you can copy the file as the named target. For an AI web chat, paste the appropriate prompt into Custom Instructions/Project instructions if supported, or into the chat itself. These paths serve only as guidance; different products and versions load instructions differently.

**Verify activation:** Start a fresh task (or reopen the project) and ask: “Which KEE principles are relevant? State the goal, evidence level, STOP scope, and retry limit and show where you obtained the rules.” If it cannot explain, attach the file or paste the compact prompt. This is a check of receipt, not proof the AI will obey every instruction. Use independent acceptance tests to check behavior.

To uninstall, restore the backup or remove only the marked block after review. Do not automatically change system-wide instructions or copy the old private rules. Always preserve security, permissions and owner approval.
