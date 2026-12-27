# sliding-15-puzzle 構築レポート（237）

- 結果: **PASS（build 完了）**。bundle 作成・kit check・submit は範囲外のため未実施
- 提出対象コミット: **`0703a41b80a3173aee66962de859749d8ba8a18e`**（ブランチ `maint/sliding-15-puzzle-build-237`）
- このレポートは提出対象コミットの後の別コミットに置いている。提出対象コミットの tree には含まれない
- 実施日: 2026-12-27（JST）。git push はしていない（watcher の担当）

## 1. 段階記録

| 段階 | 結果 | 記録 |
|---|---|---|
| 資格情報の存在確認 | OK | `~/claude-queue/.makefun/credentials` は存在する（`test -e` のみ。中身は開いていない） |
| gh 認証 | OK | `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898` / Active account: true |
| Python | OK | Mac 側 `python3 --version` = `Python 3.13.2`。kit の実行環境 python3.13 と同じマイナー版 |
| requirements 取得 | OK | `GET https://make.fun/api/competitions/<slug>/requirements` → 200（`https://make.fun/c/<slug>/requirements` は 404 で HTML が返ったため、前例 token-radar の API パスで取得） |
| 受付・締切・参加費 | OK | `competition.status = open`、`GET /api/competitions/<slug>` の `acceptingSubmissions = true`、`deadlines.entries_close = 2026-12-29T02:00:00.000Z`、`entry_fee = null`（`entryFeeUsd = null`）、`rewardAmount = 2.01` |
| kit 再取得・照合 | OK（一致） | 下の §2 |
| 実装・検証 | OK | §3〜§5 |
| README・LICENSE | OK | §6 |
| 提出対象コミット | OK | `0703a41b80a3173aee66962de859749d8ba8a18e` |

## 2. kit の照合（受け入れ基準 1）

`GET https://make.fun/c/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/kit` → 200 `application/gzip`

| 項目 | 値 |
|---|---|
| kit 側 `kit.json` の `bundle_sha256` | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| kit 側 `competition.yaml` 冒頭コメントの bundle_sha256 | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| サイト側 `GET /api/competitions/<slug>` の `bundleSha256` | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| サイト側 `GET /api/competitions/<slug>/kit` の `bundle_sha256` | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| requirements の `escrow.hashes.rules_sha256` | `edbc8d9578255a2b9cf693105106e09e5a1c3d4a511165930d9a3766a2529cd3` |
| 一致可否 | **一致** |
| 参考: tarball の sha256（実測 = `x-kit-tarball-sha256`） | `9909a52124eb58c8d1546157cd6641d19e072b70d19e02c5b546ba7ae2e28f64` |
| 参考: `x-kit-sha256` ヘッダ | `136d0548432074c64f422d6bd061484ea9555eae4264063d87722a222ff20ed4` |

提出チケットでも再照合すること。

## 3. 入出力仕様の確定と根拠（受け入れ基準 3）

kit にスターターの `main.py` は無い（`program/scorer/` と `examples/` のみ）。仕様は kit の `competition.yaml`（rules / The task）とサンプルで確定した。

- エントリポイント: リポジトリ直下の `main.py`。`python3 -P -s main.py` で実行、標準ライブラリのみ、ネットワーク無し。作業ディレクトリはリポジトリでないため、`os.path.dirname(os.path.abspath(__file__))` からテーブルを開く（competition.yaml「The task」）
- 入力: **`/input/<id>.in`**（そのディレクトリ唯一のファイル）。1〜14 盤面、各 4 行 × 4 整数、区切りも件数行も無い。標準入力は空
- 出力: **`/output/<id>.out`** に盤面ごと 1 行の整数。標準出力は読まれない
- サンプル: `examples/input/*.in` と `examples/reference/*.out`（7 ファイル。`ex1-brief` は期待出力 9、`ex2-near` は 0/1/…、`p5-longest` に 60 手の盤面）。`manifest.json` は `time_cap_ms: 1920`、`compare.mode: lines`、`objective: code-fastest`、`runtimes: ["python3.13"]`
- 実装: `/input` があればその `.in` を読み `/output/<id>.out` に書く。無ければ標準入力を読み標準出力へ書く（description の `check_sample.py` をローカルで使うため）

