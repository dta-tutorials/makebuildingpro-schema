# MakeBuildingPro Schema — 仕様書

バージョン: **5.9.0**（以下の本文は v5.0.1 ベースライン。差分はここに要約）
JSON Schema (Draft 2020-12): [`schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json`](schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json)
最終更新: 2026-07-16

> **v5.9.0 — Grid_Nodes（交点移動）。** 任意のトップレベル配列
> `Grid_Nodes: [{ X_Label, Y_Label, Offset_X, Offset_Y, Notes }]` を追加。グリッド交点を
> 個別に水平移動する（全階共通）。実座標 = 名目グリッド位置 + オフセット。通り芯は
> **移動後の交点を結ぶ折れ線**として導出される — 直線の斜めは共線オフセットの結果にすぎない。
> 疎記録: (0,0) の行は書かない。本節を持たないファイルは有効な v5.5.0 文書。
> 制約: オフセットで通り沿いのラベル順序を入れ替えてはならない。移動交点に接する床
> （面部材）も参照実装 v5.10.0 以降は追随する（面の quad 化 — 暫定ゲート V-N10 は撤去。
> 参照ベイの凸性（V-N2）とべた基礎の 1 ベイ規約（V-MF-1）は必須、極端な歪みは品質警告
> V-Q1..V-Q3 で通知）。スキーマ変更はなし: スキーマは 5.9.0 のまま。
>
> **v5.5.0。** 梁・ブレースの Justification（Top/Center/Bottom）、全カタログの
> `Revit_Family_Type`、`Building_Metadata.Design_Phase`、拘束/端部解放コード、
> `Level.Slab_On_Beam`。詳細は v5.5.0 JSON Schema の description を参照。
> 5.6.x〜5.8.x は規約・検証のみ（スキーマ変更なし。5.8.0 は未リリース）。

[English version](SCHEMA.md) | **日本語**

---

## 目次

