# 🐟 シャケハラスメント（shake-harassment）

> [!NOTE]
> 本アプリはファンメイドのジョークアプリであり、作品の版元や出演者・製作者・その他関係者とは一切関係ありません。

**クリスマスにはシャケを食え！**

クリスマスにチキンを食べようとしているそこのあなた。
ノーモアチキン！
シャケハラスメントは、Webカメラの映像からチキンを検出し、その上にシャケの切り身を表示するアプリです。

### 注意
本アプリは、LT大会「[にんにんLT](https://connpass.com/event/414936/)」でのデモ用に開発したジョークアプリです。  
食品の異物混入など、精度を要する本番環境での利用は想定しておりません。予めご認識ください。  

## できること

- Webカメラの映像から唐揚げなどのチキンをリアルタイムに検出
- 検出したチキンの上にシャケの切り身の透過PNGを合成
- シャケの下に以下のセリフをランダムに表示
    - 「クリスマスにはシャケを食え！」
    - 「ノーモアチキン！」
- 一時的に検出に失敗しても、しばらくはシャケとセリフの表示を保持

## 仕組み

```mermaid
flowchart TD
    A[Webカメラの映像を取得] --> B[YOLO-Worldでチキンを検出]
    B --> C[検出座標と表示保持時間を管理]
    C --> D[OpenCVとNumPyでシャケ画像を合成]
    D --> E[Pillowで日本語のセリフを描画]
    E --> F[画面に表示]
```

YOLO-Worldのゼロショット物体検出を利用し、独自に学習データを用意することなく、テキストで指定した対象を検出しています。

## 使用技術

| 技術 | 用途 |
| --- | --- |
| Python | アプリケーションの実装 |
| Ultralytics YOLO-World | テキストで指定したチキンの物体検出 |
| PyTorch / CLIP | モデルの推論・テキストの特徴量の取得 |
| OpenCV | Webカメラの映像取得・画像処理・画面表示 |
| NumPy | 画像データの処理 |
| Pillow | 日本語テキストの描画 |
| mise | Python・uvのバージョン管理（推奨） |
| Homebrew | Python・uvのインストール（代替手順） |
| uv | Pythonの依存関係・仮想環境の管理 |

## 動作確認環境

- macOS（Apple Silicon）
- Python 3.14.11
- uv 0.13.17
- Ultralytics 8.4.247
- PyTorch 2.16.0
- OpenCV 5.1.0
- Pillow 13.0.0

現時点では、ローカルのMacBookでのデモを想定しています。推論にはCPUを使用しています。

## 実行方法

> [!IMPORTANT]
> 本プロジェクトは現在、LTでのデモを目的とした開発段階のアプリケーションです。
>
> CLIPのビルド済みwheelは本リポジトリに同梱していません。
> そのため、現時点ではクローン直後の状態で
> `uv sync --locked` を実行しても環境構築は完了しません。
>
> CLIPのビルド手順およびセットアップスクリプトは今後追加予定です。

### 1. 実行環境を用意する

miseまたはHomebrewのいずれかの方法で、Pythonとuvを用意します。

#### miseを使用する場合（推奨・動作確認環境）

miseで以下のバージョンを用意します。

```bash
mise install python@3.14.11 uv@0.13.17
```

プロジェクト側で上記のバージョンを有効にした状態で、ロックファイルに基づいて依存関係を同期します。

```bash
mise exec -- uv sync --locked
```

#### Homebrewを使用する場合

Homebrewがインストールされていることを前提とします。まず、インストール対象のバージョンを確認します。

```bash
brew info python@3.14 uv
```

Python 3.14系とuvをインストールします。

```bash
brew install python@3.14 uv
```

インストールされたバージョンを確認します。

```bash
"$(brew --prefix python@3.14)/bin/python3.14" --version
uv --version
```

HomebrewでインストールしたPythonを明示的に指定し、ロックファイルに基づいて依存関係を同期します。

```bash
uv sync --locked --python "$(brew --prefix python@3.14)/bin/python3.14"
```

> [!IMPORTANT]
> Homebrewの通常のインストール手順では、Pythonのパッチバージョンやuvのバージョンを固定していないため、動作確認環境と一致するとは限りません。厳密にツールのバージョンを再現したい場合はmiseを推奨します。Homebrewで導入するバージョンは事前に確認してください。

参考：[Homebrew Formulae: python@3.14](https://formulae.brew.sh/formula/python@3.14)、[Homebrew Formulae: uv](https://formulae.brew.sh/formula/uv)

> [!NOTE]
> 作者の手元環境では、Homebrewでの動作確認は未実施です。新規環境でのセットアップ手順は検証中です。CLIPの取得・ビルドに必要な追加手順が発生する場合があります。

### 2. モデルと画像を準備する

以下のパスにファイルを用意してください。

| パス | 内容 |
| --- | --- |
| `models/yolov8s-world.pt` | YOLO-Worldのモデル |
| `assets/salmon.png` | 背景が透過されたシャケの切り身のPNG画像 |

初回実行時には、CLIPのモデルファイルなどの取得にネットワーク接続が必要になる場合があります。

また、日本語のセリフの表示にはmacOSの以下のフォントを利用しています。別の環境で実行する場合は、`caption.py` のフォントパスを変更してください。

```text
/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc
```

### 3. アプリを起動する

#### miseを使用する場合

```bash
mise exec -- uv run --locked camera_demo.py
```

#### Homebrewを使用する場合

```bash
uv run --locked --python "$(brew --prefix python@3.14)/bin/python3.14" camera_demo.py
```

Webカメラにチキン（またはチキンの画像）を映してください。

シャケが表示されれば成功です。

アプリを終了するには、映像のウィンドウを選択した状態で `q` キーを押してください。

## 主なファイル

| ファイル | 内容 |
| --- | --- |
| `main.py` | 静止画像を使ったチキン検出の検証 |
| `camera_demo.py` | Webカメラを利用したデモ |
| `overlay.py` | シャケ画像の合成処理 |
| `caption.py` | 日本語のセリフ描画処理 |
| `pyproject.toml` | プロジェクト・依存関係の設定 |
| `uv.lock` | 依存関係のロックファイル |

## セキュリティへの取り組み

ネタアプリでも、依存関係の管理は真面目に。

- Pythonとuvのバージョンを指定
- uvのロックファイルを使って依存関係を管理
- Ultralyticsの自動依存関係インストールを無効化して開発
- Gitリポジトリから取得するCLIPのコミット差分の確認
- 依存関係の脆弱性監査

依存関係の確認・監査には以下のコマンドを使用しました（miseの場合）。

```bash
mise exec -- uv tree --locked
mise exec -- uv audit --frozen
```

Homebrewの場合は、以下のコマンドで確認できます。

```bash
uv tree --locked
uv audit --frozen
```

開発時の監査では、Pillow 13.0.0 に関する既知の脆弱性（[CVE-2026-137940](https://nvd.nist.gov/vuln/detail/CVE-2026-137940)）が報告されました。

当時の監査結果では修正版がなく、ローカルでのLTデモという利用範囲を踏まえて開発を継続しています。脆弱性が存在しないことや、第三者の環境での安全性を保証するものではありません。

## 注意事項

- チキンの検出精度は、映像や照明、対象物の種類などに左右されます。
- 唐揚げで動作を確認していますが、すべてのチキン料理を検出できるわけではありません。
- 複数のチキンを検出した場合、シャケやセリフが重なることがあります。
- 本アプリはLTのネタとして開発したものであり、実際の食事における選択は個人の自由です。ハラスメントダメ、ゼッタイ。


チキンもシャケも、おいしく食べましょう。🐟🍗  

## 使用画像について

以下の画像素材はChatGPTの画像生成機能を使用して作成しています。

- `assets/salmon.png`：チキンに重ねて表示するシャケ画像
- `samples/karaage1.jpg`：物体検出の動作確認用サンプル画像
  
## ライセンス

本プロジェクトは GNU Affero General Public License v3.0（AGPL-3.0）のもとで公開しています。

詳細は [LICENSE](LICENSE) を参照してください。

本プロジェクトでは、AGPL-3.0で公開されている
Ultralytics YOLO-WorldおよびUltralytics版CLIPを使用しています。