**矛盾の報告**: 指示書と description は「標準入力から読み、整数 1 つを出力」と書いているが、kit の rules は「ファイルを読み書きする」「1 ファイルに複数盤面」が正としている。kit を正として両方に対応した。

## 4. 速度のために選んだ方式（非機能要件: 速度とサイズ）

- 探索: **IDA\***。下界が真の手数を超えないので、最初に見つかる解が最短（rules が求める「自分の探索で証明した最短」）。下界と解の長さはパリティが同じなので bound は 2 ずつ上げる
- 下界: **加法的パターンDB（5-5-5）**。グループは `1 5 6 9 10` / `2 3 4 7 8` / `11 12 13 14 15`。各表は「そのグループのタイルの移動だけを数えた最少手数」を 0-1 BFS で求めたもの
- 追加の下界: 同じ表を **主対角で反転した盤面** にも引き、大きい方を使う（ゴールは反転で不変）
- 表の索引は 1 手ごとに差分更新（16 進 5 桁の密な索引）。手の候補は `(空白, 直前の位置)` ごとに前計算
- 指示書が例に挙げた「マンハッタン距離＋線形衝突」は採らなかった。kit の rules に「Manhattan（線形衝突あり・なし）や walking distance では 1.92 秒に収まらない」と明記されているため
- 試した変更と結果（Mac、p1〜p5 合計の CPU 秒、プロセス内計測）:

| 変更 | 合計 |
|---|---|
| 5-5-5 `{1,2,3,5,6}/{4,7,8,11,12}/{9,10,13,14,15}`、反転なし | p5 単体 2.14 秒（上限超過） |
| 同上＋反転 | 2.40 前後 |
| パーティション比較（＋反転）: P3 0.726 / P4 0.909 / P5 0.911 / P8 0.819 / P11 1.03 / P20 1.285 / P21 0.911 / **P9 0.599** | P9 を採用 |
| 手の前計算 | 0.580 |
| 反復内の訪問表（転置表） | 0.578。効果がほぼ無いので戻した |

## 5. 検証記録（受け入れ基準 3）

提出対象コミットの内容で `python3 -P -s main.py < <file>` を実行し、期待出力と `diff` で比較。`user` は `/usr/bin/time -p` の値（Mac、Python 起動込み）。

| ケース | 内容 | 結果 | user 秒 |
|---|---|---|---|
| ex1-brief | 公開サンプル（期待 9） | OK | 0.01 |
| ex2-near | 解けた状態（0）、1 手、3〜26 手の 12 盤面 | OK | 0.01 |
| p1-practice | 10 盤面 | OK | 0.11 |
| p2-practice | 13 盤面 | OK | 0.08 |
| p3-practice | 12 盤面 | OK | 0.12 |
| p4-practice | 12 盤面 | OK | 0.12 |
| p5-longest | 13 盤面（60 手を含む） | OK | 0.20 |
| x1-custom（自作） | 解けた状態、1 手 ×2、ランダムウォーク 10〜45 手から作った 9 盤面 | OK | 0.02 |

- 自作ケースの期待値は、別に書いた Manhattan 距離だけの素朴な IDA\* で求めた: `0 1 1 10 15 16 23 28 31 36 26 25`。main.py の出力も同じ
- description の `check_sample.py` 手順: `Sample passed.`
- ファイルモード: `/input`・`/output` を一時ディレクトリに置き換えて `p5-longest` を実行し、出力ファイルが参照と一致（末尾 LF あり）
- 決定性: 同じ入力で 2 回実行し、出力の SHA-1 が一致
- 禁止名の確認: `ctypes` / `cffi` / `ExtensionFileLoader` / `create_dynamic` / `.so` 文字列 / `subprocess` / `os.system` は main.py・build_tables.py に無い
- `tables.txt` は UTF-8 として読め、NUL バイトを含まない（rules の「テキストの表は source text」）

