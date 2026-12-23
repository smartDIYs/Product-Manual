---
puppeteer:
    format: 'A4'
    headerTemplate: '<div></div>'
    footerTemplate: '<div class="mmm" style="width:100%; text-align:center; font-size: 8pt;"> <span class="pageNumber"></span> </div>'
    displayHeaderFooter: true
---


<div style="height:100px"></div>

<div style="color:#003649; font-weight:bold;" align="center">
<span style="font-size:40pt;">SmartDIYs Marker</span><br>
<span style="font-size:28pt;">外部通信コマンド リファレンス</span>
</div>

<div style="height:100px"></div>
<div style="height:100px"></div>


<div align="center">

第 1 版（通信仕様 protocol 1）<br>
発行日 2026年○月○日<br>

</div>

<div style="height:10px"></div>

<div align="center">
<img src="../images/_smartdiys_logo.svg" width=20%>
</div>


<div style="page-break-before:always"></div>

<div class="toc">

<div style="font-size:24pt; font-weight:bold; padding-bottom:1rem;">
目次
</div>


<a class="toc-item" href="#1-はじめに">
	<span>1. はじめに</span>
	<span class="dots"></span>
	<span class="page-number">3</span>
</a>
<a class="toc-item toc-section-item" href="#11-本書について">
	<span>1.1 本書について</span>
	<span class="dots"></span>
	<span class="page-number">3</span>
</a>
<a class="toc-item toc-section-item" href="#12-接続の準備">
	<span>1.2 接続の準備</span>
	<span class="dots"></span>
	<span class="page-number">3</span>
</a>
<a class="toc-item" href="#2-通信の形式">
	<span>2. 通信の形式</span>
	<span class="dots"></span>
	<span class="page-number">5</span>
</a>
<a class="toc-item toc-section-item" href="#21-要求と応答">
	<span>2.1 要求と応答</span>
	<span class="dots"></span>
	<span class="page-number">5</span>
</a>
<a class="toc-item toc-section-item" href="#22-通知">
	<span>2.2 通知</span>
	<span class="dots"></span>
	<span class="page-number">5</span>
</a>
<a class="toc-item toc-section-item" href="#23-図形とレイヤーの指定">
	<span>2.3 図形とレイヤーの指定</span>
	<span class="dots"></span>
	<span class="page-number">5</span>
</a>
<a class="toc-item toc-section-item" href="#24-単位">
	<span>2.4 単位</span>
	<span class="dots"></span>
	<span class="page-number">7</span>
</a>
<a class="toc-item" href="#3-コマンド">
	<span>3. コマンド</span>
	<span class="dots"></span>
	<span class="page-number">8</span>
</a>
<a class="toc-item toc-section-item" href="#31-プロジェクトとファイル">
	<span>3.1 プロジェクトとファイル</span>
	<span class="dots"></span>
	<span class="page-number">8</span>
</a>
<a class="toc-item toc-section-item" href="#32-図形">
	<span>3.2 図形</span>
	<span class="dots"></span>
	<span class="page-number">9</span>
</a>
<a class="toc-item toc-section-item" href="#33-レイヤー">
	<span>3.3 レイヤー</span>
	<span class="dots"></span>
	<span class="page-number">12</span>
</a>
<a class="toc-item toc-section-item" href="#34-変数">
	<span>3.4 変数</span>
	<span class="dots"></span>
	<span class="page-number">13</span>
</a>
<a class="toc-item toc-section-item" href="#35-加工と状態">
	<span>3.5 加工と状態</span>
	<span class="dots"></span>
	<span class="page-number">13</span>
</a>
<a class="toc-item" href="#4-状態と通知">
	<span>4. 状態と通知</span>
	<span class="dots"></span>
	<span class="page-number">15</span>
</a>
<a class="toc-item toc-section-item" href="#41-状態getstatus">
	<span>4.1 状態（getStatus）</span>
	<span class="dots"></span>
	<span class="page-number">15</span>
</a>
<a class="toc-item toc-section-item" href="#42-通知の種類">
	<span>4.2 通知の種類</span>
	<span class="dots"></span>
	<span class="page-number">16</span>
</a>
<a class="toc-item" href="#5-エラー">
	<span>5. エラー</span>
	<span class="dots"></span>
	<span class="page-number">17</span>
</a>
<a class="toc-item toc-section-item" href="#51-エラーコード">
	<span>5.1 エラーコード</span>
	<span class="dots"></span>
	<span class="page-number">17</span>
</a>
<a class="toc-item toc-section-item" href="#52-加工が失敗したときの理由">
	<span>5.2 加工が失敗したときの理由</span>
	<span class="dots"></span>
	<span class="page-number">18</span>
</a>
<a class="toc-item" href="#6-プログラムの例">
	<span>6. プログラムの例</span>
	<span class="dots"></span>
	<span class="page-number">19</span>
</a>
<a class="toc-item toc-section-item" href="#61-python">
	<span>6.1 Python</span>
	<span class="dots"></span>
	<span class="page-number">19</span>
</a>


</div>

<div style="page-break-before:always"></div>

# 1. はじめに

この章では、本書の内容と、外部通信を使用する前の準備を説明します。

## 1.1 本書について

本書は、外部のソフトウェアや PLC から SmartDIYs Marker を操作する「外部通信」のコマンドの説明書です。外部通信を使用するプログラムを作成する方に向けて、通信の形式・コマンド・エラーを説明します。<br>
SmartDIYs Marker の画面の操作は、操作マニュアルをご確認ください。

外部通信では、次の操作を行えます。

- プロジェクトファイルを開く・保存する、SVG・DXF・AI・画像をインポートする
- テキスト・バーコードの文字を差し替える、図形を追加・変更・削除する
- レイヤーの値（出力・速度・周波数など）を変更する
- 変数（カウンタ・ファイルの行など）の値を変更する
- 加工・赤色ガイドを開始・停止する
- 接続の状態・加工回数・入力ポートの状態を確認する

<div class="subentry">対応する通信仕様</div>

