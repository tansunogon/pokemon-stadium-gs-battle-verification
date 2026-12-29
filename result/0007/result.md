# 検証の結果

- 日時: 2026-12-30 01:21 +0900
- 実行ファイル: `pokemon-stadium-gs-battle-sim/build/battle_sim`
- 実行ファイルのあるリポジトリのコミット: 805dab3
- 一致率: **99.64%**（21616 / 21693）

| ディレクトリ | 一致 | ケース | 一致率 |
|---|--:|--:|--:|
| `real_battle/arranged/` | 83 | 83 | 100.00% |
| `real_battle/natural/` | 5 | 5 | 100.00% |
| `simulator/combinations/` | 1080 | 1080 | 100.00% |
| `simulator/corners/baton_pass/` | 400 | 400 | 100.00% |
| `simulator/corners/berries/` | 350 | 350 | 100.00% |
| `simulator/corners/confusion_infatuation/` | 350 | 350 | 100.00% |
| `simulator/corners/counter_bide/` | 350 | 350 | 100.00% |
| `simulator/corners/destiny_bond/` | 300 | 300 | 100.00% |
| `simulator/corners/encore_disable/` | 350 | 350 | 100.00% |
| `simulator/corners/end_of_turn_draw/` | 300 | 300 | 100.00% |
| `simulator/corners/extreme_stats/` | 400 | 400 | 100.00% |
| `simulator/corners/future_sight/` | 500 | 500 | 100.00% |
| `simulator/corners/last_pokemon/` | 450 | 450 | 100.00% |
| `simulator/corners/little_cup/` | 300 | 300 | 100.00% |
| `simulator/corners/locked_moves/` | 400 | 400 | 100.00% |
| `simulator/corners/low_max_hp/` | 700 | 700 | 100.00% |
| `simulator/corners/low_max_hp_leftovers/` | 250 | 250 | 100.00% |
| `simulator/corners/one_asleep_one_frozen/` | 400 | 400 | 100.00% |
| `simulator/corners/pursuit/` | 400 | 400 | 100.00% |
| `simulator/corners/side_effects/` | 300 | 300 | 100.00% |
| `simulator/corners/speed_ties/` | 350 | 350 | 100.00% |
| `simulator/corners/spikes_after_action/` | 400 | 400 | 100.00% |
| `simulator/corners/spikes_after_future_sight/` | 700 | 700 | 100.00% |
| `simulator/corners/spikes_after_sandstorm/` | 700 | 700 | 100.00% |
| `simulator/corners/spikes_after_song/` | 1699 | 1700 | 99.94% |
| `simulator/corners/spikes_after_song_both/` | 1300 | 1300 | 100.00% |
| `simulator/corners/spikes_after_trap/` | 600 | 600 | 100.00% |
| `simulator/corners/spikes_and_protect/` | 300 | 300 | 100.00% |
| `simulator/corners/spikes_both_switch/` | 400 | 400 | 100.00% |
| `simulator/corners/spikes_low_baton_pass/` | 400 | 400 | 100.00% |
| `simulator/corners/spikes_low_perish_song/` | 300 | 300 | 100.00% |
| `simulator/corners/spikes_low_pursuit/` | 400 | 400 | 100.00% |
| `simulator/corners/spikes_on_switch/` | 500 | 500 | 100.00% |
| `simulator/corners/spikes_pursuit_future_sight/` | 500 | 500 | 100.00% |
| `simulator/corners/spikes_two_after_action/` | 400 | 400 | 100.00% |
| `simulator/corners/spikes_two_after_sandstorm/` | 300 | 300 | 100.00% |
| `simulator/corners/spikes_two_after_song/` | 400 | 400 | 100.00% |
| `simulator/corners/spikes_two_and_future_sight/` | 424 | 500 | 84.80% |
| `simulator/corners/stage_limits/` | 450 | 450 | 100.00% |
| `simulator/corners/struggle/` | 400 | 400 | 100.00% |
| `simulator/corners/substitute/` | 400 | 400 | 100.00% |
| `simulator/corners/transform_mimic/` | 350 | 350 | 100.00% |
| `simulator/corners/weather/` | 300 | 300 | 100.00% |
| `simulator/items/` | 225 | 225 | 100.00% |
| `simulator/moves/` | 1250 | 1250 | 100.00% |
| `simulator/random/` | 500 | 500 | 100.00% |

## 一致しなかったケース