## 6. README・LICENSE（受け入れ基準 4）

- 正: requirements の `how_to_submit.readme_template`（null ではない）。live バッジ 3 つ（`https://make.fun/badge/<slug>.svg`、`…/shin9898/sliding-15-puzzle/rank.svg`、`…/reward.svg`）と bounty ページ `https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012` へのリンクをテンプレートどおりに入れた。静的な img.shields.io バッジは使っていない
- size model: competition.yaml「Every entry is in one language with a repo of at most 1 MiB, to bound lookup tables」（`max_entry_bytes: 1048576`）。README はこの上限に影響しない大きさ（2,629 bytes）
- placeholder の処理:

| placeholder | 処理 |
|---|---|
| `{repo}` | `sliding-15-puzzle` |
| `{owner}` | `shin9898` |
| `{description}` | 解法の説明文に置換 |
| `{run}` | `python3 -P -s main.py < board.txt` |
| `{referral_code}` | **埋めていない**。値は署名付き API（資格情報）でしか得られず、本チケットでは資格情報の値を読まないため。前例 exact-set-cover-benchmark（231 rebuild → 233 submit）と同じく `ref={referral_code}&` を URL から外し、残りの utm 付きリンクは残した |

- LICENSE: 1 行目 `SPDX-License-Identifier: MIT`、MIT 本文、`Copyright (c) 2026 shin9898`

## 7. 提出対象コミットの tree とサイズ（受け入れ基準 2）

`git ls-tree -r -l 0703a41b80a3173aee66962de859749d8ba8a18e`:

| ファイル | bytes |
|---|---|
| LICENSE | 1,095 |
| README.md | 2,629 |
| build_tables.py | 3,003 |
| main.py | 5,409 |
| tables.txt | 735,093 |
| **合計** | **747,229**（上限 1,048,576 の 71%） |

- レポートファイルは含まれない。`build_tables.py` と `tables.txt` は提出物の一部（表とその再生成手順）
- 表は 3 グループ × 1,048,576 bytes を zlib（level 9）で圧縮し base64 にしたもの。参照解（209,603 bytes）より大きいが、密な索引にして差分更新を速くするための選択
- 履歴: `ef3e3bf`（Initial commit）→ `a98fa64` → `8bd86ef` → `50763f4`（実装と改善）→ **`0703a41`（提出対象。LICENSE・README を追加）** → このレポートのコミット

## 8. 書き方の手順（非機能要件: 正典 R11）

- main.py は、内容を cat・読み返し・コマンド出力で表示せずに、Write 1 回（読み込み・定数）→ Edit（探索）→ Edit（入出力）の 3 段階で書いた。その後の改善（反転下界、パーティション変更、手の前計算、訪問表の追加と撤回）も Edit で行った
- README.md は Write（見出しとバッジ）→ Edit（説明・Run it・フッター）の 2 段階で書いた
- 検証用スクリプト（独立ソルバー、計測、パーティション比較）は `$TMPDIR` に置き、リポジトリには入れていない

## 9. セキュリティ

- 資格情報（`~/claude-queue/.makefun/credentials`、`keypair.json`）は存在確認のみ。値は読んでいない・出力していない・コピーしていない
- sandbox 設定・settings.json は変更していない

## 10. 後続の提出チケットへの引き継ぎ

- 提出対象は `0703a41b80a3173aee66962de859749d8ba8a18e`。このレポートのコミットは提出対象にしない
- 提出時に kit の bundle_sha256（`edbc8d95…29cd3`）を再照合すること
- README の `{referral_code}` は未記入（§6）
- 計測は Mac での値。rules によると参照解の隠しテスト 10 ファイル合計 0.79 秒（試験機）は採点機で約 1.5〜2.5 秒に相当し、参照解は 1 ファイル 0.07〜0.08 秒（試験機）。本実装は Mac で p1〜p5 が 1 ファイル 0.08〜0.20 秒で、上限 1.92 秒には余裕があるが、参照解より遅い可能性がある
