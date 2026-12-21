# yka_ikiiki_record_pub — 短期計画

<!-- BEGIN: GENERATED -->

長期方針: [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)。基準commit: `58ee646def9ef3d4637b5afa6ab21f127e226150`。

## YKA-CONTENT-QUALITY-01

- **Plan ID**: `YKA-CONTENT-QUALITY-01`
- **計画ノード**: 公開サイトの製品説明をページ間で一貫させ、訪問者が機能・料金・利用方法を正しく理解できるようにする。
- **事業参照**: none（Task Packetに許可済みbusiness/goal/activity参照なし）。`PURPOSE.md` の既存repo目的に接続する。未提供IDを推測・発行しない。
- **直近の成果**: 既存Work `readiness-doc-consistency` で5ページの料金・機能・数値・日付と内部リンクを照合し、不一致があれば範囲内で修正・再確認する。
- **Work**: [readiness-doc-consistency](docs/MILESTONES.md#work-readiness-doc-consistency)。受入条件の正本はMILESTONES。
- **順序・依存**: 先行Workなし。GOALがこのready Workのみを選び、DOTが同じWorkを実行する。
- **対象範囲**: `app/vision/page.tsx`、`app/features/page.tsx`、`app/pricing/page.tsx`、`app/contact/page.tsx`、`app/experience/page.tsx` と、それらから参照する内部リンク先。
- **制約・配達**: 事業ゴールを再選択しない。顧客情報・秘密を記録しない。製品テストは作業内容に必要な場合だけ実施し、通常のrepo/TAS routeで非draft PRをhandoffする。default branchへ直接push/merge、deploy、driverや通知経路の追加はしない。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
