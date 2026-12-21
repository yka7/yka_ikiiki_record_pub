# yka_ikiiki_record_pub — 長期方針の見直し

<!-- BEGIN: GENERATED -->

計画確認日: 2026-12-21。基準: `58ee646def9ef3d4637b5afa6ab21f127e226150`。
文書の役割: 本ファイルが長期成果と再評価条件、`ORDER.md` が短期計画、`docs/MILESTONES.md` がWorkと受入条件、`docs/GOAL.md` が唯一のready Work、`docs/DOT.md` が実行手順を持つ。

## 目的と変更してはいけない条件

- 目的: 教育サービス「イキイキレコード（学びの天気図）」の公開Webサイトを継続的に改善し、先生と生徒が日々の観測から教室の学びの天気を記録し、AI要約を得る体験を届ける（`PURPOSE.md`）。
- 最終的な成果と判定範囲: 訪問者がサービスの機能・料金・利用方法を複数ページで矛盾なく理解できる。現在の計画範囲は `app/vision/page.tsx`、`app/features/page.tsx`、`app/pricing/page.tsx`、`app/contact/page.tsx`、`app/experience/page.tsx` の利用者向け記述とその内部リンク。
- 保護制約・資源・権限: 目的・実行範囲を広げず、顧客情報や秘密を保存しない。製品変更は対象repoの通常検証と設定済みTAS PR handoffを使う。default branchへの直接push、merge、deploy、driver追加はしない（`AGENTS.md`、`LOOP.md`、`AUTOMATION.md`）。
- 他担当/外部システムとの責務境界: このrepoは公開サイトを所有する。事業ゴールの再選択は上流の事業正本の責務。Task Packetに許可済み事業参照はなく、本計画はrepo目的から導く。TASは登録済みrouteと既存gateを所有し、この計画は発火・状態を変更しない。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|YKA-CONTENT-QUALITY-01|none（Task Packetに許可済み参照なし）|none（未提供）|none（未提供）|none（非公開run参照をtracked文書へ複製しない）|5つの公開ページとその内部リンク|訪問者向け製品説明の事実整合性。受入: [readiness-doc-consistency](MILESTONES.md#work-readiness-doc-consistency)|

事業ゴールや活動は再選択・変更しない。計画キーはrepo目的に結び付く `YKA-CONTENT-QUALITY-01` とする。HEAD、日付、Work状態、文言はIDの変更理由にしない。再評価条件は、所有者による目的・制約変更、上流から許可済みの事業ID/revision/承認状態の提示、Work受入または失敗、対象5ページ内の新証拠、共通契約変更、または参照欠落・重複の検出。

## 全体構造と現在地

|実際の経路/責務|コード・契約|実装/受入/運転の状態|証拠と観測日|残る原因|
|---|---|---|---|---|
|訪問者向け製品説明|`app/vision/page.tsx`、`app/features/page.tsx`、`app/pricing/page.tsx`、`app/contact/page.tsx`、`app/experience/page.tsx`|対象ファイルは存在。ページ間の主張と内部リンクの今回受入は未確認|対象commitの `docs/MILESTONES.md` の既存Work、2026-12-21|5ページを同じ項目で照合した受入証拠がない|
|実行入口と安全境界|`docs/GOAL.md`、`docs/MILESTONES.md`、`docs/DOT.md`、`LOOP.md`、`AUTOMATION.md`|既存のGOAL/Work/DOTとTAS routeがある。計画のID接続を今回整備|対象commitの各文書、2026-12-21|長期計画と短期Plan IDが未整備|

## 以前の計画から変える判断

|以前の前提・順序|最新の事実|維持/変更/後回し/終了|理由・影響先|
|---|---|---|---|
|既存の `readiness-doc-consistency` をGOALから直接参照|目的とWorkは適用可能だが、Plan ID/Plan Refおよび長期・短期計画正本がない|Work IDと対象範囲を維持し、計画接続のみ追加|既存の候補を再命名・再選択せず、`AGENTS.md`、`ORDER.md`、GOAL、MILESTONES、DOTを同じ計画へ接続する|
|LOOP/AUTOMATIONに記録された発火観測|AUTOMATIONには2026-09-15時点のdriver観測がある|現状へ読み替えず履歴として維持|今回の任務はdriverやrepoのenabled/paused状態を変更・再調査しない|

## 到達状態から逆算した段階

|段階|利用者が得る成果|必要な証拠|未達原因・依存|次の実行波に進む条件|
|---|---|---|---|---|
|現在の実行波|5ページの料金・機能・数値・日付・リンクが一貫し、訪問者が判断できる|各ページの照合結果、修正箇所の再確認、内部リンク先の存在確認|実装中の内容とページ横断の現行証拠が未確認|Work `readiness-doc-consistency` の全受入条件を満たし、通常routeで成果を渡す|
|継続改善|新しい利用者向け情報が既存の目的と根拠に沿って保守される|変更されたページに対する根拠付きの受入結果|今回の受入後に具体的な新課題が出るかは未確認|新しい証拠または所有者の目的変更があるときだけ同Planの依存Workまたは適切な新計画を評価する|

現在の実行波は [ORDER.md](../ORDER.md#yka-content-quality-01) に約30分の小作業単位で定義する。長時間調査、事業定義、将来の機能詳細を先取りしない。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
