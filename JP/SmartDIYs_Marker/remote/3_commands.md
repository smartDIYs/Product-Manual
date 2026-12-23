# コマンド

この章では、外部通信のコマンドを、パラメータと返す値とともに説明します。

パラメータの表の「必須」に ○ が付いた項目は、省略できません。そのほかの項目は省略でき、省略すると「省略時」の値になります。<br>
値を変更するコマンドの成功の応答は `{"id": 番号, "ok": true}` だけで、`result` は付きません。

<div class="annotation">

加工中・赤色ガイドの表示中は、プロジェクトや図形・レイヤー・変数を変更するコマンドを `busy` で断ります。SmartDIYs Marker の画面にダイアログが開いている間も同じです。読み出し（`listObjects`・`getObject`・`listLayers`・`listVariables`・`getStatus`）と `stop` は、いつでも受け付けます。

</div>


## プロジェクトとファイル

<div style="page-break-inside:avoid">

### newProject

新しいプロジェクトにします。開いていたプロジェクトに保存していない変更があっても、保存の確認はしません。<br>
パラメータはありません。

</div>

<div style="page-break-inside:avoid">

### openProject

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

### saveProject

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

### importFile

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

## 図形

<div style="page-break-inside:avoid">

### listObjects

すべての図形の情報を、加工順に返します。グループは 1 つの図形として返し、中の図形は返しません。<br>
パラメータはありません。

| 返す値 | 内容 |
|-----|-----|
| `objects` | 図形の情報の配列です。1 つ 1 つの形は `getObject` と同じです。 |

</div>

<div style="page-break-inside:avoid">

### getObject

1 つの図形の情報を返します。

| パラメータ | 必須 | 内容 |
|-----|-----|-----|
| `target` | ○ | 図形の名前か番号です。（[図形とレイヤーの指定](#図形とレイヤーの指定)） |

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
| `x`・`y` | 基準点の位置です。（[単位](#単位)） |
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

### addText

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

### addBarcode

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

### addRect・addEllipse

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

### addLine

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

### setText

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

### setObject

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

### removeObjects・clearObjects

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

## レイヤー

<div style="page-break-inside:avoid">

### listLayers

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

### setLayer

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

## 変数

<div style="page-break-inside:avoid">

### listVariables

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

### setVariable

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

## 加工と状態

<div style="page-break-inside:avoid">

### getStatus

接続の状態・加工回数・入力ポートの状態・開いているプロジェクトなどを返します。パラメータはありません。<br>
返す値は、[状態（getStatus）](#状態getstatus) をご確認ください。

</div>

<div style="page-break-inside:avoid">

### connect・disconnect

加工機と接続・切断します。パラメータはありません。

- `connect` は、接続していないときだけ接続します。`mark`・`redLight` は接続していなければ自動で接続するので、送らなくてもかまいません。
- 加工中・赤色ガイドの表示中の `disconnect` は `busy` で断ります。先に `stop` を送ってください。

接続できない場合は、理由のエラーコードを返します。（[エラーコード](#エラーコード)）

</div>

<div style="page-break-inside:avoid">

### mark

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

### stop

加工・赤色ガイドを停止します。パラメータはありません。何も動いていないときも成功を返します。<br>
加工を停止した場合は、`markFinished`（`success` が `false`、`reason` が `stopped`）が届きます。

</div>

<div style="page-break-inside:avoid">

### redLight

赤色ガイドを表示します。消すときは `stop` を送ります。

| パラメータ | 必須 | 省略時 | 内容 |
|-----|-----|-----|-----|
| `mode` | | `frame` | `frame` は全体の外接矩形（画面の「範囲確認」）、`outline` は図形の輪郭（画面の「輪郭確認」）をなぞります。 |

赤色ガイドの表示中に送ると `busy` で断ります。種類を切り替えるときは、`stop` を送ってから送り直してください。

</div>
