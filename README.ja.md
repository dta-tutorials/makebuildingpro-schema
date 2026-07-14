# MakeBuildingPro Schema

> 構造設計の初期段階に最適化された、軽量で扱いやすい
> 構造 BIM データ用 JSON スキーマ。Grasshopper や
> 計算的設計（コンピュテーショナルデザイン）ワークフローでの
> 高速イテレーションを念頭に設計されています。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Schema](https://img.shields.io/badge/schema-v5.9.0-blue.svg)](schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](python/)

[English README](README.md) | **日本語**

---

## これは何ですか?

**MakeBuildingPro Schema**(略称 **MBP Schema**)は、構造建築データを
表現するためのオープンな JSON スキーマです。以下の特徴を持ちます。

- **軽量**: トップレベルキーは約 50 個。1 つの JSON ファイルに収まります
- **計算処理に親和的**: 部材カタログ(定義)とレイアウト(配置)が
  明確に分離されており、Grasshopper、Python、その他のプロシージャル
  なワークフローに最適です
- **BIM フレンドリー**: IFC、Revit ファミリ、Speckle、BHoM など
  業界標準フォーマットと連携しやすい設計です
- **カーボンを意識**: すべての材料エントリに `CO2_Factor` を持たせる
  ことができ、設計初期段階からエンボディドカーボン分析が可能です
- **学術的ではなく実務的**: 日々これを使って設計する構造エンジニア
  によって設計されており、テーパー梁、スパンごとの回転、トレーリング
  スラブといった実務上の細部を反映しています

これは [MakeBuildingPro](https://github.com/dta-tutorials/MakeBuildingPro)
(パラメトリック構造設計用 Grasshopper プラグイン)で使われている
データフォーマットですが、**スキーマ自体は完全にオープンで
ツール非依存**です。軽量な構造データを読み書きしたいあらゆる
アプリケーションが利用できます。

## なぜ別のスキーマが必要なのですか?

既存の選択肢にはそれぞれトレードオフがあります。

| フォーマット | 強み | 制約 |
|--------|----------|------------|
| **IFC** (buildingSMART) | 業界標準 | 重量級。構造データが複雑なジオメトリ/プロパティ階層に埋もれる |
| **ST-Bridge** (日本) | ドメイン特化 | ロケール依存。XML が冗長。国際的な普及は限定的 |
| **Tekla / Revit ネイティブ** | ツールが豊富 | プロプライエタリ。ベンダーロックイン |
| **Speckle** | モダンでオープン | 汎用。構造ドメインのセマンティクスは持たない |
| **MBP Schema** | **ドメインクリーン + 軽量 + オープン** | 新しく、エコシステムは小規模 |

MBP Schema は、**「ちょうど良い構造設計データを、誰でも 5 分で
パース可能なフォーマットで」** というニッチを埋めることを
目指しています。本格的な BIM オーサリングツールに進む前の、
初期段階のイテレーションに最適です。

## 主な特徴

### Catalog / Layout の分離

```text
Catalog_*    — 部材定義(断面、材料、接合部)
Layout_*     — 部材配置(建物のどこに置くか)
```

この分離はエンジニアの思考(まずカタログ、次に配置)と、計算ツール
の動作(配列のループ処理)の両方にマッチします。

### 18 種類のレイアウトをカバー

柱、間柱、大梁、小梁、孫梁、片持梁、壁、スラブ、片持スラブ、ブレース、
壁開口、スラブ開口、独立 / 布 / べた基礎、杭、梁集中荷重、梁線荷重。

### 重要な箇所では「スパンごとの制御」

小梁・孫梁では、断面タイプ、スラブタイプ、Z オフセット、回転を
スパンごとに変えられます。テーパー屋根、傾斜床、ねじれた形態を
クリーンにモデル化できます。

### 規準準拠の荷重定義

日本(建築基準法施行令第 85 条)と国際(ASCE 7 / Eurocode 1)
の両方の荷重慣行をファーストクラスでサポート。積雪荷重と
荷重組み合わせも含みます。

### エンボディドカーボン会計を内蔵

すべての `Catalog_Material` エントリに `CO2_Factor`(オプション)を
持たせることができ、構造データから直接エンボディドカーボン
の見積りが可能です。

## クイックスタート

### Python リファレンスパーサーを使う

```bash
pip install mbp-data
```

```python
from mbp_data import read_json, Validator

data = read_json("project.json")
print(data.summary())

result = Validator().validate(data)
if not result.is_valid:
    for error in result.errors:
        print(error)
```

詳細は **[python/README.md](python/README.md)** を参照してください。

### または、任意の言語で生 JSON を読む

スキーマはプレーンな JSON です。JSON パーサーを持つあらゆる言語が
利用できます。公開されている JSON Schema (Draft 2020-12) は
**[`schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json`](schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json)**
（最新版）。旧版のデータはそれぞれの版で検証します —
[`v5.5.0`](schemas/MakeBuildingPro_BuildingData_Schema_v5.5.0.json) /
[`v5.0.1`](schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json) を併置しています
にあります。

標準的なツールで検証できます。例:

```bash
# Node.js with ajv
npx ajv-cli validate -s schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json -d project.json

# Python with check-jsonschema
pipx run check-jsonschema --schemafile schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json project.json
```

## リポジトリ構成

```text
makebuildingpro-schema/
├── README.md                    # 英語版
├── README.ja.md                 # このファイル(日本語版)
├── LICENSE                      # MIT
├── SCHEMA.md                    # スキーマ完全仕様書(英語)
├── SCHEMA.ja.md                 # スキーマ完全仕様書(日本語)
├── schemas/
│   ├── MakeBuildingPro_BuildingData_Schema_v5.9.0.json   # 最新（Grid_Nodes 追加）
│   ├── MakeBuildingPro_BuildingData_Schema_v5.5.0.json
│   └── MakeBuildingPro_BuildingData_Schema_v5.0.1.json
├── samples/
│   ├── tiny_office.json         # 1 階建ての最小サンプル
│   ├── slanted_perimeter.json   # v5.9.0 Grid_Nodes サンプル（折れ外周）
│   └── cascade_twist_3F.json    # v5.0.1 機能を網羅したサンプル
├── python/                      # Python リファレンスパーサー(mbp-data パッケージ)
│   ├── README.md
│   ├── pyproject.toml
│   ├── mbp_data/
│   └── tests/
└── docs/                        # 補足ドキュメント
```

## 標準とエコシステム

MBP Schema は、既存の標準を **置き換えるのではなく補完する** ことを
目指しています。

| 連携先 | 状態 | 備考 |
|------------|--------|-------|
| **IFC4 / IFC4.3** | マッピング可能 | 主要部材は IfcColumn / IfcBeam / IfcSlab / IfcWall / IfcFooting / IfcPile にきれいにマップ可能 |
| **ISO 19650** | 互換 | プロジェクトメタデータを保持。LOD 風のステータスフィールドは v6.0 で予定 |
| **Speckle** | アダプタ予定(v5.2) | ストリームベースのリアルタイム交換 |
| **BHoM** | アダプタ予定(v5.3) | BHoMObject 変換 |
| **Karamba3D** | アダプタ予定(v5.3) | Grasshopper ネイティブの構造解析 |
| **Open BIM** | 価値観として整合 | 軽量、ベンダー中立、MIT ライセンス |

## ロードマップ(全体像)

| バージョン | 焦点 | ハイライト |
|---------|-------|------------|
| v5.0.1 | リリース済 | 布基礎、親解決方式の開口、18 レイアウトタイプ |
| v5.5.0 | リリース済 | Justification（Z 配置）、Revit_Family_Type、Design_Phase、拘束/端部解放コード |
| **v5.9.0** | **現行安定版** | **Grid_Nodes — 交点単位の水平オフセット（微非整形: 折れ・斜め通り、内部交点の調整）。追加のみ・任意。通り芯は移動後の交点を結ぶ折れ線として導出** |
| v5.0.2 | パッチ | バグ修正、英語 UI 文字列、サンプル拡張 |
| **v5.1** | 公開リリース | この GitHub リポジトリ、英語ドキュメント、Python パーサー |
| v5.2 | AI + Speckle | 自然言語建物生成器(BYOK)、Speckle アダプタ |
| v5.3 | アダプタ + Core/MBP 分離 | BHoM、Karamba3D アダプタ。コアスキーマから図面設定を分離 |
| v6.0 | 国際化 | 部材タイプ統一、ロケールプレフィックス付き拡張フィールド |
| v7.0+ | 標準化 | 業界団体との協業、言語拡張 |

詳細は [docs/ROADMAP.md](docs/ROADMAP.md) を参照(近日公開)。

## バージョニングポリシー

スキーマには **セマンティックバージョニング** を適用しています。

- **メジャー** (`vN.0.0`): 破壊的変更(フィールド削除、型変更)
- **マイナー** (`vN.M.0`): 加算的変更(新規オプションフィールド、新規レイアウト)
- **パッチ** (`vN.M.P`): 明確化と修正のみ

JSON ファイルはスキーマバージョンを `version` フィールドに宣言します。
スキーマでは `additionalProperties: true` により前方互換性を維持しており、
未知のプロパティもラウンドトリップで保持されます。

## コントリビューション

コントリビューションを歓迎します。プロジェクトはまだ初期段階のため、
以下の流れでお願いします。

1. バグ、スキーマの不足、提案については **まず Issue を開いて** ください
2. 質問、アイデア、議論には **GitHub Discussions** をご利用ください
3. ドキュメント改善、サンプル追加、Python パーサー修正の
   **プルリクエスト** を歓迎します

スキーマの大きな変更(新規トップレベルフィールド、セマンティクスの
変更)は、PR の前に Issue での議論が必要です。詳細は
[CONTRIBUTING.md](CONTRIBUTING.md) (近日公開) を参照してください。

## コミュニティ

- **Issues**: [GitHub Issues](https://github.com/dta-tutorials/makebuildingpro-schema/issues)
- **Discussions**: [GitHub Discussions](https://github.com/dta-tutorials/makebuildingpro-schema/discussions)
- **作者**: [@dta-tutorials](https://github.com/dta-tutorials)

## ライセンス

[MIT](LICENSE) — 商用・非商用を問わず、あらゆるプロジェクトで
自由にご利用ください。

---

**関連プロジェクト**

- **[MakeBuildingPro](https://github.com/dta-tutorials/MakeBuildingPro)** — MBP Schema ファイルを生成・消費する Grasshopper プラグイン
- **[mbp-data (Python)](python/)** — リファレンスパーサーライブラリ

MBP Schema を使って何か作ったら、ぜひ教えてください。
Discussion を開くか、SNS で `#MakeBuildingPro` を付けてシェア
してくださると嬉しいです。
