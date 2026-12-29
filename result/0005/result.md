# 検証の結果

- 日時: 2026-12-30 00:00 +0900
- 実行ファイル: `pokemon-stadium-gs-battle-sim/build/battle_sim`
- 実行ファイルのあるリポジトリのコミット: 09475c2
- 一致率: **99.91%**（18078 / 18093）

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
| `simulator/corners/spikes_after_song/` | 1689 | 1700 | 99.35% |
| `simulator/corners/spikes_after_song_both/` | 1296 | 1300 | 99.69% |
| `simulator/corners/spikes_after_trap/` | 600 | 600 | 100.00% |
| `simulator/corners/spikes_and_protect/` | 300 | 300 | 100.00% |
| `simulator/corners/spikes_on_switch/` | 500 | 500 | 100.00% |
| `simulator/corners/stage_limits/` | 450 | 450 | 100.00% |
| `simulator/corners/struggle/` | 400 | 400 | 100.00% |
| `simulator/corners/substitute/` | 400 | 400 | 100.00% |
| `simulator/corners/transform_mimic/` | 350 | 350 | 100.00% |
| `simulator/corners/weather/` | 300 | 300 | 100.00% |
| `simulator/items/` | 225 | 225 | 100.00% |
| `simulator/moves/` | 1250 | 1250 | 100.00% |
| `simulator/random/` | 500 | 500 | 100.00% |

## 一致しなかったケース

- `cases/simulator/corners/spikes_after_song/0161.case` — 出力の違い。82 行目: 正解 `  2p エビワラー hp=76/76 item=きあいのハチマキ pp=39,20,20,10` / 出力 `  2p エビワラー hp=76/76 item=きあいのハチマキ pp=39,20,19,10`
- `cases/simulator/corners/spikes_after_song/0300.case` — 出力の違い。82 行目: 正解 `  2p ヨーギラス hp=0/53` / 出力 `  2p カイロス hp=124/141 pp=10,40,20,20`
- `cases/simulator/corners/spikes_after_song/0411.case` — エラー。終了コード 1: 32: 必要な乱数がありません: 2p accuracy: n/256
- `cases/simulator/corners/spikes_after_song/0719.case` — 出力の違い。81 行目: 正解 `  1p ニドキング hp=0/11` / 出力 `  1p ホウオウ hp=163/163 item=たべのこし pp=35,10,20,20`
- `cases/simulator/corners/spikes_after_song/0924.case` — エラー。終了コード 1: 28: 必要な乱数がありません: 1p metronome: 技の名前
- `cases/simulator/corners/spikes_after_song/1069.case` — 出力の違い。81 行目: 正解 `  1p サンド hp=0/56` / 出力 `  1p テッポウオ hp=105/119 item=きのみジュース pp=15,5,10,10`
- `cases/simulator/corners/spikes_after_song/1101.case` — 出力の違い。80 行目: 正解 `  1p ドククラゲ hp=0/54` / 出力 `  1p リングマ hp=105/119 item=たべのこし pp=10,5,5,15`
- `cases/simulator/corners/spikes_after_song/1215.case` — 出力の違い。81 行目: 正解 `  1p キングラー hp=0/11` / 出力 `  1p ヤドラン hp=126/143 item=きせきのみ pp=20,15,5,5`
- `cases/simulator/corners/spikes_after_song/1353.case` — 出力の違い。81 行目: 正解 `  1p ゴーリキー hp=0/114` / 出力 `  1p フシギソウ hp=100/114 item=たべのこし pp=10,20,5,20`
- `cases/simulator/corners/spikes_after_song/1521.case` — 出力の違い。81 行目: 正解 `  1p レアコイル hp=0/57` / 出力 `  1p プリン hp=103/117 item=きのみ pp=10,15,20,10`
- `cases/simulator/corners/spikes_after_song/1574.case` — 出力の違い。82 行目: 正解 `  2p ヘラクロス hp=0/88` / 出力 `  2p マタドガス hp=167/190 pp=20,5,30,40`
- `cases/simulator/corners/spikes_after_song_both/0117.case` — 出力の違い。82 行目: 正解 `  1p ディグダ hp=0/62` / 出力 `  1p ヤドン hp=91/104 item=きのみ pp=5,20,40,5`
- `cases/simulator/corners/spikes_after_song_both/0770.case` — エラー。終了コード 1: 30: 必要な replace がありません: 2p
- `cases/simulator/corners/spikes_after_song_both/0814.case` — 出力の違い。84 行目: 正解 `  1p エビワラー hp=0/101` / 出力 `  1p タッツー hp=57/65 item=せんせいのツメ pp=10,5,20,10`
- `cases/simulator/corners/spikes_after_song_both/0922.case` — エラー。終了コード 1: 30: 必要な乱数がありません: 2p crit: n/256
