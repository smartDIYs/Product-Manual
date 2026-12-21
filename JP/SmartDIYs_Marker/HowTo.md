# マニュアル作成環境構築

本マニュアルの作成に必要なソフトウェア等をまとめます。
基本的にはVSCodeを使用して編集を行い、いくつかのプラグインやスクリプトにてPDFを作成します。

## フォルダの構成

冊子は 2 つあり、冊子ごとのフォルダに章の .md・`__indexes.json`・作られる `README.md` / `README.pdf` / `page_numbers.json` を置きます。

| フォルダ | 冊子 |
|-----|-----|
| `main/` | 本書 (操作マニュアル) |
| `remote/` | 別冊 (外部通信コマンド) |

スクリプト (`build.py`・`merge.py`・`page_fetch.py`・`tools/`)・見た目 (`.crossnote/`)・画像 (`images/`)・決まり (`STYLE.md`・`CHECKLIST.md`) は 2 冊で共有し、この `JP/SmartDIYs_Marker` の直下に置きます。
章の .md から画像は `../images/〜.png` で参照します。VSCode で開くのは `JP/SmartDIYs_Marker` です (MPE は開いたフォルダの `.crossnote` を読みます)。

## VSCodeプラグイン

### Markdown Preview Enhanced
https://shd101wyy.github.io/markdown-preview-enhanced/#/

mdファイルをPDFへ変換する方法として採用しています。VSコード上のプレビュー画面と出力PDFの一致度が高く、PDF出力も高速です。


## Pythonスクリプト

`merge.py`を実行すると、`__indexes.json`に記載された情報をもとに各セクションの記事を一つにまとめ、ヘッダ番号を更新したファイルを出力します。

ページ番号は`page_numbers.json`に定義されており、目次の作成に使用されます。`page_fetch.py`を実行すると`README.md`の目次内容と`README.pdf`を内容を利用して目次ページ番号を取得します。

## 1 回で PDF を作る (build.py)

`build.py` に冊子のフォルダを渡して実行すると、下の手順 (つなぐ → PDF → ページ番号 → つなぎ直し → PDF) を 1 回で行い、そのフォルダに `README.pdf` を作ります。
MPE の代わりに Google Chrome (無ければ Microsoft Edge) を画面なしで動かして PDF にします。見た目は MPE と同じ `.crossnote/style.less` を使います。

準備 (初回だけ):

```bash
cd JP/SmartDIYs_Marker
python3 -m venv .venv
.venv/bin/pip install pypdf markdown-it-py
```

PDF を作る:

```bash
cd JP/SmartDIYs_Marker
.venv/bin/python build.py main      # 本書 → main/README.pdf
.venv/bin/python build.py remote    # 別冊 → remote/README.pdf
```

- 目次のページ番号は PDF のしおりから取り、変わっていたときだけもう一度作ります (`page_numbers.json` も更新されます)。
- 行き先の無いリンクがあると、名前を表示します。
- `--html` を付けると `README.html` までで止まります (ブラウザで見た目を確かめる用)。
- Chrome が別の場所にあるときは、環境変数 `CHROME` に実行ファイルのパスを入れます。
- MPE とは Markdown を HTML にする部分が別なので、細かい見た目が MPE の PDF と少し違うことがあります。

## MPE で PDF を作る

具体的な更新手順は下記のとおりです。`merge.py` と `page_fetch.py` は、冊子のフォルダ (`main/` など) で実行します (例: `cd main && python ../merge.py`)。
1. `python merge.py`を実行
2. プラグインで`README.md`をPDFに変換
3. `python page_fetch.py`を実行
4. `python merge.py`を再実行
5. プラグインで`README.md`をPDFに再変換