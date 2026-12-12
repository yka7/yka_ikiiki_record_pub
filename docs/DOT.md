# DOT.md - Worker Instructions - yka_ikiiki_record_pub

## スコープ

このリポジトリは教育サービス「イキイキレコード（学びの天気図）」の公開 Web サイト（Next.js）です。先生と生徒が1日1分の観測で教室の「学びの天気」を記録し、AIが要約する体験を提供します。

## 作業の進め方

- `docs/GOAL.md` の `## Next Action` から `docs/MILESTONES.md` の ready Work を一つ選び、その Task と Acceptance に沿って作業する。
- 作業範囲と禁止事項は `LOOP.md`、発火・停止状態は `AUTOMATION.md` を参照する。新しいdriverや発火設定を追加しない。
- 共通運用は AGENTS.md から `tas-repository-standard` の `registry/standards.yaml` と `repository-standard-maintenance` へたどる。

## 利用可能なコマンド

- `npm run dev` - 開発サーバー起動
- `npm run build` - 本番ビルド
- `npm run lint` - Lint 実行
- `npm run start` - 本番サーバー起動

## 検証手順

- 文書変更は変更箇所を再読し、Markdown 内リンクの参照先が存在することを確認する。
- アプリ変更では変更に関係するlint/buildを実行する。利用可能なnpm scriptは `package.json` を参照する。
- commit時は `tools/commit_guard.py` がGit indexを検査する。ルールは `COMMIT_GUARD.json` が所有する。

## 安全境界

- default branchへの直接push、force-push、履歴改変、タグ・リリース操作、deployは禁止
- 秘密情報（`.env`・トークン・認証情報）の読み出し・コミット・本番 API の実呼び出しは禁止
- 外部リポジトリのファイル編集は禁止
- 1 run で複数の改善に着手しない

## ハンドオフ

- 現在のゴール: `docs/GOAL.md`
- 現在の作業: `docs/MILESTONES.md`
- 自律ループ: `LOOP.md`
- 発火設定・停止状態: `AUTOMATION.md`
- コードまたは文書を変更した場合は登録済みTASの公開先に非draft PRを作成し、既存の着地担当へ渡す。default branchへ直接着地せず、PRをmergeしない。