本書は通信仕様 **protocol 1** に対応しています。<br>
通信仕様の番号は、コマンドや項目の名前・意味が変わり、作成したプログラムがそのままでは動かなくなる変更をしたときだけ上がります。コマンドや項目が増えるだけの変更では上がりません。<br>
接続したら最初に `getStatus` で `protocol` を確認し、想定と違う場合は処理を止めることをおすすめします。（[4.1 状態（getStatus）](#41-状態getstatus)）

<div class="subentry">本書の表記</div>

| 表記 | 意味 |
|-----|-----|
| `→` | 外部から SmartDIYs Marker へ送る行です。 |
| `←` | SmartDIYs Marker から受け取る行です。 |
| `mark` などの等幅の文字 | コマンド・項目・値の名前です。そのまま送ります。 |

通信の例は、読みやすくするために JSON の中に空白を入れていることがあります。空白は入れても入れなくてもかまいません。


## 1.2 接続の準備

外部通信は、初期状態では使用しない設定になっています。SmartDIYs Marker の画面で、通信方法を設定します。

<div class="img-float-left" style="page-break-inside:avoid">

<img src="../images/external_remote.png" width="380px"/>

1. メニューの「ツール」>「外部通信...」を選択します。
2. 「通信方法」で「TCP」または「シリアルポート」を選択します。
3. 通信の設定を入力し、「適用」をクリックします。

</div>

<div style="page-break-before:always"></div>

<div class="subentry">TCP</div>

| 項目 | 内容 |
|-----|-----|
| ポート | 待ち受けるポート番号です。初期値は 5020 です。 |
| 接続元 | 初期状態では、この PC からの接続だけを受け付けます。ほかの PC から接続する場合は「この PC からの接続のみ許可する」をオフにします。 |
| 同時接続 | 複数のプログラムから同時に接続できます。通知は、接続しているすべてのプログラムに送ります。 |

<div class="subentry">シリアルポート</div>

| 項目 | 内容 |
|-----|-----|
| ポート | 使用するポートです（Windows では COM3 など、macOS では cu.usbserial-〜 など）。一覧に無い場合は名前を入力します。 |
| ボーレート・パリティ・ストップビット | 相手の機器に合わせます。初期値は 115200・なし・1 です。 |
| データビット・フロー制御 | 8 ビット・なしで固定です。 |

TCP とシリアルポートは、どちらか一方だけを使用できます。コマンドと形式は同じです。文字コードは UTF-8 です。

<div class="subentry">接続の確認</div>

同じ画面の「状態」に、接続を受け付けているか（開けなかったときはその理由）が表示されます。「コンソール」には、送受信した行がそのまま表示されます。<br>
この画面は開いたままメイン画面を操作できるので、プログラムを作成する間は開いておくと便利です。

接続したら、`getStatus` を送って応答が返ることを確認します。

```
→ {"id": 1, "cmd": "getStatus"}
← {"id": 1, "ok": true, "result": {"version": "0.0.3", "protocol": 1, "device": "connected", ...}}
```

<div class="caution">

外部通信には認証がありません。「この PC からの接続のみ許可する」をオフにすると、同じネットワークから接続できるすべての機器が、加工の開始・プロジェクトの破棄・ファイルの読み込みや上書きを行えます。オフにする場合は、外部とつながっていないネットワークでご使用ください。

</div>

<div class="annotation">

- ほかの PC から接続するときは、SmartDIYs Marker を動かす PC のファイアウォールで、設定したポート番号の通信を許可してください。
- シリアルポートのケーブルが抜けると、ポートは閉じます。もう一度使用するには、「外部通信」の画面で「適用」をクリックするか、SmartDIYs Marker を起動し直してください。

</div>

<div style="page-break-before:always"></div>

# 2. 通信の形式

この章では、要求・応答・通知の形と、図形やレイヤーの指定方法、値の単位を説明します。

## 2.1 要求と応答

1 行に 1 つの JSON を送ります。行の終わりは LF です（CR LF も使えます）。空の行は読み飛ばします。1 行は 1 MB までです。

```
→ {"id": 1, "cmd": "setText", "params": {"target": "lot", "text": "B-2409-001"}}
← {"id": 1, "ok": true}
→ {"id": 2, "cmd": "getObject", "params": {"target": "nothing"}}
← {"id": 2, "ok": false, "error": {"code": "notFound", "message": "object not found"}}
```

| 種類 | 形 |
|-----|-----|
| 要求 | `{"id": 番号, "cmd": "コマンド名", "params": {...}}` |
| 成功 | `{"id": 番号, "ok": true, "result": {...}}`。返す値の無いコマンドは `result` が付きません。 |
| 失敗 | `{"id": 番号, "ok": false, "error": {"code": "エラーコード", "message": "説明"}}` |

<div class="subentry">要求の項目</div>

| 項目 | 内容 |
|-----|-----|
| `id` | 要求を見分けるための値です。数値でも文字列でもかまいません。応答にそのまま返ります。省略すると、応答にも付きません。 |
| `cmd` | コマンドの名前です。（[3. コマンド](#3-コマンド)） |
| `params` | コマンドのパラメータです。パラメータの無いコマンドでは省略できます。 |

要求に `id`・`cmd`・`params` 以外の項目があると `badRequest`、`params` にそのコマンドに無い項目があると `invalidParam` で断ります。項目名の打ち間違いを、そのまま受け付けないためです。

<div class="subentry">応答</div>

- 応答は、要求を受け取った順に返ります。
- 値を変更するコマンドの応答は、成功したことだけを返します。変更した後の値を確認するときは、`getObject`・`getStatus` などで読み出してください。
- 失敗したときは、`error` の `code` で理由を判断します。`message` は確認用の説明（英語）で、内容が変わることがあります。（[5.1 エラーコード](#51-エラーコード)）

<div class="annotation">

外部通信でプロジェクトや図形を変更すると、SmartDIYs Marker の画面の「元に戻す」の履歴は消えます。外部から行った変更を、画面の操作で誤って元に戻さないためです。

</div>


## 2.2 通知

`event` を持つ行は通知です。要求に対する応答ではなく、加工の開始・終了や状態の変化を SmartDIYs Marker から知らせます。

```
← {"event": "markFinished", "success": true, "cycleTimeSec": 1.82, "markCount": 41}
```

- 通知は、接続しているすべてのプログラムに送ります。シリアルポートでも同じ行で届きます。
- 要求が起こした通知（`mark` を送ったときの `markStarted` など）は、その要求の応答の後に届きます。
- ドアの開閉や画面から始めた加工など、ほかの理由による通知は、応答と応答の間に届くことがあります。

受け取った行は、`event` を持つかどうかで応答と分けて読んでください。応答と要求の対応は `id` で確認すると確実です。<br>
通知の種類と内容は、[4.2 通知の種類](#42-通知の種類) をご確認ください。


## 2.3 図形とレイヤーの指定

<div class="subentry">図形（target）</div>

図形は、オブジェクトリストの名前（文字列）か番号（`id`。数値）で指定します。

- 名前は、画面のオブジェクトリストで付けるか、図形を追加するコマンドの `name` で付けます。
- 同じ名前の図形が複数ある場合は、加工順で先頭の図形が対象になります。外部から操作する図形には、重ならない名前を付けてください。
- 名前は、グループの中の図形も探します。グループにしたラベルの中の文字も、`setText` で差し替えられます。
- 番号は、プロジェクトを開き直すと変わることがあります。決まった図形を指定するときは、名前を使用してください。

<div class="subentry">レイヤー（layer）</div>

レイヤーは、レイヤーの表の番号（0 から。画面の「0: Layer 0」の番号）か名前で指定します。省略すると 0 番のレイヤーになります。

- 同じ名前のレイヤーが複数ある場合は、番号の小さいレイヤーが対象になります。
- 画面でレイヤーを削除すると、後ろのレイヤーの番号が 1 つずつ詰まります。決まったレイヤーを指定するときは、名前を使用してください。

<div class="subentry">変数（name）</div>

変数は、画面の「変数」で付けた名前で指定します。

指定した図形・レイヤー・変数が無い場合は、`notFound` で断ります。

<div class="annotation">

生産で文字だけを差し替えて加工する場合は、あらかじめ画面でプロジェクトを作成して図形に名前を付けておき、外部からは「`openProject` → `setText` → `mark`」を繰り返すのが簡単です。

</div>


<div style="page-break-before:always"></div>

## 2.4 単位

| 値 | 単位 |
|-----|-----|
| 座標・寸法 | mm です。原点は加工エリアの中心で、+X が右、+Y が上です。 |
| 回転 | 度です。画面の「回転」と同じ値です。 |
| 時間 | 秒です（加工時間の `cycleTimeSec` など）。 |

返す値は、画面の表示と同じく小数 3 桁に丸めます。プロジェクトの中の値は丸めません。<br>
レイヤーの値（出力・速度・周波数など）の単位は、[3.3 レイヤー](#33-レイヤー) をご確認ください。

<div class="subentry">図形の位置の基準</div>

`x`・`y` は図形の基準点の位置です。基準点は図形の種類で違います。

| 図形 | 基準点 |
|-----|-----|
| 四角形・円・楕円・多角形・画像・バーコード | 中心 |
| 直線 | 2 つの端点の中点（`addLine` では端点で指定します） |
| テキスト | ベースライン上の、揃えの基準の位置（左揃えなら左端、中央揃えなら中央、右揃えなら右端） |
| 円弧テキスト | 円の中心 |

図形の見た目の範囲（外接矩形）は、`getObject` の `bounds` で確認できます。

<div style="page-break-before:always"></div>

# 3. コマンド

この章では、外部通信のコマンドを、パラメータと返す値とともに説明します。

パラメータの表の「必須」に ○ が付いた項目は、省略できません。そのほかの項目は省略でき、省略すると「省略時」の値になります。<br>
値を変更するコマンドの成功の応答は `{"id": 番号, "ok": true}` だけで、`result` は付きません。

<div class="annotation">

加工中・赤色ガイドの表示中は、プロジェクトや図形・レイヤー・変数を変更するコマンドを `busy` で断ります。SmartDIYs Marker の画面にダイアログが開いている間も同じです。読み出し（`listObjects`・`getObject`・`listLayers`・`listVariables`・`getStatus`）と `stop` は、いつでも受け付けます。

</div>


## 3.1 プロジェクトとファイル

<div style="page-break-inside:avoid">

### 3.1.1 newProject

新しいプロジェクトにします。開いていたプロジェクトに保存していない変更があっても、保存の確認はしません。<br>
パラメータはありません。

</div>

<div style="page-break-inside:avoid">

### 3.1.2 openProject

プロジェクトファイル（.smpj）を開きます。開いていたプロジェクトに保存していない変更があっても、保存の確認はしません。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `path` | ○ | 開くファイルのパスです。 |

| 返す値 | 内容 |
|-----|-----|
| `path` | 開いたファイルのパスです。 |
| `objectCount` | 図形の数です。 |

開けない場合は `ioError` を返します。

</div>

<div style="page-break-inside:avoid">

### 3.1.3 saveProject

プロジェクトファイルに保存します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `path` | | 保存先のパスです。拡張子は .smpj にします。省略すると、開いているファイルに上書きします。新しいプロジェクトでは省略できません。 |

| 返す値 | 内容 |
|-----|-----|
| `path` | 保存したファイルのパスです。 |

拡張子が .smpj でない場合は `invalidParam`、保存できない場合は `ioError` を返します。

</div>

<div style="page-break-inside:avoid">

### 3.1.4 importFile

SVG・DXF・AI・画像のファイルをインポートします。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `path` | ○ | | インポートするファイルのパスです。 |
| `x`・`y` | | 0 | インポートした図形の外接矩形の中心を置く位置です。 |

| 返す値 | 内容 |
|-----|-----|
| `id`・`name` | インポートした図形の番号と名前です。複数の図形はグループになります。 |

- 画像は 0 番のレイヤーになります。SVG・AI は色、DXF はレイヤー名でレイヤーを分けます（画面のインポートと同じです）。
- アートボードが複数ある AI ファイルは、1 枚目をインポートします。

ファイルが無い・読めない場合は `ioError` を返します。

</div>

## 3.2 図形

<div style="page-break-inside:avoid">

### 3.2.1 listObjects

すべての図形の情報を、加工順に返します。グループは 1 つの図形として返し、中の図形は返しません。<br>
パラメータはありません。

| 返す値 | 内容 |
|-----|-----|
| `objects` | 図形の情報の配列です。1 つ 1 つの形は `getObject` と同じです。 |

</div>

<div style="page-break-inside:avoid">

### 3.2.2 getObject

1 つの図形の情報を返します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `target` | ○ | 図形の名前か番号です。（[2.3 図形とレイヤーの指定](#23-図形とレイヤーの指定)） |

```
→ {"id": 3, "cmd": "getObject", "params": {"target": "lot"}}
← {"id": 3, "ok": true, "result": {"id": 12, "name": "lot", "type": "text", "layer": 0,
     "visible": true, "locked": false, "knockout": false,
     "x": 0, "y": 10, "width": 31.2, "height": 8, "rotation": 0,
     "bounds": {"x": -15.6, "y": 10, "width": 31.2, "height": 8},
     "text": "LOT-{serial}", "displayText": "LOT-0042"}}
```

| 返す値 | 内容 |
|-----|-----|
| `id`・`name` | 図形の番号と名前です。 |
| `type` | 図形の種類です。`text`（テキスト）・`barcode`（バーコード）・`rect`（四角形）・`ellipse`（円・楕円）・`line`（直線）・`polygon`（多角形）・`path`（パス）・`image`（画像）・`group`（グループ）・`point`（点）・`parameterTest`（パラメータテスト）のどれかです。 |
| `layer` | レイヤーの番号です。 |
| `visible`・`locked` | 表示しているか・ロックしているかです。 |
| `knockout` | 画面の「型抜き」をオンにしているかです。 |
| `x`・`y` | 基準点の位置です。（[2.4 単位](#24-単位)） |
| `width`・`height`・`rotation` | 画面の「W」「H」「回転」と同じ値です。 |
| `bounds` | 見た目の範囲（外接矩形）です。`x`・`y` は左下の角です。 |
| `text` | テキスト・バーコードの文字です。変数は `{serial}` のように書いたままです。 |
| `displayText` | 変数を今の値に置き換えた文字です。加工される文字です。 |
| `symbology` | バーコードの種類です（バーコードだけ）。 |
| `inverted` | 白黒を反転したバーコードのときだけ付き、`true` です。 |
| `array` | 配列を設定した図形だけに付きます。`rows`・`columns`（行と列の数）、`spacing`（`pitch`＝基準点の間隔・`gap`＝図形の間の空き）、`x`・`y`（その値 [mm]）です。 |

配列を設定した図形の `x`・`y`・`width`・`height`・`rotation` は 1 つ目の図形の値で、`bounds` は並んだ全体の範囲です。

</div>

<div style="page-break-inside:avoid">

### 3.2.3 addText

テキストを追加します。塗りつぶしをオンにして追加します（塗り方はレイヤーの設定です）。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `text` | ○ | | 文字です。`{serial}` のように書くと、変数の値に置き換わります。 |
| `x`・`y` | | 0 | 基準点の位置です。縦組みでは、1 行目の上端・行の中心です。 |
| `size` | | 10 | 文字の大きさ [mm] です。 |
| `font` | | Arial | フォントの名前です。 |
| `bold`・`italic` | | `false` | 太字・斜体にするかです。 |
| `vertical` | | `false` | 縦組みにするかです。 |
| `layer` | | 0 | レイヤーの番号か名前です。 |
| `name` | | 文字の先頭 24 文字 | 図形の名前です。外部から操作する場合は付けてください。 |

| 返す値 | 内容 |
|-----|-----|
| `id`・`name` | 追加した図形の番号と名前です。 |

</div>

<div style="page-break-inside:avoid">

### 3.2.4 addBarcode

バーコード・2 次元コードを追加します。塗りつぶしをオンにして追加します。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `text` | ○ | | コードにする文字です。変数も使えます。 |
| `symbology` | ○ | | 種類です。下の表の名前で指定します（大文字・小文字は区別しません）。 |
| `x`・`y` | | 0 | 中心の位置です。 |
| `module` | | 0.5 | モジュール（最も細いバー・1 マス）の幅 [mm] です。 |
| `height` | | 10 | バーの高さ [mm] です（1 次元のバーコードだけ）。 |
| `showText` | | `true` | バーの下に文字を付けるかです（1 次元のバーコードだけ）。 |
| `quietZone` | | `true` | 周りの余白（クワイエットゾーン）を含めるかです。 |
| `gs1` | | `false` | GS1 形式で入力するかです（例: `[01]04912345678904`）。 |
| `ecc` | | 1 | 誤り訂正のレベルです（0〜3。QR Code・Micro QR・PDF417・Aztec）。QR Code では 0〜3 が L・M・Q・H です。 |
| `version` | | 0 | 大きさの指定です。0 は文字が入る最小の大きさです。QR Code は型番 1〜40、Micro QR は 1〜4（M1〜M4）、DataMatrix は 1〜24 が 10 × 10〜144 × 144 の正方形です。 |
| `inverted` | | `false` | 白黒を反転するか（バーではなく地を加工するか）です。 |
| `invertedMarginX`・`invertedMarginY` | | 0 | 反転のとき、左右・上下に足す余白です（モジュールの幅の倍数。0〜100）。 |
| `layer` | | 0 | レイヤーの番号か名前です。 |
| `name` | | 種類の名前 | 図形の名前です。 |

| `symbology` | 種類 |
|-----|-----|
| `Code 128`・`Code 39`・`EAN-13`・`UPC-A`・`ITF-14`・`GS1-128` | 1 次元のバーコード |
| `QR Code`・`Micro QR`・`DataMatrix`・`PDF417`・`Aztec` | 2 次元コード |

| 返す値 | 内容 |
|-----|-----|
| `id`・`name` | 追加した図形の番号と名前です。 |

その種類で使えない文字や、指定した大きさに入りきらない文字の場合は、`invalidParam` を返します。

</div>

<div style="page-break-inside:avoid">

### 3.2.5 addRect・addEllipse

四角形・円（楕円）を追加します。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `width`・`height` | ○ | | 幅と高さ [mm] です。 |
| `x`・`y` | | 0 | 中心の位置です。 |
| `cornerRadius` | | 0 | 角の丸みの半径 [mm] です（`addRect` だけ）。 |
| `layer` | | 0 | レイヤーの番号か名前です。 |
| `name` | | `Rect`・`Ellipse` | 図形の名前です。 |

| 返す値 | 内容 |
|-----|-----|
| `id`・`name` | 追加した図形の番号と名前です。 |

</div>

<div style="page-break-inside:avoid">

### 3.2.6 addLine

直線を追加します。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `x1`・`y1` | ○ | | 始点の位置です。 |
| `x2`・`y2` | ○ | | 終点の位置です。始点と同じ位置にはできません。 |
| `layer` | | 0 | レイヤーの番号か名前です。 |
| `name` | | `Line` | 図形の名前です。 |

| 返す値 | 内容 |
|-----|-----|
| `id`・`name` | 追加した図形の番号と名前です。 |

</div>

<div style="page-break-inside:avoid">

### 3.2.7 setText

テキスト・バーコードの文字を差し替えます。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `target` | ○ | 図形の名前か番号です。グループの中の図形も指定できます。 |
| `text` | ○ | 新しい文字です。変数も使えます。 |

テキスト・バーコード以外の図形を指定した場合は `invalidParam` を返します。

```
→ {"id": 4, "cmd": "setText", "params": {"target": "lot", "text": "B-2409-001"}}
← {"id": 4, "ok": true}
```

</div>

<div style="page-break-inside:avoid">

### 3.2.8 setObject

図形の位置・大きさ・レイヤーなどを変更します。指定した項目だけを変更します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `target` | ○ | 図形の名前か番号です。 |
| `x`・`y` | | 基準点の位置です。 |
| `width`・`height` | | 画面の「W」「H」と同じ大きさ [mm] です。0 より大きく、10000 以下にします。 |
| `rotation` | | 画面の「回転」と同じ角度 [度] です。 |
| `layer` | | レイヤーの番号か名前です。 |
| `visible`・`locked` | | 表示するか・ロックするかです。 |
| `name` | | 図形の名前です。 |
| `knockout` | | 画面の「型抜き」をオンにするかです。オンにすると、塗りつぶしはオフになります。 |

「型抜き」をオンにできるのは、塗りつぶせる図形（テキスト・バーコード・四角形・円・多角形・閉じた線やパス）だけです。そのほかの図形では `invalidParam` を返します。

```
→ {"id": 5, "cmd": "setObject", "params": {"target": "qr", "x": 5, "rotation": 15, "layer": 1}}
← {"id": 5, "ok": true}
```

</div>

<div style="page-break-inside:avoid">

### 3.2.9 removeObjects・clearObjects

`removeObjects` は指定した図形を、`clearObjects` はすべての図形を削除します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `targets` | | 削除する図形の名前か番号の配列です（`removeObjects` だけ）。 |
| `target` | | 削除する図形を 1 つだけ指定するときに使います（`removeObjects` だけ）。 |

| 返す値 | 内容 |
|-----|-----|
| `removed` | 削除した図形の数です。 |

`targets` の中に 1 つでも見つからない図形があると、何も削除せずに `notFound` を返します。

</div>

## 3.3 レイヤー

<div style="page-break-inside:avoid">

### 3.3.1 listLayers

すべてのレイヤーの値を返します。パラメータはありません。

| 返す値 | 内容 |
|-----|-----|
| `layers` | レイヤーの配列です。1 つ 1 つの項目は下の表のとおりです。 |

| 項目 | 単位 | 内容 |
|-----|-----|-----|
| `index` | | レイヤーの番号です。 |
| `name` | | レイヤーの名前です。 |
| `color` | | レイヤーの色です（`#587499` の形）。 |
| `visible` | | 表示しているかです。 |
| `used` | | そのレイヤーを使っている図形があるかです。 |
| `power` | % | 出力です（0〜100）。 |
| `speed` | mm/s | マーキング速度です。 |
| `frequency` | kHz | 周波数です。 |
| `repeat` | 回 | 繰り返しです（1 以上）。 |
| `jumpSpeed` | mm/s | ジャンプ速度です。0 は加工機の初期値の速度です。 |
| `laserOnDelay` | µs | レーザーON遅延です。 |
| `laserOffDelay` | µs | レーザーOFF遅延です。 |
| `endDelay` | µs | 終点遅延です。 |
| `polygonDelay` | µs | コーナー遅延です。 |
| `jumpDelay` | µs | ジャンプ遅延です。 |
| `pulseWidth` | ns | パルス幅です。MOPA の加工機だけに付きます。 |
| `qPulseWidth` | µs | Q パルス幅です。UV の加工機だけに付きます。 |

`pulseWidth`（MOPA のパルス幅）と `qPulseWidth`（UV の Q パルス幅）は、意味も単位も違う別の項目です。使用している加工機に合うほうだけが付きます。

</div>

<div style="page-break-inside:avoid">

### 3.3.2 setLayer

レイヤーの値を変更します。指定した項目だけを変更します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `layer` | ○ | 変更するレイヤーの番号か名前です。 |
| `name`・`visible` | | レイヤーの名前・表示するかです。 |
| `power` ほか | | `listLayers` の表の `power` から `qPulseWidth` までの項目です。単位も同じです。 |

- `power` は 0〜100、`speed` と `frequency` は 0 より大きい値、`repeat` は 1 以上にします。そのほかの値は `invalidParam` で断ります。
- 加工機に合わないパルス幅の項目（UV の加工機への `pulseWidth` など）は `invalidParam` で断ります。
- 加工機で設定できる範囲の外の値は、`setLayer` では受け付けます。そのまま `mark` を送ると `outOfRange` で断ります。範囲内に収めて加工することはしません。

```
→ {"id": 6, "cmd": "setLayer", "params": {"layer": "深彫り", "power": 35, "speed": 800}}
← {"id": 6, "ok": true}
```

</div>

## 3.4 変数

<div style="page-break-inside:avoid">

### 3.4.1 listVariables

プロジェクトの変数の一覧を返します。パラメータはありません。

| 返す値 | 内容 |
|-----|-----|
| `variables` | 変数の配列です。1 つ 1 つの項目は下の表のとおりです。 |

| 項目 | 内容 |
|-----|-----|
| `name` | 変数の名前です。 |
| `type` | 変数の種類です。`counter`（カウンタ）・`datetime`（日付 / 時刻）・`keyboard`（キーボード）・`file`（テキストファイル）・`table`（CSV / Excel）・`serial`（シリアルポート）・`network`（ネットワーク）のどれかです。 |
| `value` | 今の値（テキストに入る文字）です。 |
| `counterValue` | カウンタの現在値です。 |
| `textValue` | キーボードなどで受け取った文字です。 |
| `line` | ファイルの変数で、次に使う行の番号です（見出しの行も 1 行と数えます）。 |
| `fields` | ファイルの変数で、その行の列の値です（`{"parts.品番": "A-001"}` の形）。 |
| `error` | ファイルの変数で、最後の行まで加工した・ファイルを読めないときに付きます。 |
| `warning` | Excel ファイルで、書式どおりに表示できないセルなどがあるときに付きます。加工は止めません。 |

</div>

<div style="page-break-inside:avoid">

### 3.4.2 setVariable

変数の値を変更します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `name` | ○ | 変数の名前です。 |
| `value` | ○ | 新しい値です。変数の種類で意味が違います（下の表）。 |

| 変数の種類 | `value` |
|-----|-----|
| カウンタ | 現在値（整数）です。繰り返しの回数は 0 に戻ります。 |
| テキストファイル・CSV / Excel | 次に使う行の番号（1 以上）です。Excel の行番号と同じです。 |
| キーボード・シリアルポート・ネットワーク | 文字です。 |
| 日付 / 時刻 | 変更できません（`invalidParam`）。 |

</div>

## 3.5 加工と状態

<div style="page-break-inside:avoid">

### 3.5.1 getStatus

接続の状態・加工回数・入力ポートの状態・開いているプロジェクトなどを返します。パラメータはありません。<br>
返す値は、[4.1 状態（getStatus）](#41-状態getstatus) をご確認ください。

</div>

<div style="page-break-inside:avoid">

### 3.5.2 connect・disconnect

加工機と接続・切断します。パラメータはありません。

- `connect` は、接続していないときだけ接続します。`mark`・`redLight` は接続していなければ自動で接続するので、送らなくてもかまいません。
- 加工中・赤色ガイドの表示中の `disconnect` は `busy` で断ります。先に `stop` を送ってください。

接続できない場合は、理由のエラーコードを返します。（[5.1 エラーコード](#51-エラーコード)）

</div>

<div style="page-break-inside:avoid">

### 3.5.3 mark

加工を開始します。開始できるとすぐに応答を返し、加工の終了は `markFinished` の通知で知らせます。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `variables` | | キーボード変数の値です。`{"変数の名前": "値"}` の形で、使用するキーボード変数をすべて渡します。 |

```
→ {"id": 7, "cmd": "mark", "params": {"variables": {"operator": "A-12"}}}
← {"id": 7, "ok": true}
← {"event": "statusChanged", "device": "marking"}
← {"event": "markStarted"}
← {"event": "statusChanged", "device": "connected"}
← {"event": "markFinished", "success": true, "cycleTimeSec": 1.82, "markCount": 42}
```

- `ok` が返ったときは、加工が成功しても失敗しても、`markFinished` が必ず 1 回届きます。
- 開始できない場合は、理由のエラーコード（`doorOpen`・`outOfRange` など）を返します。この場合 `markFinished` は届きません。
- 加工中の `mark` は `busy` で断ります。加工データの準備中（`mark` を受け取ってから応答を返すまで。写真を含むプロジェクトでは数秒かかる場合があります）も同じです。
- 赤色ガイドの表示中に送ると、赤色ガイドを消して加工します（画面の「スタート」と同じです）。

</div>

<div style="page-break-inside:avoid">

### 3.5.4 stop

加工・赤色ガイドを停止します。パラメータはありません。何も動いていないときも成功を返します。<br>
加工を停止した場合は、`markFinished`（`success` が `false`、`reason` が `stopped`）が届きます。

</div>

<div style="page-break-inside:avoid">

### 3.5.5 redLight

赤色ガイドを表示します。消すときは `stop` を送ります。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `mode` | | `frame` | `frame` は全体の外接矩形（画面の「範囲確認」）、`outline` は図形の輪郭（画面の「輪郭確認」）をなぞります。 |

赤色ガイドの表示中に送ると `busy` で断ります。種類を切り替えるときは、`stop` を送ってから送り直してください。

</div>

<div style="page-break-before:always"></div>

# 4. 状態と通知

この章では、`getStatus` で読み出せる状態と、SmartDIYs Marker から届く通知を説明します。

## 4.1 状態（getStatus）

```
→ {"id": 1, "cmd": "getStatus"}
← {"id": 1, "ok": true, "result": {"version": "0.0.3", "protocol": 1,
     "device": "connected", "markCount": 41, "markLimit": 0, "lastCycleTimeSec": 1.82,
     "machine": "1 号機", "model": "LM110F", "modelName": "LM110F",
     "inputs": {"doorOpen": false, "laserReady": null, "startInput": false, "redLightInput": null},
     "project": {"path": "C:/jobs/label.smpj", "modified": false, "objectCount": 3}}}
```

| 項目 | 内容 |
|-----|-----|
| `version` | SmartDIYs Marker の版です。 |
| `protocol` | 通信仕様の番号です。本書は 1 に対応しています。 |
| `device` | 加工機の状態です（下の表）。 |
| `markCount` | 加工回数です。最後まで加工した回数で、画面の「加工回数」と同じ値です。 |
| `markLimit` | 加工回数の上限です。0 は上限なしです。 |
| `lastCycleTimeSec` | 最後に成功した加工の時間 [秒] です。 |
| `machine` | 画面で選択している加工機の名前（登録したときに付けた名前）です。 |
| `model` | 加工機の機種を表す値です（`LM110F` など）。 |
| `modelName` | 機種の表示名です（`LM110C Q-Switch` など）。 |
| `inputs` | 加工機の入力ポートの状態です（下の表）。 |
| `project` | 開いているプロジェクトです。`path` はファイルのパス（保存していなければ空）、`modified` は保存していない変更があるか、`objectCount` は図形の数です。 |

<div class="annotation">

- 機種で処理を分ける場合は `model` を使用してください。`modelName` は画面に表示する名前で、変わることがあります。
- `markCount` が `markLimit` 以上の間は、`mark` を `countLimitReached` で断ります。加工回数と上限は、画面で変更します（外部通信では変更できません）。

</div>

<div class="subentry">device の値</div>

| 値 | 状態 |
|-----|-----|
| `disconnected` | 接続していません。 |
| `connecting` | 接続しています。 |
| `connected` | 接続して、待機しています。 |
| `marking` | 加工しています。 |
| `redLight` | 赤色ガイドを表示しています。 |
| `error` | エラーが起きています。 |

<div class="subentry">inputs の項目</div>

加工機の入力ポート（画面の「設定」>「機械設定...」の「ポート」）の状態です。

| 項目 | 内容 |
|-----|-----|
| `doorOpen` | ドアが開いているかです。開いている間は加工を開始せず、加工中に開くと加工を中断します。 |
| `laserReady` | レーザーの準備ができているかです。`false` の間は加工を開始しません。 |
| `startInput` | 加工開始の入力が入っているかです。 |
| `redLightInput` | 赤色ガイドの入力が入っているかです。 |

- 使用しない設定にした入力の項目は `null` です。
- `inputs` そのものが `null` のときは、入力を読めていません（接続していない・入力を 1 つも使用しない設定・接続した直後）。
- 入力は 0.1 秒ごとに読みます。変わったときは `statusChanged` で知らせます。


## 4.2 通知の種類

| 通知 | 送るとき | 項目 |
|-----|-----|-----|
| `statusChanged` | `device` か `inputs` が変わったとき | 変わった項目（`device`・`inputs`。両方のこともあります） |
| `markStarted` | 加工が始まったとき | なし |
| `markFinished` | 加工が終わったとき | `success`・`cycleTimeSec`（成功のとき）・`reason`（失敗のとき）・`markCount` |

画面の「スタート」・フットスイッチなどの入力から始めた加工でも、`markStarted`・`markFinished` を送ります。<br>
加工の進み具合の通知はありません。

<div class="subentry">statusChanged</div>

```
← {"event": "statusChanged", "device": "marking"}
← {"event": "statusChanged", "inputs": {"doorOpen": true, "laserReady": null, "startInput": false, "redLightInput": null}}
```

- 値の形は `getStatus` と同じです。`inputs` は、中の項目が 1 つ変わっても全体を送ります。
- `device` の変化は、接続・切断・赤色ガイドの表示と消去に加えて、加工の開始（`marking`）と終了（`connected`）でも届きます。

状態を追う場合は、接続したら `getStatus` を 1 回読み、その後は `statusChanged` の値で置き換えていけば、最新の状態になります。加工回数・プロジェクトなど、ほかの項目は `statusChanged` では届かないので、必要なときに `getStatus` で読んでください。

<div class="subentry">markFinished</div>

```
← {"event": "markFinished", "success": true, "cycleTimeSec": 1.82, "markCount": 42}
← {"event": "markFinished", "success": false, "reason": "doorOpen", "markCount": 42}
```

| 項目 | 内容 |
|-----|-----|
| `success` | 最後まで加工したかです。 |
| `cycleTimeSec` | 加工の時間 [秒] です。成功のときだけ付きます。 |
| `reason` | 失敗した理由です。失敗のときだけ付きます。（[5.2 加工が失敗したときの理由](#52-加工が失敗したときの理由)） |
| `markCount` | 加工回数です。停止・失敗した加工は数えません。 |

- `mark` に `ok` が返ったときは、加工が成功しても失敗しても、`markFinished` が必ず 1 回届きます。加工の終わりは `markFinished` だけで判断できます。
- 停止・失敗した加工では、変数（カウンタなど）は進みません。

<div style="page-break-before:always"></div>

# 5. エラー

この章では、要求が失敗したときのエラーコードと、加工が失敗したときの理由を説明します。

## 5.1 エラーコード

要求が失敗すると、応答の `error` にエラーコード（`code`）と説明（`message`）が入ります。

```
← {"id": 4, "ok": false, "error": {"code": "doorOpen", "message": "The door is open. Please close it."}}
```

<div class="subentry">要求の誤り</div>

| コード | 意味と対処 |
|-----|-----|
| `badRequest` | 行が JSON として読めない・`cmd` が無い・`params` がオブジェクトでないなど、要求の形が正しくありません。1 行が 1 MB を超えた場合も、このコードを返して接続を切ります。 |
| `unknownCommand` | コマンド名が正しくありません。 |
| `invalidParam` | パラメータの名前・型・値が正しくないか、必要なパラメータがありません。`message` に、どのパラメータかが入ります。 |
| `notFound` | 指定した図形・レイヤー・変数がありません。 |

<div class="subentry">受け付けられない状態</div>

| コード | 意味と対処 |
|-----|-----|
| `busy` | 加工中・赤色ガイドの表示中・画面にダイアログが開いている間などで、受け付けられません。加工の終了や `stop` の後、ダイアログを閉じた後に送り直してください。 |
| `ioError` | ファイルを開けない・保存できない・インポートできません。パスとファイルを確認してください。 |

<div class="subentry">加工を開始できない理由</div>

`connect`・`mark`・`redLight` で開始できなかった理由です。

| コード | 意味と対処 |
|-----|-----|
| `doorOpen` | ドアが開いています。閉じてから送り直してください。 |
| `laserNotReady` | レーザーの準備ができていません。 |
| `machineNotIdentified` | 接続した加工機が、登録したどの加工機とも一致しません。画面で識別情報を保存してください。 |
| `countLimitReached` | 加工回数が上限に達しています。画面で加工回数を戻すか、上限を変更してください。 |
| `missingVariable` | キーボード変数の値が足りません。`mark` の `variables` で、すべての値を渡してください。 |
| `variableError` | ファイルの変数が最後の行まで進んだか、ファイルを読めません。`setVariable` で行を戻すか、ファイルを確認してください。 |
| `nothingToMark` | 加工する図形がありません（図形が無い・すべて非表示）。 |
| `outOfRange` | レイヤーの値が加工機で設定できる範囲を超えているか、図形がレーザーの届く範囲の外にあります。外部通信では、範囲内に収めて加工するかを確認せず、加工を開始しません。 |
| `deviceError` | 加工機に接続できないなど、上のどれにも当たらない理由で開始できません。 |

<div class="annotation">

- エラーコードは今後増えることがあります。知らないコードは失敗として扱ってください。
- `message` は確認用の説明（英語）で、内容が変わることがあります。処理の分岐にはコードを使用してください。

</div>


<div style="page-break-before:always"></div>

## 5.2 加工が失敗したときの理由

加工が途中で終わったときは、`markFinished` の `success` が `false` になり、`reason` に理由が入ります。

```
← {"event": "markFinished", "success": false, "reason": "doorOpen", "markCount": 41}
```

| `reason` | 意味 |
|-----|-----|
| `stopped` | 停止しました（`stop`・画面の「停止」・Esc キー）。 |
| `doorOpen` | 加工中にドアが開きました。 |
| `disconnected` | USB ケーブルが抜けたか、加工機の電源が切れました。 |
| `deviceError` | 加工機との通信に失敗しました。 |

赤色ガイドの表示中に `mark` を送ると、赤色ガイドを消してから加工を開始します。その間にドアが開くなどして開始できなかった場合は、`markStarted` が届かずに `markFinished` が届き、`reason` には開始できなかった理由のエラーコード（`doorOpen`・`laserNotReady` など）が入ります。

<div class="caution">

`disconnected` のときは、SmartDIYs Marker が加工機と通信できなくなっただけで、加工機に送ったデータの加工が続いている場合があります。危険がある場合は、加工機の非常停止ボタンを押すか、電源を切ってください。

</div>

<div class="annotation">

`reason` は今後増えることがあります。知らない値は失敗として扱ってください。<br>
`stopped`（人が停止した）と `doorOpen`（ドアが開いた）を分けると、「ドアを閉じたら加工をやり直す」「人が停止したときはやり直さない」のように処理を分けられます。

</div>

<div style="page-break-before:always"></div>

# 6. プログラムの例

この章では、外部通信を使用するプログラムの例を説明します。

## 6.1 Python

ロット番号を差し替えながら、3 回加工する例です。Python 3 の標準ライブラリだけで動きます。

あらかじめ SmartDIYs Marker の画面でプロジェクトを作成し、ロット番号のテキストに「lot」という名前を付けて、`C:/jobs/label.smpj` に保存しておきます。外部通信は TCP（ポート 5020）に設定しておきます。（[1.2 接続の準備](#12-接続の準備)）

```python
import json
import socket


class MarkerError(Exception):
    """要求が失敗したときのエラー。code にエラーコードが入る。"""

    def __init__(self, code, message):
        super().__init__(f"{code}: {message}")
        self.code = code


class Marker:
    """SmartDIYs Marker の外部通信 (TCP) に接続する。"""

    def __init__(self, host="127.0.0.1", port=5020):
        self.sock = socket.create_connection((host, port))
        self.file = self.sock.makefile("rw", encoding="utf-8", newline="\n")
        self.next_id = 0
        self.events = []  # 応答を待つ間に届いた通知

    def read(self):
        line = self.file.readline()
        if not line:
            raise ConnectionError("接続が切れました")
        return json.loads(line)

    def call(self, cmd, **params):
        """コマンドを送り、応答の result を返す。失敗したら MarkerError。"""
        self.next_id += 1
        request = {"id": self.next_id, "cmd": cmd, "params": params}
        self.file.write(json.dumps(request, ensure_ascii=False) + "\n")
        self.file.flush()
        while True:
            message = self.read()
            if "event" in message:
                self.events.append(message)
            elif message.get("id") == self.next_id:
                if not message["ok"]:
                    error = message["error"]
                    raise MarkerError(error["code"], error["message"])
                return message.get("result", {})

    def wait_event(self, name):
        """name の通知が届くまで待ち、その通知を返す。"""
        while True:
            message = self.events.pop(0) if self.events else self.read()
            if message.get("event") == name:
                return message


marker = Marker()
status = marker.call("getStatus")
if status["protocol"] != 1:
    raise SystemExit(f"対応していない通信仕様です: {status['protocol']}")

marker.call("openProject", path="C:/jobs/label.smpj")
for lot in ["B-2409-001", "B-2409-002", "B-2409-003"]:
    marker.call("setText", target="lot", text=lot)
    marker.events.clear()  # 前に届いていた通知を、この加工の通知と取り違えない
    try:
        marker.call("mark")
    except MarkerError as error:
        print(lot, "加工を開始できません:", error.code)
        break
    result = marker.wait_event("markFinished")
    if result["success"]:
        print(lot, "完了", result["cycleTimeSec"], "秒")
    else:
        print(lot, "失敗:", result["reason"])
        break
```

<div class="subentry">プログラムの流れ</div>

1. 接続したら `getStatus` で通信仕様の番号を確認します。
2. `openProject` でプロジェクトを開きます。
3. ロット番号ごとに、`setText` で文字を差し替え、`mark` で加工を開始し、`markFinished` の通知を待ちます。
4. 開始できなかった（`mark` が失敗した）場合と、加工が失敗した（`success` が `false`）場合は、止めます。

<div class="subentry">変更する所</div>

| 箇所 | 内容 |
|-----|-----|
| `Marker()` | ほかの PC の SmartDIYs Marker に接続する場合は、`Marker("192.168.1.5", 5020)` のように IP アドレスとポート番号を渡します。 |
| `path=` | 開くプロジェクトファイルのパスです。Windows のパスは `/` で区切るか、`\\` と書きます。 |
| `target=` | 差し替えるテキストの名前です。 |

<div class="annotation">

- 応答を待つ間に届いた通知は `events` に溜め、`wait_event` で順に読みます。通知を読み捨てないので、`markFinished` を取りこぼしません。
- シリアルポートで使用する場合は、pyserial などのライブラリでポートを開き、同じ形の行を送受信します。

</div>

<div style="page-break-before:always"></div>

<h1>お問い合わせ</h1>

製品の使用方法や設定について、ご不明な点やご質問がありましたら、お気軽にお問い合わせください。<br/>

<div class="annotation">
お問い合わせフォーム: <a href="https://www.smartdiys.com/contact/support/">https://www.smartdiys.com/contact/support/</a><br/>
電話：050-5527-0894（平日 10:00 〜 12:00 / 13:00 〜 17:00）
</div>
<!--
<span style="color:#003649; font-weight:bold">本製品の最新マニュアルおよびサポート情報は、下記ページに随時掲載しています。あわせてご参照ください。</span>

https://www.smartdiys.com/support/product/lm100p/
<img src="../images/support_url_qrcode.png" style="margin-top:10px" width="140px"/>
-->