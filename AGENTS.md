# AGENTS.md - yka_ikiiki_record_pub

このファイルは AI ワーカーのエントリーポイントです。

## 標準

このリポジトリは TAS 共通リポジトリ運用標準（tas-repository-standard `registry/standards.yaml`）および `repository-standard-maintenance` スキルに従います。

##開始時に読むファイル

1. `PURPOSE.md` - プロジェクトの大目標・非目標
2. `docs/GOAL_LONG_TERM.md` - 長期計画と到達条件
3. `ORDER.md` - 短期計画と Plan ID
4. `docs/GOAL.md` - 現在のゴールと Next Action
5. `docs/MILESTONES.md` - Work ID、Plan Ref、受入条件
6. `docs/DOT.md` - ワーカー手順・安全境界
7. `LOOP.md` - 自律改善ループ
8. `AUTOMATION.md` - 発火設定・Kill Switch

## 作業の進め方

1. `ORDER.md` の Plan ID から `docs/MILESTONES.md` の Work ID を照合し、`docs/GOAL.md` の `## Next Action` が指す `Status: ready` Work を実行する
2. `LOOP.md` と `docs/DOT.md` に従い、目的・安全境界・既存の発火設定を維持する
3. 変更を検証してコミットし、登録済みTASの公開先へ非draft PRを作成して着地担当へ渡す。default branchへ直接push・mergeしない
