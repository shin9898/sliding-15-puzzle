# Sliding 15-Puzzle Blitz: Fastest Solver 署名つき提出レポート（240、237 構築の後続）

- slug: `u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012`
- 報酬 $2.01、締切 2026-12-29 11:00 JST（`deadlines.entries_close` = `2026-12-29T02:00:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/240`、ブランチ `maint/sliding-15-puzzle-submit-240`
- 作業ファイル（リポジトリ外・mode 700）: `~/claude-queue/artifacts/sliding-15-puzzle-240/`

## 結論: 署名つき提出を 1 回だけ行い、受理された（stage checked）

- **submission id: `01a2b5b4-65f5-757f-92e2-fb9e7f0aca32`**
- サイト受領時刻: **2026-12-27T04:13:48.384Z**（13:13:48 JST）
- ステータス: **stage `checked`**（round 1 の validity check をすべて通過、dev phase の採点中）
- サイト判定: `repo_owner` pass、`account_wallet` pass（§9）

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: Cursor 同梱 v24.22.1（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（shin9898、credentials あり、§2） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. 提出対象コミット | `0703a41…` が origin に存在、tree は 5 ファイル（§4） |
| 4. requirements / kit 照合 | open・entry_fee null・bundle_sha256 3 者一致（§5） |
| 5. GitHub About | 読み戻し OK（設定変更なし、§6） |
| 6. bundle | R11 レシピで作成（§7） |
| 7. kit check | 17 pass / 0 fail / 5 skip、rc=0（§8） |
| 8. submit | **1 回**、HTTP 202、stage checked（§9） |

## 1. 環境ゲート（受け入れ基準 2）

Node のインストールとバージョン変更はしていない。判定時刻 2026-12-27T04:11:37Z ごろ。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | なし |
| `/opt/homebrew/opt/node*`、`/opt/homebrew/opt/node@24`、`/opt/homebrew/bin/node` | なし |
| `/usr/local/opt/` 配下の node* | なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格・未使用） |

make.fun との CLI 通信は `NODE_USE_ENV_PROXY=1 <Cursor 同梱 node v24.22.1> cli/makefun.mjs …` として sandbox 内で実行した。requirements と kit の取得には `curl` を使った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを見た。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-27T04:11:50Z
- 判定方法: 本バウンティ向けに再取得した kit（§5）の CLI（`cli/makefun.mjs` sha256 `b0e9847d25bc3468688dab722a896b111394a1b41986608e53505efe27d48d01`）で、読み取り専用の `status --competition <slug>` を実行した。`HOME=/Users/apple/claude-queue` を渡し、保存済み credentials は CLI 自身に読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。認証が要る quota 情報が返った
  - `entries made 0 (kept: 0)`、`left today 5 of 5`、`daily limit left 50 of 50`、`left under the hard limit 40 of 40`、`can submit now yes`
  - 「この版への提出はまだない」という前提と一致した

## 4. 提出対象（受け入れ基準 1、非機能要件「サイズ」）

- 提出対象の完全な SHA: **`0703a41b80a3173aee66962de859749d8ba8a18e`**（`build: submission tree (main.py, tables.txt, build_tables.py, LICENSE, README.md)`）
- origin に存在することの確認:
  - `git ls-remote origin` → `refs/heads/maint/sliding-15-puzzle-build-237` の先端は `168271bd6bf48aef4e2612e2e1a2ac45d7edbb31`（237 のレポートコミット。**提出対象にしない**）。その親が `0703a41`
  - `git branch -r --contains 0703a41…` → `origin/maint/sliding-15-puzzle-build-237`
  - GitHub API `repos/shin9898/sliding-15-puzzle/commits/<sha>` が同じ SHA を返した
  - 提出後のサイト判定 `commit_in_repo` も pass（§9）
- 本ブランチの HEAD（本レポートのコミット）やレポートコミット `168271b` は提出に使っていない
- 提出 tree（`git ls-tree -r -l 0703a41`）: **5 files**（docs/audits 配下は含まない）

