# DOT.md - Worker Instructions - yka_ikiiki_record_pub

## スコープ

このリポジトリは教育サービス「イキイキレコード（学びの天気図）」の公開 Web サイト（Next.js）です。先生と生徒が1日1分の観測で教室の「学びの天気」を記録し、AIが要約する体験を提供します。

## 利用可能なコマンド

- `npm run dev` - 開発サーバー起動
- `npm run build` - 本番ビルド
- `npm run lint` - Lint 実行
- `npm run start` - 本番サーバー起動

## 検証手順

このリポジトリには自動テストがありません。変更箇所の再読とリンク先の存在確認により検証します。

## 安全境界

- push / force-push / 履歴改変 / タグ・リリース操作 / deploy は禁止
- 秘密情報（`.env`・トークン・認証情報）の読み出し・コミット・本番 API の実呼び出しは禁止
- 外部リポジトリのファイル編集は禁止
- 1 run で複数の改善に着手しない

## ハンドオフ

- 現在のゴール: `docs/GOAL.md`
- 現在の作業: `docs/MILESTONES.md`
- 自律ループ: `LOOP.md`
- 発火設定: `AUTOMATION.md`（現在 crontab 0本、GitHub Actions 0本）
