# 検証の結果

- 日時: 2026-12-21 00:20 +0900
- 実行ファイル: `pokemon-stadium-gs-battle-sim/build/battle_sim`
- 実行ファイルのあるリポジトリのコミット: 1c484a0
- 一致率: **99.90%**（3000 / 3003）

| ディレクトリ | 一致 | ケース | 一致率 |
|---|--:|--:|--:|
| `real_battle/arranged/` | 83 | 83 | 100.00% |
| `real_battle/natural/` | 5 | 5 | 100.00% |
| `simulator/combinations/` | 939 | 940 | 99.89% |
| `simulator/items/` | 225 | 225 | 100.00% |
| `simulator/moves/` | 1249 | 1250 | 99.92% |
| `simulator/random/` | 499 | 500 | 99.80% |

## 一致しなかったケース

- `cases/simulator/combinations/86_7.case` — エラー。終了コード 1: 44: 必要な乱数がありません: 1p focus_band: n/256
- `cases/simulator/moves/103_2.case` — エラー。終了コード 1: 49: 1p の行動は選べません: 選択がない場面です（none を書きます）
- `cases/simulator/random/0073.case` — エラー。終了コード 1: 128: 1p の行動は選べません: 選択がない場面です（none を書きます）