| path | bytes | blob |
|---|---|---|
| `LICENSE` | 1,095 | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` |
| `README.md` | 2,629 | `91a4deb45a16a611bc63554a27e1b535b7079a54` |
| `build_tables.py` | 3,003 | `edf29fda1a41c4fd4687cda935dc361ee898afcd` |
| `main.py` | 5,409 | `d7ca7ca59de83202a60b6813b40dc57dff115fdc` |
| `tables.txt` | 735,093 | `e350eb44e249d4aab101f07fe92d54a851edea87` |

- サイズ実測: 合計 747,229 B（237 の記録、kit check `snapshot` / `entry_size` と一致。上限 1 MiB の 71%）、`git archive 0703a41 | gzip -9 | wc -c` → 544,628 B

## 5. requirements と kit（受け入れ基準 3）

- 取得時刻: 2026-12-27T04:11:37Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-29T02:00:00.000Z`。確認時点で締切前
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、application/gzip、9,285,701 bytes
  - kit.tgz sha256 `9909a52124eb58c8d1546157cd6641d19e072b70d19e02c5b546ba7ae2e28f64`（ヘッダー `x-kit-tarball-sha256` と一致）

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |

**3 者一致**。237 の記録（`edbc8d95…29cd3`）とも完全な値で一致した。kit check も `kit … dev: verified 25 files` を返した。

## 6. GitHub About（受け入れ基準 3、設定変更なし）

- 読み戻し（2026-12-27T04:12:00Z、`/usr/local/bin/gh repo view shin9898/sliding-15-puzzle --json homepageUrl,repositoryTopics,visibility,description,createdAt`）:
  - `homepageUrl` = `https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012`
  - `repositoryTopics` = `[makefun]`
  - `visibility` = `PUBLIC`
  - `description` = `Sliding 15-puzzle fastest solver (Python 3.13) for make.fun`
  - `createdAt` = `2026-12-27T02:40:22Z`
- 期待どおり。設定は変えていない。サイト判定 `repo_about` も pass（`ai-agents`、`bounties` の topic は推奨のみ）

## 7. bundle（受け入れ基準 4、正典 R11 レシピ）

`--session` には 237 の実装セッション `b37db223-bc89-4567-95a8-660fb8ae4b67.jsonl` を指定した。先頭の指示が「あなたは実装担当の Claude Code です」で、237 のプロジェクトディレクトリにある 2 本のうちの 1 本。もう 1 本の `44b88af9…` はレビュー担当のセッションなので指定していない。`--parent-session` は付けていない。前例（225・233）にならい、bundle にだけは `HOME` の上書きを付けていない。

```
cd <kit>
NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs bundle --repo ~/claude-queue/worktrees/240 \
  --session ~/.claude/projects/-Users-apple-claude-queue-worktrees-237/b37db223-bc89-4567-95a8-660fb8ae4b67.jsonl \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --prompt-via "the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt --no-warp-local \
  --out ~/claude-queue/artifacts/sliding-15-puzzle-240/bundle.tar.gz   # 先に同じ引数＋ --dry-run で確認
```

- dry-run（04:12:09Z）: rc=0、`instruction files: collected (55 files)`、`dry run: nothing written`
- 本番（04:12:25Z）: rc=0、`wrote bundle.tar.gz (15254389 bytes, sha256 c11c428a6938604ccd49651c3fb11b19da799ef54f8ccb1cf6baf00520527f08)`
- sessions 3 本（dry-run と本番で同じ構成）:
  - `--session` の 1 本: `b37db223…`（237 実装、53 turns、whole file）
  - repository に一致した 1 本: 本セッション `adf7635b…`
  - discovery が足した 1 本: 237 レビュー `44b88af9…`（5 turns）。理由は `worked in /Users/apple/claude-queue/worktrees/237 on files this build read from there: README.md, build_tables.py, docs/audits/sliding-15-puzzle-report-237.md, main.py, tables.txt`
  - ほかに context sessions 8 本（`~/tools/workbench` などの開幕前セッション。証拠には数えない。warning 8 件の内容は 233 と同じ「開幕前のため除外」）
- 自動除去: email 9、home path 1907、username 730、credential 36、personal details（--redact）10
- run record: prompt（other, via …）、system prompt in-session、instruction files collected (55)、MCP none