- `cases/simulator/corners/spikes_after_song/0968.case` — 出力の違い。93 行目: 正解 `  1p ディグダ hp=26/26 item=たべのこし pp=39,10,19,35` / 出力 `  1p ディグダ hp=27/26 item=たべのこし pp=39,10,19,35`
- `cases/simulator/corners/spikes_two_and_future_sight/0004.case` — 出力の違い。175 行目: 正解 `  1p ヘラクロス hp=153/174 pp=15,10,20,20` / 出力 `  1p ヘラクロス hp=1/174 pp=15,10,20,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0012.case` — 出力の違い。197 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0016.case` — 出力の違い。186 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0020.case` — 出力の違い。186 行目: 正解 `  1p カイロス hp=166/189 pp=14,5,10,40` / 出力 `  1p カイロス hp=155/189 pp=14,5,10,40`
- `cases/simulator/corners/spikes_two_and_future_sight/0026.case` — 出力の違い。186 行目: 正解 `  1p マグマラシ hp=170/194 status=どく pp=14,10,10,20` / 出力 `  1p マグマラシ hp=147/194 status=どく pp=14,10,10,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0027.case` — 出力の違い。190 行目: 正解 `  2p シードラ hp=73/190 item=たべのこし pp=20,10,10,30` / 出力 `  2p シードラ hp=178/190 item=たべのこし pp=20,10,10,30`
- `cases/simulator/corners/spikes_two_and_future_sight/0039.case` — エラー。終了コード 1: 51: 必要な乱数がありません: 2p focus_band: n/256
- `cases/simulator/corners/spikes_two_and_future_sight/0045.case` — 出力の違い。174 行目: 正解 `  1p ミュウツー hp=135/154 status=どく pp=19,40,30,20` / 出力 `  1p ミュウツー hp=97/154 status=どく pp=19,40,30,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0054.case` — 出力の違い。177 行目: 正解 `  1p シェルダー hp=133/152 pp=19,5,20,15` / 出力 `  1p シェルダー hp=113/152 pp=19,5,20,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0059.case` — 出力の違い。177 行目: 正解 `  1p ピカチュウ hp=154/175 pp=14,5,30,15` / 出力 `  1p ピカチュウ hp=141/175 pp=14,5,30,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0071.case` — 出力の違い。174 行目: 正解 `  1p ドーブル hp=166/189 status=どく pp=19,15,20,10` / 出力 `  1p ドーブル hp=151/189 status=どく pp=19,15,20,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0076.case` — 出力の違い。199 行目: 正解 `  2p ジュゴン hp=141/188 item=おうごんのみ pp=20,35,10,10` / 出力 `  2p ジュゴン hp=165/188 item=おうごんのみ pp=20,35,10,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0089.case` — 出力の違い。178 行目: 正解 `  1p ネイティ hp=174/174 item=きのみジュース pp=10,10,15,20` / 出力 `  1p ネイティ hp=136/174 item=きのみジュース pp=10,10,15,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0102.case` — 出力の違い。174 行目: 正解 `  1p グライガー hp=153/163 status=どく pp=14,5,10,5` / 出力 `  1p グライガー hp=136/163 status=どく pp=14,5,10,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0106.case` — 出力の違い。190 行目: 正解 `  2p コクーン hp=16/177 item=たべのこし pp=5,10,20,25` / 出力 `  2p コクーン hp=166/177 item=たべのこし pp=5,10,20,25`
- `cases/simulator/corners/spikes_two_and_future_sight/0109.case` — 出力の違い。174 行目: 正解 `  1p ラプラス hp=133/152 status=どく pp=19,10,20,10` / 出力 `  1p ラプラス hp=114/152 status=どく pp=19,10,20,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0113.case` — 出力の違い。178 行目: 正解 `  1p ニドリーナ hp=151/172 item=せんせいのツメ pp=10,15,5,20` / 出力 `  1p ニドリーナ hp=132/172 item=せんせいのツメ pp=10,15,5,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0137.case` — 出力の違い。197 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0139.case` — 出力の違い。194 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0143.case` — 出力の違い。186 行目: 正解 `  1p グランブル hp=112/127 status=どく pp=19,15,10,15` / 出力 `  1p グランブル hp=95/127 status=どく pp=19,15,10,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0145.case` — エラー。終了コード 1: 48: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0159.case` — エラー。終了コード 1: 49: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0160.case` — 出力の違い。190 行目: 正解 `  2p ハネッコ hp=110/128 item=せんせいのツメ pp=10,10,10,10` / 出力 `  2p ハネッコ hp=128/128 item=せんせいのツメ pp=10,10,10,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0168.case` — エラー。終了コード 1: 46: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0169.case` — エラー。終了コード 1: 47: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0176.case` — エラー。終了コード 1: 48: 警告: 使われなかった乱数です: 1p future_accuracy / 50: 必要な乱数がありません: 1p crit: n/256
- `cases/simulator/corners/spikes_two_and_future_sight/0178.case` — 出力の違い。186 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0191.case` — 出力の違い。177 行目: 正解 `  1p サンダース hp=92/105 pp=19,20,35,5` / 出力 `  1p サンダース hp=29/105 pp=19,20,35,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0196.case` — 出力の違い。188 行目: 正解 `  2p レアコイル hp=1/20 item=きせきのみ pp=5,10,20,10` / 出力 `  2p レアコイル hp=18/20 item=きせきのみ pp=5,10,20,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0197.case` — 出力の違い。186 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0206.case` — 出力の違い。183 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0216.case` — 出力の違い。188 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0220.case` — 出力の違い。185 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0224.case` — 出力の違い。177 行目: 正解 `  1p ディグダ hp=146/166 pp=19,35,20,10` / 出力 `  1p ディグダ hp=43/166 pp=19,35,20,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0226.case` — 出力の違い。177 行目: 正解 `  1p キングドラ hp=115/131 status=どく pp=19,5,5,20` / 出力 `  1p キングドラ hp=89/131 status=どく pp=19,5,5,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0229.case` — 出力の違い。194 行目: 正解 `  2p ピクシー hp=122/179 item=たべのこし pp=35,5,5,20` / 出力 `  2p ピクシー hp=168/179 item=たべのこし pp=35,5,5,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0246.case` — 出力の違い。188 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0260.case` — 出力の違い。175 行目: 正解 `  1p トゲピー hp=72/82 pp=20,20,20,15` / 出力 `  1p トゲピー hp=30/82 pp=20,20,20,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0282.case` — 出力の違い。188 行目: 正解 `  2p ニドリーノ hp=96/177 item=きのみジュース pp=20,5,5,15` / 出力 `  2p ニドリーノ hp=155/177 item=きのみジュース pp=20,5,5,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0283.case` — 出力の違い。190 行目: 正解 `  2p オニスズメ hp=53/66 pp=10,10,15,15` / 出力 `  2p オニスズメ hp=66/66 pp=10,10,15,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0284.case` — 出力の違い。175 行目: 正解 `  1p ニドクイン hp=92/105 item=たべのこし pp=20,5,5,20` / 出力 `  1p ニドクイン hp=55/105 item=たべのこし pp=20,5,5,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0301.case` — 出力の違い。188 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0305.case` — 出力の違い。178 行目: 正解 `  1p マルマイン hp=132/150 item=きせきのみ pp=10,20,10,20` / 出力 `  1p マルマイン hp=100/150 item=きせきのみ pp=10,20,10,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0306.case` — エラー。終了コード 1: 48: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0307.case` — エラー。終了コード 1: 51: 警告: 使われなかった乱数です: 1p future_accuracy / 55: 必要な乱数がありません: 1p future_accuracy: n/256
- `cases/simulator/corners/spikes_two_and_future_sight/0309.case` — 出力の違い。186 行目: 正解 `  1p カビゴン hp=161/184 status=どく pp=14,20,20,20` / 出力 `  1p カビゴン hp=144/184 status=どく pp=14,20,20,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0311.case` — 出力の違い。175 行目: 正解 `  1p イシツブテ hp=33/37 pp=10,10,15,10` / 出力 `  1p イシツブテ hp=5/37 pp=10,10,15,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0316.case` — 出力の違い。174 行目: 正解 `  1p ツボツボ hp=98/130 status=どく pp=14,20,35,25` / 出力 `  1p ツボツボ hp=15/130 status=どく pp=14,20,35,25`
- `cases/simulator/corners/spikes_two_and_future_sight/0317.case` — 出力の違い。184 行目: 正解 `  1p ライコウ hp=121/138 item=たべのこし pp=10,20,20,5` / 出力 `  1p ライコウ hp=102/138 item=たべのこし pp=10,20,20,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0318.case` — エラー。終了コード 1: 48: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0322.case` — 出力の違い。177 行目: 正解 `  1p ポポッコ hp=149/149 pp=14,20,10,5` / 出力 `  1p ポポッコ hp=129/149 pp=14,20,10,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0324.case` — 出力の違い。177 行目: 正解 `  1p モルフォン hp=110/125 pp=19,5,5,20` / 出力 `  1p モルフォン hp=86/125 pp=19,5,5,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0325.case` — 出力の違い。188 行目: 正解 `  2p ルギア hp=159/200 item=おうごんのみ pp=40,20,15,10` / 出力 `  2p ルギア hp=200/200 item=おうごんのみ pp=40,20,15,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0332.case` — 出力の違い。175 行目: 正解 `  1p パルシェン hp=36/41 item=たべのこし pp=20,10,15,15` / 出力 `  1p パルシェン hp=1/41 item=たべのこし pp=20,10,15,15`
- `cases/simulator/corners/spikes_two_and_future_sight/0339.case` — 出力の違い。186 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0342.case` — 出力の違い。178 行目: 正解 `  1p イノムー hp=30/34 item=おうごんのみ pp=5,20,10,20` / 出力 `  1p イノムー hp=17/34 item=おうごんのみ pp=5,20,10,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0343.case` — 出力の違い。195 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0350.case` — 出力の違い。190 行目: 正解 `  2p ゴローン hp=112/157 item=きせきのみ pp=10,20,20,5` / 出力 `  2p ゴローン hp=138/157 item=きせきのみ pp=10,20,20,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0358.case` — 出力の違い。175 行目: 正解 `  1p グライガー hp=91/91 item=きせきのみ pp=15,20,35,5` / 出力 `  1p グライガー hp=62/91 item=きせきのみ pp=15,20,35,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0369.case` — 出力の違い。175 行目: 正解 `  1p ギャラドス hp=29/29 item=おうごんのみ pp=10,5,20,20` / 出力 `  1p ギャラドス hp=15/29 item=おうごんのみ pp=10,5,20,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0394.case` — エラー。終了コード 1: 48: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0395.case` — 出力の違い。188 行目: 正解 `final` / 出力 `end`
- `cases/simulator/corners/spikes_two_and_future_sight/0406.case` — 出力の違い。178 行目: 正解 `  1p フリーザー hp=130/130 pp=20,20,20,10` / 出力 `  1p フリーザー hp=89/130 pp=20,20,20,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0409.case` — エラー。終了コード 1: 51: 警告: 使われなかった乱数です: 1p future_accuracy / 55: 必要な replace がありません: 1p
- `cases/simulator/corners/spikes_two_and_future_sight/0410.case` — 出力の違い。174 行目: 正解 `  1p カイリキー hp=90/102 pp=19,15,10,10` / 出力 `  1p カイリキー hp=82/102 pp=19,15,10,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0413.case` — エラー。終了コード 1: 52: 使われない replace です
- `cases/simulator/corners/spikes_two_and_future_sight/0433.case` — エラー。終了コード 1: 47: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0441.case` — エラー。終了コード 1: 51: replace の側が違います（必要なのは 1p と 2p）
- `cases/simulator/corners/spikes_two_and_future_sight/0459.case` — エラー。終了コード 1: 52: 使われない replace です
- `cases/simulator/corners/spikes_two_and_future_sight/0468.case` — 出力の違い。185 行目: 正解 `  2p カイロス hp=21/43 item=おうごんのみ pp=10,5,20,40` / 出力 `  2p カイロス hp=38/43 item=おうごんのみ pp=10,5,20,40`
- `cases/simulator/corners/spikes_two_and_future_sight/0472.case` — エラー。終了コード 1: 52: 使われない replace です
- `cases/simulator/corners/spikes_two_and_future_sight/0485.case` — 出力の違い。178 行目: 正解 `  1p シードラ hp=100/114 pp=20,5,40,20` / 出力 `  1p シードラ hp=86/114 pp=20,5,40,20`
- `cases/simulator/corners/spikes_two_and_future_sight/0487.case` — 出力の違い。190 行目: 正解 `  2p テッポウオ hp=113/185 item=きのみジュース pp=10,20,10,5` / 出力 `  2p テッポウオ hp=162/185 item=きのみジュース pp=10,20,10,5`
- `cases/simulator/corners/spikes_two_and_future_sight/0489.case` — 出力の違い。177 行目: 正解 `  1p アズマオウ hp=123/140 pp=14,5,20,35` / 出力 `  1p アズマオウ hp=106/140 pp=14,5,20,35`
- `cases/simulator/corners/spikes_two_and_future_sight/0499.case` — 出力の違い。178 行目: 正解 `  1p ギャロップ hp=126/144 item=きせきのみ pp=5,10,30,10` / 出力 `  1p ギャロップ hp=29/144 item=きせきのみ pp=5,10,30,10`
- `cases/simulator/corners/spikes_two_and_future_sight/0500.case` — 出力の違い。183 行目: 正解 `  1p ドードー hp=120/120 status=どく pp=19,10,20,20` / 出力 `  1p ドードー hp=62/120 status=どく pp=19,10,20,20`
