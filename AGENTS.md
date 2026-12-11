# AGENTS.md - yka_ikiiki_record_pub

このファイルは AI ワーカーのエントリーポイントです。

## 標準

このリポジトリは TAS 共通リポジトリ運用標準（tas-repository-standard `registry/standards.yaml`）および `repository-standard-maintenance` スキルに従います。

##開始時に読むファイル

1. `PURPOSE.md` - プロジェクトの大目標・非目標
2. `docs/GOAL.md` - 現在のゴールと Next Action
3. `docs/MILESTONES.md` - 作業マイルストーン（ready Work の確認）
4. `docs/DOT.md` - ワーカー手順・安全境界
5. `LOOP.md` - 自律改善ループ
6. `AUTOMATION.md` - 発火設定・Kill Switch

## 作業の進め方

1. `docs/GOAL.md` の `## Next Action` を確認し、リンク先の ready Work を実行する
2. 変更は最小限に留め、`LOOP.md` の禁止事項を守る
3. 検証後にコミット（push は harness が行う）