## 8. kit check（受け入れ基準 4）— 全項目 pass

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs check --kit . \
  --repo ~/claude-queue/worktrees/240 --commit 0703a41b80a3173aee66962de859749d8ba8a18e \
  --transcripts ~/claude-queue/artifacts/sliding-15-puzzle-240/bundle.tar.gz
```

実行時刻 2026-12-27T04:12:45Z、**rc=0**。最後の 2 行:

```
17 passed, 0 failed, 5 skipped, 5 checked at submission
ok: every check run here passes; the rest are the site's at submission
```

| 結果 | 項目 | 要旨 |
|---|---|---|
| pass | competition_open | 開幕 2026-12-26T15:45:10Z と締切 2026-12-29T02:00:00Z の間 |
| pass | snapshot | `5 files, 747,229 bytes at 0703a41b…` |
| pass | license_osi | `SPDX-License-Identifier: MIT` |
| pass | entrypoint | main.py at the root → python3.13 |
| skip | strategy_note | 求められていない |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun`（`{referral_code}` を埋めず `ref=` を外した 237 の README で pass。237 の記録を裏付けた） |
| pass | entry_size | 5 files 747229 bytes（上限 1 MiB、最大は tables.txt 735093 bytes） |
| pass | entry_source | 5 files とも source text |
| skip | committed_secret | `--dotenv` なし（サイト側で pass、§9） |
| pass | transcripts_present / transcripts_recorded | 3 sessions |
| pass | thinking_wellformed | 166 messages、tool result 82、結果のない tool call 1 |
| pass | thinking_in_window | 218 timestamps がすべて窓内 |
| skip | thinking_committed | check 時点では未署名（submit 時にサイトで pass、§9） |
| pass | **thinking_reproduces** | **264/268 行（98.5%: 264 authored, 0 pasted）**、30% 以上が必要。main.py は 159 authored lines |
| skip | thinking_on_task | task terms なし |
| pass | thinking_turns | 23 turns（5 以上が必要） |
| pass | thinking_priced | 69 usage records |
| pass | **thinking_revised** | **`the entrypoint main.py takes its final content from 6 messages that write or edit it, at least 2 required`** |
| skip | thinking_fresh | GitHub repo のため beacon なし |
| pass | transcripts_run_record | run record が upload と一致（instruction files collected (55)） |
| pass | thinking_own_work | 264/268 行が agent 自身の記述。他 entry・download 由来は 0 |
| at submission | repo_public / repo_owner / repo_created_after_open / commit_in_repo / duplicate_snapshot | サイト側で submit 時に判定（§9 ですべて pass） |

- note: `gitleaks is not installed`（built-in ルールだけで redact。サイト側でも gitleaks が走る）
- 採点（grade-local）は行っていない。コード変更がなく、check が全項目 pass したため（指示書どおり）

## 9. submit（受け入れ基準 5）— 1 回だけ実行

現行 CLI は、保存済み keypair では自動署名しない。225 の実績どおり keypair.json の**パスだけ**を `--keypair` に渡し、ファイルは CLI 自身に読ませた。

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs submit \
  --competition u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012 \
  --repo-url https://github.com/shin9898/sliding-15-puzzle \
  --commit 0703a41b80a3173aee66962de859749d8ba8a18e \
  --bundle ~/claude-queue/artifacts/sliding-15-puzzle-240/bundle.tar.gz --kit . \
  --keypair ~/claude-queue/.makefun/keypair.json
```

- 実行: 2026-12-27T04:13:00Z 開始 → 04:14:07Z 終了、rc=0
- 結果: `accepted (HTTP 202): submission 01a2b5b4-65f5-757f-92e2-fb9e7f0aca32`
- **submission id: `01a2b5b4-65f5-757f-92e2-fb9e7f0aca32`**
- サイト受領時刻（receipt `server_time`）: **2026-12-27T04:13:48.384Z**（13:13:48 JST）
- receipt の `repo` = `https://github.com/shin9898/sliding-15-puzzle`、`commit` = `0703a41b80a3173aee66962de859749d8ba8a18e`
- サイトが付けた表示名: `Civil Kernel GM69T`
- 署名: 支払い先 wallet（`BKDW…5nz8`）で署名、`entry_signature` pass（issued 2026-12-27T04:13:08.517Z）
- CLI の 30 秒待機内の判定: `passed its checks (stage checked)`
- claim code が出力された場合も本人以外に見せないものなので、レポートには書いていない（`status --submission` で再表示できる）