1. [概要](#1-概要)
2. [トップレベル構造](#2-トップレベル構造)
3. [プロジェクトメタデータ](#3-プロジェクトメタデータ)
4. [建物ジオメトリ (Grids & Levels)](#4-建物ジオメトリ-grids--levels)
5. [カタログ (部材定義)](#5-カタログ-部材定義)
6. [レイアウト (部材配置)](#6-レイアウト-部材配置)
7. [荷重定義](#7-荷重定義)
8. [MBP 固有拡張](#8-mbp-固有拡張)
9. [検証ルール](#9-検証ルール)
10. [バージョニングと互換性](#10-バージョニングと互換性)
11. [規約](#11-規約)
12. [用語集](#12-用語集)

---

## 1. 概要

`BuildingData` JSON ドキュメントは、**設計初期段階のイテレーション**
に適した詳細度で、1 つの建物プロジェクトの構造データを表現します。
このフォーマットの特徴:

- **フラット指向**: 47 個のトップレベルプロパティ。多くは型付きレコードの配列
- **自己完結型**: 1 つの JSON ファイル = 1 つのプロジェクト(外部 $ref 不要)
- **ツール非依存**: JSON パーサーを持つあらゆる言語で読み書き可能
- **前方互換**: 未知のプロパティはラウンドトリップで保持される

### 設計原則

1. **Catalog / Layout の分離**: 定義と配置の分離
2. **ユニバーサルな型**: 部材タイプは `Steel` / `Concrete` / `Composite` / `Timber`
3. **スパン単位の粒度**: 小梁・孫梁はスパンごとの制御に対応
4. **オープンな拡張**: すべてのレコードに `CustomProperties` マップを持つ

---

## 2. トップレベル構造

`BuildingData` JSON は、以下の 47 プロパティで構成されます。

```text
BuildingData
├── スキーマメタデータ (3)
│   ├── $schema             — スキーマ URI(定数)
│   ├── version             — スキーマバージョン(例: "5.0.1")
│   └── metadata            — 生成情報(タイムスタンプ、アプリ、バージョン)
│
├── プロジェクト情報 (4)
│   ├── Building_Metadata   — プロジェクト名、設計者、規準など (19 フィールド)
│   ├── Global              — 単位、原点、北方向
│   ├── Grids                — GridLine の配列
│   └── Levels              — Level の配列
│
├── カタログ (16)
│   ├── 既存 8: Column, MainBeam, SecondaryBeam, Brace, Post, Wall, Slab, Material
│   ├── v5.0 で追加 7: IsolatedFoundation, MatFoundation, Pile, Connection,
│   │                  WallLoad, PointLoad, LineLoad
│   └── v5.0.1 で追加 1: StripFoundation
│
├── 荷重設定 (5)
│   ├── Load_Setting        — レガシー v4 (後方互換のため保持)
│   ├── Load_Settings_JPN   — 建築基準法施行令第 85 条準拠
│   ├── Load_Settings_INT   — 国際 (ASCE / Eurocode 風)
│   ├── Snow_Load_Settings  — 積雪荷重パラメータ
│   └── Load_Combinations   — 荷重組み合わせ係数
│
├── レイアウト (18)
│   ├── 既存 9: Column, MainBeam, SecondaryBeam, CantileverBeam, Brace, Post,
│   │          Wall, Slab, CantileverSlab
│   ├── v5.0 で追加 8: TertiaryBeam, WallOpening, SlabOpening,
│   │                IsolatedFoundation, MatFoundation, Pile,
│   │                BeamPointLoad, BeamLineLoad
│   └── v5.0.1 で追加 1: StripFoundation
│
└── MBP 固有 (1)
    └── Structural_Plan     — 図面・レンダリング設定 (MBP 専用、v5.3 で分離予定)
```

### 必須トップレベルプロパティ

JSON Schema では 5 つのプロパティが必須となっています。

- `$schema`
- `version`
- `Global`
- `Grids`
- `Levels`

それ以外のトップレベルプロパティはすべてオプションです。
明示性のため、キーを省略するよりも空配列を使うことを推奨します。

---

## 3. プロジェクトメタデータ

### 3.1 `$schema`

スキーマバージョンを示す URI。現在:

```json
"$schema": "https://makebuildingpro.com/schema/v5.0.1"
```

### 3.2 `version`

スキーマのセマンティックバージョン文字列。`$schema` URI のバージョン
と一致する必要があります。

```json
"version": "5.0.1"
```

### 3.3 `metadata`

生成メタデータ(情報目的のみ。検証はされません)。

```json
"metadata": {
    "generatedAt": "2026-05-10T09:30:00Z",
    "application": "MakeBuildingPro",
    "applicationVersion": "5.0.1",
    "schemaVersion": "5.0.1"
}
```

### 3.4 `Building_Metadata`

プロジェクトレベルの情報 (19 フィールド)。配列ではなく単一オブジェクト。

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Project_Name` | string | プロジェクト表示名 |
| `Building_Name` | string | 建物名(プロジェクト内) |
| `Project_Code` | string | 内部プロジェクトコード |
| `Client_Name` | string | クライアント / オーナー |
| `Architect_Name` | string | 建築設計者 / 事務所 |
| `Created_Date` | string | ISO 8601 日時 |
| `Modified_Date` | string | ISO 8601 日時 |
| `Structure_Type` | string | "S" / "RC" / "SRC" / "W" / "Mixed" |
| `Stories_Above` | int | 地上階数 |
| `Stories_Below` | int | 地下階数 |
| `Building_Use` | string | "Office", "Residence", "Factory" など |
| `Design_Standard` | string | "JPN_2024", "IBC_2021" など |
| `Seismic_Zone` | string | 地域別規準 |
| `Site_Class` | string | 土質分類 |
| `Seismic_System_X` | string | "Moment_Frame", "Braced_Frame" など |
| `Seismic_System_Y` | string | (Y 方向、X と同形式) |
| `Basic_Wind_Speed` | float | 基準風速 (m/s) |
| `Terrain_Category` | string | 地表面粗度区分 |
| `Notes` | string | 自由記述 |

### 3.5 `Global`

プロジェクト全体の設定。

| フィールド | 型 | 既定値 | 説明 |
|-------|------|---------|-------------|
| `UnitSystem` | string | `"metric"` | `"metric"` (mm) または `"imperial"` (inch) |
| `Origin_X` | float | `0.0` | グリッド原点 X オフセット (mm または inch) |
| `Origin_Y` | float | `0.0` | グリッド原点 Y オフセット |
| `Origin_Z` | float | `0.0` | Rhino Z 座標における GL 標高 |
| `North_Direction` | string | `"Y+"` | `"Y+"` / `"Y-"` / `"X+"` / `"X-"` |
| `True_North_Angle` | float | `0.0` | 真北からのずれ角度(度) |

---

## 4. 建物ジオメトリ (Grids & Levels)

### 4.1 `Grids` — `GridLine` の配列

建物のグリッドシステム。各エントリは X 軸または Y 軸上の 1 本の通り芯。

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Axis` | string | `"X"` または `"Y"` |
| `Label` | string | 表示ラベル(例: `"X1"`, `"Y2"`) |
| `Span` | float | 同一軸上の前グリッドからの距離 (mm) |
| `Distance` | float | 原点からの累積距離(計算値、最初のグリッドは 0) |

**検証**: 各軸の最初のグリッドは `Span = 0` でなければなりません。

### 4.2 `Levels` — `Level` の配列

建物の階層。

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Name` | string | フロア識別子(例: `"1F"`, `"B1F"`, `"RF"`) |
| `Label` | string | 表示ラベル(例: `"1FL"`, `"RFL"`) |
| `Height` | float | フロア間距離 (mm)。最下階は 0 |
| `Distance` | float | 基準からの累積距離(計算値) |
| `Top_of_Beam_Offset` | float | 床レベルから梁天端への Z オフセット(通常 0 か負値) |
| `SL_Offset` | float | スラブレベルへの Z オフセット(通常 0 か負値) |

---

## 5. カタログ (部材定義)

カタログは構造部材の **タイプ** を定義します。各カタログエントリは
一意のキー(多くは `Type_ID`、材料は `Material_ID`、荷重は `Load_ID`)を
持ちます。

### 5.1 共通フィールド (ICatalog 実装クラスすべて)

以下のフィールドは `Catalog_Column`、`Catalog_MainBeam`、
`Catalog_SecondaryBeam`、`Catalog_Brace`、`Catalog_Post`、`Catalog_Wall`、
`Catalog_Slab`、`Catalog_IsolatedFoundation`、`Catalog_StripFoundation`、
`Catalog_MatFoundation`、`Catalog_Pile`、`Catalog_Connection` に共通。

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Type_ID` | string | 一意な識別子(主キー、例: `"C1"`, `"G1"`) |
| `Mark` | string | 図面凡例マーカー(オプション) |
| `Member_Type` | string | `"S"` / `"RC"` / `"SRC"` / `"W"` (v6.0 で正規化予定) |
| `Revit_Family` | string | BIM 連携用の Revit ファミリ名(オプション) |
| `Notes` | string | 自由記述 |
| `CustomProperties` | object | ユーザー定義の拡張プロパティ(キー・バリュー) |

### 5.2 `Catalog_Column`

柱の部材定義。鋼、RC、SRC、木造をサポートし、3 段テーパーにも対応。

主な追加フィールド:
- `Number_Of_Sections`: `"1"` (一様)、`"2"` (線形テーパー)、`"3"` (3 段)
- 鋼: `ShapeType_S` (`"H"` / `"Box"` / `"Pipe"` / `"C"` / `"L"`)、`Section_Profile_S_Start/Middle/End`、`Material_S`
- RC: `ShapeType_RC` (`"Rect"` / `"Round"`)、`Section_Profile_RC_*`、`Material_RC`、`Rebar_Main_X`、`Rebar_Main_Y`、`Rebar_Hoop`
- 木造: `ShapeType_W`、`Section_Profile_W_*`、`Material_W`
- 鋼断面性能(オプション): `A_S`、`Ix_S`、`Iy_S`、`Zx_S`、`Weight_Per_M`、`Width_Thickness_Class`

### 5.3 `Catalog_MainBeam`, `Catalog_SecondaryBeam`

梁の部材定義。Column と同じフィールド構造に加え、梁特有の配筋名
(`Rebar_Main_Top_Start/Middle/End`、`Rebar_Main_Bottom_Start/Middle/End`、
`Rebar_Stirrup_Start/Middle/End`)を持ちます。

梁特有の追加フィールド:
- `Taper_Length_Start`、`Taper_Length_End` (nullable float, mm) — 3 段テーパー用

**注**: `Catalog_TertiaryBeam` は **存在しません**。孫梁は `Catalog_SecondaryBeam`
のエントリを再利用します(v5.0.1 設計判断)。

### 5.4 `Catalog_Brace`

ブレース(斜材)の定義。梁よりシンプル(テーパーなし):
- `Number_Of_Sections`、`ShapeType_S/RC`、`Section_Profile_S/RC_Start/End`、`Material_S/RC`
- `Is_Double_Brace`: bool — ペア(X 型)ブレースか?

### 5.5 `Catalog_Post`

間柱(スタッドコラム)の定義。Column より簡潔。

### 5.6 `Catalog_Wall`

壁定義。

| フィールド | 説明 |
|-------|-------------|
| `ShapeType` | `"Rect"` |
| `Thickness` | 壁厚 (mm) |
| `Width` | 壁幅(無開口壁では通常 Thickness と同じ) |
| `Material_RC` | RC 材料 ID |
| `Rebar_Vertical` | 縦筋仕様 |
| `Rebar_Horizontal` | 横筋仕様 |
| `Rebar_Opening` | 開口補強筋仕様 |

### 5.7 `Catalog_Slab`

スラブ定義。

| フィールド | 説明 |
|-------|-------------|
| `Depth` | スラブ厚 (mm) |
| `Material_RC` | RC 材料 ID |
| `Rebar_Top_Short`、`Rebar_Top_Long` | 上端筋(短辺・長辺方向) |
| `Rebar_Bottom_Short`、`Rebar_Bottom_Long` | 下端筋 |
| `Load_ID` | 荷重エントリへの参照(例: `LoadSettingJPN.Load_ID`) |

### 5.8 `Catalog_Material`

材料定義。主キーは `Type_ID` ではなく `Material_ID`。

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Material_ID` | string | 例: `"SN490"`, `"Fc24"`, `"Timber_Cedar"` |
| `Category` | string | `"Steel"`, `"Concrete"`, `"Wood"` など |
| `E_Modulus`、`G_Modulus`、`Poisson_Ratio` | float | 弾性係数 (nullable) |
| `Fy`、`Fu`、`Fc` | float | 強度値 (nullable) |
| `Density` | float | kg/m³ (nullable) |
| `CO2_Factor` | float | エンボディドカーボン係数 (kg-CO2e per kg または m³) |
| `Unit` | string | `CO2_Factor` の単位(例: `"kg-CO2e/kg"`、`"kg-CO2e/m3"`) |
| `Standard` | string | 材料規格(例: `"JIS"`、`"ASTM"`) |
| `Notes`、`CustomProperties` | | |

### 5.9 基礎カタログ (v5.0 および v5.0.1)

#### `Catalog_IsolatedFoundation` (独立基礎)

ICatalog 共通フィールドに加え:

| フィールド | 説明 |
|-------|-------------|
| `Shape` | `"Rect"` / `"Stepped"` |
| `Width_X`、`Width_Y` | 平面寸法 (mm) |
| `Depth` | 全深さ |
| `Depth_Step1` | ステップ深さ(段差付きの場合) |
| `Embed_Depth` | GL からの根入れ |
| `Pedestal_Width_X/Y`、`Pedestal_Height` | 立ち上がり寸法 |
| `Material_RC` | 材料 ID |
| `Rebar_Bottom_X/Y`、`Rebar_Top_X/Y` | 配筋 |
| `Cover_Bottom` | コンクリートかぶり厚 (mm) |
| `Bearing_Capacity` | 設計支持力 (kN/m²) |

#### `Catalog_StripFoundation` (布基礎、v5.0.1 新規)

ICatalog 共通フィールドに加え:

| フィールド | 説明 |
|-------|-------------|
| `Footing_Width` | フーチング平面幅 (mm) |
| `Footing_Depth` | フーチングスラブ深さ (mm) |
| `Stem_Width`、`Stem_Height` | 立ち上がり寸法 |
| `Embed_Depth` | GL からの根入れ |
| `Material_RC` | 材料 ID |
| `Rebar_Main_Top`、`Rebar_Main_Bottom` | 主筋(長手方向) |
| `Rebar_Stirrup` | あばら筋仕様 |
| `Rebar_Footing_Bottom` | フーチング底面横筋 |
| `Cover_Bottom`、`Cover_Side` | かぶり寸法 |
| `Bearing_Capacity` | 設計支持力 (kN/m²) |

#### `Catalog_MatFoundation` (べた基礎)

| フィールド | 説明 |
|-------|-------------|
| `Slab_Thickness` | べたスラブ厚 (mm) |
| `Downstand_Depth`、`Downstand_Width` | 下がり梁寸法(オプション) |
| `Rebar_Top_Short/Long`、`Rebar_Bottom_Short/Long` | 配筋 |
| `Cover_Bottom`、`Cover_Top` | かぶり寸法 |
| `Bearing_Capacity` | 設計支持力 |

#### `Catalog_Pile` (杭)

| フィールド | 説明 |
|-------|-------------|
| `Pile_Type` | `"Cast-in-place"`, `"PHC"`, `"Steel_Pipe"`, `"H_Steel"` |
| `Diameter` | 杭径 (mm) |
| `Length` | 杭全長 (mm) |
| `Pile_Grade` | グレード仕様 |
| `Wall_Thickness` | 鋼管杭用 |
| `Joint_Type` | `"Welded"`, `"Mechanical"` |
| `Material_RC` | 材料 ID |
| `Rebar_Main`、`Rebar_Spiral` | 配筋 |
| `Cover` | コンクリートかぶり厚 |
| `Support_Type` | `"End_Bearing"`, `"Friction"` |
| `Design_Load` | 設計支持力 (kN) |

#### `Catalog_Connection` (v5.0)

接合部定義(現状は最小限。v5.1+ でボルト・溶接詳細を追加予定)。

| フィールド | 説明 |
|-------|-------------|
| `Connection_Type` | `"Pin"`, `"Fixed"`, `"Semi-Rigid"` など |
| `Rotational_Stiffness` | kNm/rad (半剛接用) |
| `Moment_Capacity` | kNm |

### 5.10 荷重カタログ (`Load_ID` を使用)

これらのカタログは主キーに `Type_ID` ではなく `Load_ID` を使います。

#### `Catalog_WallLoad` (壁面荷重)

| フィールド | 説明 |
|-------|-------------|
| `Load_ID` | 例: `"WL1"` |
| `Description` | "ALC 100t カーテンウォール" |
| `DL_Area` | 死荷重 (kN/m²) |
| `LL_Area` | 活荷重 (kN/m²) |

#### `Catalog_PointLoad` (集中荷重)

| フィールド | 説明 |
|-------|-------------|
| `Load_ID` | 例: `"PL1"` |
| `P_Dead` | 死荷重 (kN) |
| `P_Live` | 活荷重 (kN) |

#### `Catalog_LineLoad` (線荷重)

| フィールド | 説明 |
|-------|-------------|
| `Load_ID` | 例: `"LL1"` |
| `W_Dead` | 死荷重 (kN/m) |
| `W_Live` | 活荷重 (kN/m) |

---

## 6. レイアウト (部材配置)

レイアウトはカタログ部材を建物の特定の場所に配置します。各レイアウト
エントリは `Type_ID`(または `Load_ID`)でカタログを参照します。

### 6.1 共通フィールド (Layout エントリすべて)

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Instance_ID` | string | UUID v4(自動生成、IFC GlobalId 互換) |
| `Floor` | string | `Levels[].Name` のフロア名 |
| `Is_Void` | bool | true の場合、削除済みとして扱う |
| `Notes` | string | |
| `CustomProperties` | object | |

### 6.2 `Layout_Column`

| フィールド | 説明 |
|-------|-------------|
| `Grid_Intersection` | グリッドラベル(例: `"X1-Y1"`) |
| `Type_ID` | `Catalog_Column.Type_ID` への参照 |
| `Column_Base_Type` | `"Fixed"`, `"Pin"`, `"Roller"` |
| `Rotation` | Z 軸回りの回転(度) |
| `Offset_X`、`Offset_Y` | グリッド交点からの平面オフセット |
| `Offset_Base`、`Offset_Top` | 柱脚・柱頭の Z オフセット |

### 6.3 `Layout_MainBeam`

| フィールド | 説明 |
|-------|-------------|
| `Start_Grid`、`End_Grid` | 端部のグリッドラベル |
| `Type_ID` | `Catalog_MainBeam.Type_ID` への参照 |
| `Rotation` | 梁軸回りの回転(度、0 = 強軸) |
| `Offset_Start_X/Y/Z`、`Offset_End_X/Y/Z` | 端部オフセット |
| `Joint_Start`、`Joint_End` | `"Rigid"` / `"Pin"` / `"Roller"` |

### 6.4 `Layout_SecondaryBeam`

小梁はスラブ区画を分割します。スパン単位のデータは `Spans` 配列に格納。

| フィールド | 説明 |
|-------|-------------|
| `Area_Code` | 区画(例: `"X1Y1-X2Y2"`) |
| `Direction` | `"X"` または `"Y"` |
| `Division` | 小梁本数(スラブ分割数 = `Division + 1`) |
| `Spans` | `SpanEntry` 配列(長さ = `Division`) |
| `Joint_Start`、`Joint_End` | 端部条件(通常 `"Pin"`) |
| `Trailing_Slab_Type_ID` | 最終(Division+1 番目)スラブタイプ |
| `Trailing_Offset_Slab_Z` | 最終スラブ Z オフセット |

#### `SpanEntry`

小梁・孫梁のスパン単位データ。

| フィールド | 説明 |
|-------|-------------|
| `Span_Index` | 1 始まりインデックス |
| `Type_ID` | このスパンの梁タイプ(null = 梁なし、スラブのみ) |
| `Slab_Type_ID` | この区画のスラブタイプ |
| `Offset_Start_Z`、`Offset_End_Z` | 梁 Z オフセット |
| `Offset_Slab_Z` | この区画のスラブ Z オフセット |
| `Rotation` | スパン単位の回転(度) |

### 6.5 `Layout_TertiaryBeam` (孫梁、v5.0)

孫梁は親小梁のスパンを分割します。型定義には `Catalog_SecondaryBeam` を
使います(専用の Tertiary カタログはなし)。

親参照フィールド:
- `Parent_Instance_ID` — 親小梁の UUID(推奨)
- `Parent_Area_Code`、`Parent_Direction`、`Parent_Span_Index` — フォールバック解決キー

加えて、SecondaryBeam と同じフィールド (`Direction`, `Division`, `Spans` など)。

### 6.6 `Layout_CantileverBeam`

| フィールド | 説明 |
|-------|-------------|
| `Type` | `"Beam"` (フル片持) または `"BeamNose"` (セットバック型) |
| `Base_Grid` | アンカーグリッド(例: `"X1-Y1"` または `"X1/Y1-X2/Y1"`) |
| `Direction` | `"X+"`, `"X-"`, `"Y+"`, `"Y-"` |
| `Length` | 片持長(またはノーズのセットバック) |
| `Type_ID` | `Catalog_SecondaryBeam.Type_ID` への参照 |
| `Offset_Start_*`、`Offset_End_*` | 端部オフセット |
| `Rotation`、`Joint_Start`、`Joint_End` | |

### 6.7 `Layout_Brace`

| フィールド | 説明 |
|-------|-------------|
| `Start_Grid`、`End_Grid` | 端部(一方が他方より上) |
| `Type_ID` | `Catalog_Brace.Type_ID` への参照 |
| `Is_Double` | シングルか X 型ダブルか |

### 6.8 `Layout_Post`

| フィールド | 説明 |
|-------|-------------|
| `Grid_Intersection` | グリッドラベル |
| `Type_ID` | `Catalog_Post.Type_ID` への参照 |
| `Position_X`、`Position_Y` | 平面位置オフセット |
| `Rotation`、`Offset_Base`、`Offset_Top` | |

### 6.9 `Layout_Wall`

| フィールド | 説明 |
|-------|-------------|
| `Start_Grid`、`End_Grid` | 端部 |
| `Type_ID` | `Catalog_Wall.Type_ID` への参照 |
| `Offset_Start_X/Y`、`Offset_End_X/Y` | 端部オフセット |
| `Wall_Load_ID` | `Catalog_WallLoad.Load_ID` への参照(オプション) |

### 6.10 `Layout_WallOpening` (v5.0)

| フィールド | 説明 |
|-------|-------------|
| `Parent_Instance_ID` | (v5.0.1) 親壁の UUID(推奨) |
| `Start_Grid`、`End_Grid` | 親壁の端部グリッド(フォールバック解決) |
| `Offset_From_Start` | 壁始点から開口左端までの距離 (mm) |
| `Width`、`Height` | 開口寸法 (mm) |
| `Sill_Height_From_FL` | 開口下端の床レベルからの高さ (mm) |
| `Opening_Type` | `"Door"`, `"Window"`, `"Void"` |

### 6.11 `Layout_Slab`、`Layout_SlabOpening`、`Layout_CantileverSlab`

#### `Layout_Slab`

| フィールド | 説明 |
|-------|-------------|
| `Area_Code` | 例: `"X1Y1-X2Y2"` |
| `Type_ID` | `Catalog_Slab.Type_ID` への参照 |
| `Offset_Z` | 床レベルからの Z オフセット |

#### `Layout_SlabOpening` (v5.0)

| フィールド | 説明 |
|-------|-------------|
| `Area_Code` | 親スラブの区画コード(`Layout_Slab` または `Layout_SecondaryBeam` と一致) |
| `Center_X`、`Center_Y` | 区画左下隅を基準とした開口中心 (mm) |
| `Width`、`Depth` | 開口寸法 (mm) |
| `Shape` | `"Rect"` または `"Circle"` |

#### `Layout_CantileverSlab`

| フィールド | 説明 |
|-------|-------------|
| `Parent_Area_Code` | 親スラブ |
| `Direction` | 片持方向(`"X+"` など) |
| `Length` | 片持長 |
| `Type_ID` | `Catalog_Slab.Type_ID` への参照 |
| `Offset_Z` | Z オフセット |

### 6.12 基礎レイアウト (v5.0 / v5.0.1)

#### `Layout_IsolatedFoundation`

| フィールド | 説明 |
|-------|-------------|
| `Floor` | 最下階(例: `"1F"` または `"B1F"`)。v5.0.1 では `"GL"` は使わない |
| `Grid_Intersection` | グリッドラベル |
| `Type_ID` | `Catalog_IsolatedFoundation.Type_ID` への参照 |
| `Offset_X`、`Offset_Y`、`Offset_Top` | |

#### `Layout_StripFoundation` (v5.0.1 新規)

2 つのグリッド点間に配置される布基礎(壁配置と類似)。

| フィールド | 説明 |
|-------|-------------|
| `Floor` | 最下階 |
| `Start_Grid`、`End_Grid` | 端部 |
| `Type_ID` | `Catalog_StripFoundation.Type_ID` への参照 |
| `Offset_Start`、`Offset_End` | グリッドからのインセット (mm、軸方向) |
| `Offset_Top` | 天端標高オフセット |

#### `Layout_MatFoundation`

| フィールド | 説明 |
|-------|-------------|
| `Floor` | 最下階 |
| `Area_Code` | べたスラブ区画 |
| `Type_ID` | `Catalog_MatFoundation.Type_ID` への参照 |
| `Offset_Z` | |

#### `Layout_Pile`

| フィールド | 説明 |
|-------|-------------|
| `Floor` | 最下階 |
| `Grid_Intersection` | グリッドラベル |
| `Type_ID` | `Catalog_Pile.Type_ID` への参照 |
| `Arrangement` | `"1P"`, `"2P"`, `"3P"`, `"4P"`, `"6P"`, `"9P"` (5P/7P/8P は v5.1 で予定) |
| `Pile_Cap_Width_X/Y`、`Pile_Cap_Depth` | パイルキャップ寸法 |
| `Offset_Top` | |

### 6.13 梁荷重レイアウト (v5.0)

#### `Layout_BeamPointLoad`

梁上の集中荷重。

| フィールド | 説明 |
|-------|-------------|
| `Floor` | |
| `Parent_Member_Type` | (v5.0.1) `"MainBeam"`, `"SecondaryBeam"`, `"CantileverBeam"`, `"TertiaryBeam"` |
| `Parent_Span_Index` | (v5.0.1) SecondaryBeam / TertiaryBeam 親用 (1 始まり、nullable) |
| `Start_Grid`、`End_Grid` | 親梁の端部 |
| `Load_ID` | `Catalog_PointLoad.Load_ID` への参照 |
| `Position` | 梁始点からの距離 (mm) |

#### `Layout_BeamLineLoad`

梁上の分布荷重。

| フィールド | 説明 |
|-------|-------------|
| `Floor` | |
| `Parent_Member_Type`、`Parent_Span_Index` | (v5.0.1) — 集中荷重と同じ |
| `Start_Grid`、`End_Grid` | 親梁の端部 |
| `Load_ID` | `Catalog_LineLoad.Load_ID` への参照 |
| `Range_Start`、`Range_End` | 梁始点からの距離 (mm)。両方 0 より大きい |

---

## 7. 荷重定義

トップレベルに 5 種類の荷重設定コレクションがあります。

### 7.1 `Load_Setting` (レガシー)

v4 後方互換のため保持。新規プロジェクトでは `Load_Settings_JPN` または
`Load_Settings_INT` を使用してください。

### 7.2 `Load_Settings_JPN` (建築基準法施行令第 85 条)

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Load_ID` | string | 主キー(例: `"LD1"`) |
| `Room_Name` | string | `"事務室"`, `"住宅"` など |
| `DL` | float | 死荷重 (kN/m²) |
| `LL_Floor` | float | 床用活荷重 (kN/m²) |
| `LL_Frame` | float | 大梁・柱・基礎用活荷重 (kN/m²) |
| `LL_Seismic` | float | 地震力検討用活荷重 (kN/m²) |
| `Is_Roof` | bool | 屋根階の場合 true |
| `Snow_Zone_ID` | string | `Snow_Load_Settings.Zone_ID` への参照 |
| `Notes` | string | |

### 7.3 `Load_Settings_INT` (国際)

ASCE 7 / Eurocode 1 系の慣行に対応。

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Load_ID` | string | |
| `Description` | string | |
| `DL` | float | 死荷重 |
| `SDL` | float | 仕上げ荷重(Superimposed Dead Load) |
| `LL` | float | 活荷重 |
| `Load_Case_DL`, `Load_Case_SDL`, `Load_Case_LL` | string | 解析ソフト用の荷重ケース名 |
| `Is_Roof`, `Snow_Zone_ID`, `Notes` | | |

### 7.4 `Snow_Load_Settings`

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Zone_ID` | string | 例: `"SZ1"` |
| `Description` | string | |
| `Ground_Depth_cm` | float | 設計用積雪深 (cm) |
| `Unit_Load` | float | cm あたりの単位荷重 (kN/m²/cm) |
| `Reduction_Factor` | float | 屋根勾配低減係数(既定 1.0) |
| `Snow_Load_kPa` | float | 屋根積雪荷重(計算値) |
| `Ground_Load_kPa` | float | 地上積雪荷重(計算値) |
| `Load_Case_Name` | string | |
| `Notes` | string | |

### 7.5 `Load_Combinations`

| フィールド | 型 | 説明 |
|-------|------|-------------|
| `Combo_ID` | string | 例: `"LT-1"`, `"EQ-X+"`, `"WN-Y-"` |
| `Name` | string | 表示名 |
| `Combo_Type` | string | `"Linear Add"`, `"Envelope"` |
| `Case_Name` | string | 参照する荷重ケース |
| `Factor` | float | 組み合わせ係数(例: 1.0, 1.4, 1.6) |
| `Notes` | string | |

---

## 8. MBP 固有拡張

### 8.1 `Structural_Plan`

MakeBuildingPro プラグインの平面・伏図生成コンポーネントが使う
図面・レンダリング設定。**外部ツールはこのセクションを無視すべき**
です — MBP 固有の領域です。

この 27 フィールドのオブジェクトは以下を設定します:
- ラベル・寸法のテキスト高さ
- 出力図面のレイヤー命名
- 寸法スタイル(オフセット、ティック長、テキストオフセット)
- ハッチ設定(透明度、パターン)
- 平面・断面のレイアウト間隔

**廃止予定通知**: スキーマ v6.0 で本エンティティは別の
`DrawingConfiguration` スキーマに移行されます。現時点でこのセクション
を無視している外部ツールは、その変更の影響を一切受けません。

---

## 9. 検証ルール

スキーマは JSON Schema レベルで以下を強制します。

- トップレベルの `$schema`、`version`、`Global`、`Grids`、`Levels` は必須
- ほとんどのフィールド型は制約付き(string、number、integer、boolean、array、object)
- ルートおよびオブジェクト内で `additionalProperties: true` → 未知のフィールドは保持

JSON Schema を超えて、`mbp-data` Python パーサー(および MakeBuildingPro
プラグインの V01 Validator)は以下の **セマンティックルール** をチェックします。

| ルール | 重大度 | 説明 |
|------|----------|-------------|
| 孫梁の親解決 | エラー | 親小梁が一意に解決可能であること |
| 壁開口の親解決 | エラー | 親壁が一意に解決可能であること |
| 壁開口の重複・はみ出し | エラー | 同じ壁内の複数開口が重ならないこと |
| スラブ開口の親解決 | エラー | Area_Code がスラブ区画または小梁区画と一致すること |
| スラブ開口の重複・はみ出し | エラー | 同じスラブ内での AABB 重複検知 |
| 梁荷重の親解決 | エラー | 親梁が存在し、Load_ID がカタログを参照していること |
| BeamLineLoad 範囲の妥当性 | エラー | `Range_End > Range_Start > 0` |
| 基礎の Floor の妥当性 | エラー | `Floor` が `Levels` に存在すること(v5.0.1 では `"GL"` 不可) |
| 杭の Floor の妥当性 | エラー | 同上 |
| 壁荷重の指定 | 警告 | `Wall_Load_ID` が空の場合、構造自重のみが適用される |

これらは JSON Schema(構造のみ検証、セマンティクスは見ない)には
含まれず、データ取り込み時にパーサー・プラグインが検証します。

---

## 10. バージョニングと互換性

### 10.1 セマンティックバージョニング

- **メジャー** (`vN.0.0`): 既存フィールドへの破壊的変更
- **マイナー** (`vN.M.0`): 新規オプションフィールド、新規トップレベルプロパティ
- **パッチ** (`vN.M.P`): 明確化と修正のみ

### 10.2 前方互換性

- すべてのオブジェクトレベルで `additionalProperties: true` のため
  **未知のフィールドはラウンドトリップで保持**
- 古いパーサーが新しいファイルを読むと未知フィールドを単に無視
- 新しいパーサーが古いファイルを読むと欠落フィールドに既定値を使用

### 10.3 移行パス

| 移行元 | 移行先 | 機構 |
|------|----|----|
| v4.x | v5.0 | 手動スキーマ更新(変更が大きい) |
| v5.0.0 | v5.0.1 | 自動(追加のみ) |
| v5.0.x | v5.1+ | 自動(主に加算的) |
| v5.x | v6.0 | 移行ツール提供予定 (`mbp-migrate-v5-to-v6`) |

---

## 11. 規約

### 11.1 単位

- `metric`: 長さは mm、力は kN、面積荷重は kN/m²
- `imperial`: 長さは inch、力は kips、面積荷重は ksf

有効な単位系は `Global.UnitSystem` で宣言します。1 つのドキュメント内
の全数値フィールドは同一の単位系を使います。

### 11.2 座標系

- 右手系直交座標
- Z+ が上方向
- 平面ビューでは X が右、Y が上
- 北方向は `Global.North_Direction` で宣言(通常 Y+)

### 11.3 識別子

- `Type_ID`、`Load_ID`、`Material_ID`、`Combo_ID`、`Zone_ID`: それぞれの
  コレクション内で一意な短い英数文字列
- `Instance_ID`: UUID v4 (ハイフン込み 36 文字)。自動生成で IFC GlobalId 互換
- グリッドラベル: 通常 `X1`, `X2`, `Y1`, `Y2` など
- フロアラベル: `1F`, `2F`, `B1F`, `RF` など(自由形式の文字列)

### 11.4 命名スタイル

- JSON キーは複合語に **PascalCase + アンダースコア** を使用: `Type_ID`, `Layout_Column`, `Building_Metadata`
- 例外: トップレベルの `$schema`, `version`, `metadata` は小文字 (JSON 慣行)

### 11.5 オプション vs 必須

- ほとんどのフィールドは **適切な既定値を持つオプション**
- 例外(正しさのために必須):
  - カタログエントリの `Type_ID` / `Load_ID` / `Material_ID`
  - レイアウトエントリの `Floor`
  - `Grids[].Axis`, `Grids[].Label`
  - `Levels[].Name`

オプションフィールドでは、空文字、ゼロ値、空配列はいずれも有効です。

---

## 12. 用語集

| 用語 | 定義 |
|------|------------|
| **Area_Code** | グリッドで区切られたスラブ区画の識別子(例: `"X1Y1-X2Y2"`) |
| **AABB** | 軸並行バウンディングボックス。開口の重複検知に使用 |
| **BIM** | Building Information Modeling |
| **BYOK** | Bring Your Own Key (v5.2+ の AI 連携で使用) |
| **片持** | 片端のみで支持される部材 |
| **カタログ** | 構造部材のタイプ定義 |
| **CO2 係数** | 単位材料あたりのエンボディドカーボン係数 |
| **Division** | 小梁による分割本数 |
| **Floor** | 建物の階 |
| **GL** | Ground Level (`Global.Origin_Z` で使うが v5.0.1 では `Floor` 値としては使わない) |
| **Grid** | 通り芯(X 軸または Y 軸の基準線) |
| **IFC** | Industry Foundation Classes (buildingSMART) |
| **Instance_ID** | 個別部材インスタンスの UUID v4 |
| **レイアウト** | 建物におけるカタログ部材の配置 |
| **LOD** | Level of Development (BIMForum) |
| **Mark** | 図面凡例マーカー |
| **MBP** | MakeBuildingPro |
| **Member_Type** | `"S"` (鋼) / `"RC"` / `"SRC"` (合成) / `"W"` (木) |
| **PSet** | プロパティセット (IFC 概念) |
| **SpanEntry** | 小梁・孫梁のスパン単位データ |
| **布基礎** | 壁線に沿った連続フーチング (Strip Foundation) |
| **孫梁** | 親小梁のスパンを分割する梁 (Tertiary Beam) |
| **Type_ID** | カタログエントリの識別子(例: `"C1"`, `"G1"`) |

---

## 関連ドキュメント

- [`README.ja.md`](README.ja.md) — プロジェクト概要、クイックスタート
- [`schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json`](schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json) — 機械可読 JSON Schema
- [`python/README.md`](python/README.md) — Python リファレンスパーサー
- [`samples/`](samples/) — BuildingData サンプルファイル

## フィードバック

質問、訂正、提案は
[GitHub](https://github.com/dta-tutorials/makebuildingpro-schema) で
Issue または Discussion を開いてください。

---

**スキーマ仕様書 v5.0.1 — 終わり**