### サイト判定（`status --submission 01a2b5b4-… --json`、2026-12-27T04:14:12Z、読み取り専用）

- **stage = `checked`**、outcome = null、round 1、problem = null
- next_steps: `Round 1 passed every validity check, and its grading on the dev phase is under way. Poll this status.`

| 結果 | 項目 | 要旨（原文） |
|---|---|---|
| pass | **account_wallet** | `wallet BKDW…5nz8, which signed the entry, is one of the account's entry wallets (2 in all)` |
| pass | **repo_owner** | `shin9898/sliding-15-puzzle is owned by your GitHub login shin9898` |
| pass | competition_open / quota / form | 締切内・quota 内・form 正常 |
| pass | entry_signature | 支払い先 wallet で署名 |
| pass | repo_public / license_osi | public・MIT |
| pass | repo_created_after_open | 作成 2026-12-27T02:40:22Z（開幕後） |
| pass | commit_in_repo | `0703a41b… is on a branch of shin9898/sliding-15-puzzle` |
| pass | duplicate_snapshot | `no other account's earlier entry holds these files` |
| pass | sponsor_self_entry / entry_size / entry_source / committed_secret / security_audit | 問題なし |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun` |
| pass | repo_about | website が make.fun、topic makefun（`ai-agents`、`bounties` は推奨のみ） |
| pass | transcripts_present / transcripts_recorded / thinking_wellformed / thinking_in_window | 3 sessions・218 timestamps 窓内 |
| pass | **thinking_committed** | 署名済み entry message が upload の Transcripts sha256 `c11c428a…7f08` を名指し |
| pass | **thinking_reproduces** | 264/268（98.5%） |
| pass | thinking_turns / thinking_priced | 23 turns・69 usage records |
| pass | **thinking_revised** | main.py の最終内容は 6 messages から |
| pass | transcripts_run_record / thinking_own_work | 一致・264/268 自作 |
| skip | thinking_on_task / thinking_fresh | 対象外 |

この版への提出は本チケットの 1 回のみ。2 回目は行わない。

## 10. 237 からの引き継ぎ（記録のみ、本チケットでは手を付けていない）

- 速度: Mac での自己計測（1 ファイル 0.08〜0.20 秒）だけで、採点機での順位は不明（最適化は範囲外）。採点結果は stage checked の後、dev phase で出る
- README の `{referral_code}` は埋めず `ref=` を外したまま。`repo_readme` は kit check・サイト判定とも pass した
- 入出力形式（`/input` のファイル＋標準入力の両対応）はコード変更なしのため確認していない。check 全項目 pass のため grade-local も行っていない

## 11. 指示書との食い違い・気づき

1. kit の CLI sha256 は `b0e9847d…8d01` で、233（別バウンティ）の `76191066…6a8c` とは異なる。判定には本バウンティ向けに再取得した kit の CLI を使った（指示書どおり）
2. quota が 233 時点（8 of 8）から本バウンティでは `left today 5 of 5` になっている。バウンティごとの設定とみられ、提出には影響なし
3. 環境ゲートの探索では ChatGPT 同梱の Node v24.22.1 も見つかった。前例どおり Cursor 同梱を使った
4. discovery は 237 のレビューセッションも自動で加えた。証拠として読まれ、check はすべて pass した

## 12. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。CLI には `HOME` と keypair のパスを渡し、値は CLI 自身が読んだ。submit と status の出力ファイルは mode 600 で作業ディレクトリに置き、claim を含む行は表示から除いた。本レポートには API キー、鍵の値、claim code、redact.txt の中身を含めていない。wallet アドレスは先頭と末尾の 4 文字だけを書いた。64 桁の hex は sha256、40 桁の hex はコミット SHA と blob である。
