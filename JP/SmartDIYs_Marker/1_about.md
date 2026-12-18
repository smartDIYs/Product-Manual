# 概要

## はじめに

本書は、SmartDIYs のレーザーマーカーで刻印データを作成し、加工を行うためのソフトウェア「SmartDIYs Marker」の操作マニュアルです。<br>
ご利用前に、本書と加工機本体の製品マニュアルを必ずお読みください。

<div class="annotation" style="font-size:0.85em; padding: 5px 10px">

**加工機の製品マニュアル**

LM110F / LM110M（扉前開きタイプ）<br>
<span style="padding-left:1em">https://www.smartdiys.com/assets/pdf/fiber-laser-marking-machine-lm110f-lm110m-manual.pdf</span><br>
LM110F / LM110M（扉持ち上げタイプ）<br>
<span style="padding-left:1em">https://www.smartdiys.com/assets/pdf/LM110F-LM110M_Manual.pdf</span><br>
LM110C<br>
<span style="padding-left:1em">https://www.smartdiys.com/assets/pdf/fiber-laser-marking-machine-lm110c-manual.pdf</span><br>
LM140R<br>
<span style="padding-left:1em">https://www.smartdiys.com/assets/pdf/co2-laser-marking-machine-lm140r-manual.pdf</span><br>
LM110U<br>
<span style="padding-left:1em">https://www.smartdiys.com/assets/pdf/uv-laser-marking-machine-lm110u-jpt-manual.pdf</span>


</div>


## SmartDIYs Marker の特徴

SmartDIYs Marker は、刻印データの作成から加工までを 1 つの画面で行えるソフトウェアです。主な機能は次のとおりです。

- 図形・テキスト・バーコード / 2 次元コードの作成と、SVG・DXF・AI・画像のインポート
- 写真やロゴなどの画像の刻印
- シリアル番号・日付・ファイルの値を加工ごとに切り替える可変テキスト
- レイヤーごとの加工パラメータの設定と、パラメータテストでの条件出し
- 赤色ガイドでの位置合わせ
- 回転軸を使った加工、レンズ補正
- 入出力ポート・TCP 通信・シリアル通信による外部機器との連携


<div style="page-break-before:always"></div>


## 安全上のご注意

ご使用前に、本書を最後までお読みいただき、各機能を十分に理解したうえで操作してください。<br>
加工機の取り扱いに関する注意事項は、加工機の製品マニュアルに従ってください。

<div class="subheading">レーザーの照射に関する注意事項</div>

1. 次の操作を行うと、加工機からレーザーが照射されます。操作の前に、加工機の扉が閉まっていること、加工エリアに人の手や不要な物が無いことを必ず確認してください。
   - 「スタート」ボタンをクリックする、または F5 キーを押す
   - 加工機の入出力ポートに接続したスタートスイッチ（フットスイッチなど）を押す
   - 外部のソフトウェアから、TCP 通信・シリアル通信で加工の開始を指示する
   - 「レンズ補正」の画面で「刻印」「確認パターンを刻印」ボタンをクリックする

1. 加工中に危険を感じた場合は、直ちに「停止」ボタン（Esc キー）をクリックしてください。停止しない場合や緊急の場合は、加工機の非常停止スイッチを押すか、加工機の電源を切ってください。

1. 加工中に USB ケーブルが抜けるなどして接続が切れた場合でも、加工機に送信済みのデータの加工は続く場合があります。その場合は、加工機の非常停止スイッチを押すか、加工機の電源を切ってください。

1. 赤色ガイドの光を直接覗き込まないでください。

<div class="subheading">加工に関する注意事項</div>

1. 加工パラメータや素材によっては、素材から炎や煙が出る場合があります。加工中は加工機から離れないでください。

1. 初めて加工する素材では、出力を低めに設定して試し加工を行ってください。

1. 加工を始める前に、選択している加工機とレンズが、接続している加工機と合っていることを確認してください。補正ファイルや出力の設定が異なると、意図しない位置や強さで加工される場合があります。

<div class="subheading">外部通信に関する注意事項</div>

1. 外部通信（TCP 通信）を有効にすると、ネットワーク上の他のパソコンから加工を開始できるようになります。他のパソコンからの接続を許可する場合は、信頼できるネットワークでのみ使用してください。


<div style="page-break-before:always"></div>


## 動作環境

| 項目 | 内容 |
|:---:|-----|
| OS | macOS 12 以降（Intel / Apple Silicon）<br>Windows 11（64 ビット） |
| 接続 | USB ポート 1 つ（加工機との接続に使用します） |
| 画面 | 1280 × 800 ピクセル以上を推奨します。 |

<div class="annotation">

Windows では、初回のみ加工機の USB ドライバの設定が必要です。詳細は [アプリのインストール](#アプリのインストール) をご確認ください。

</div>


## 対応する加工機

| 種類 | 製品 |
|:---:|-----|
| ファイバーレーザー | LM110F / LM110C Q-Switch |
| ファイバーレーザー（MOPA） | LM110M / LM110C MOPA / LM110C MOPA 100W |
| UV レーザー | LM110U |
| CO2 レーザー | LM140R |


## 対応するファイル

| 種類 | 形式 |
|:---:|-----|
| プロジェクト | SmartDIYs Marker プロジェクト（.smpj） |
| ベクターデータ | SVG（.svg）/ DXF（.dxf）/ Adobe Illustrator（.ai） |
| 画像 | PNG / JPEG / BMP / GIF / TIFF / WebP |
| 可変テキストのデータ | テキスト（.txt）/ CSV（.csv）/ Excel（.xlsx） |
| 補正ファイル | .cor |
| 設定のバックアップ | SmartDIYs Marker 設定ファイル（.sdmsettings） |


<div style="page-break-before:always"></div>


## 免責事項について

本ソフトウェアの使用を理由とする破損・ケガ・事故・火災につきましては、いかなる責任も負いかねますのであらかじめご了承ください。<br>
また、当社は以下に記載する損害に関して、一切責任を負いません。

- 本ソフトウェアの使用、または使用できなかったことから生ずる付随的な損害
- 本書に記載の「安全上のご注意」を守らないことにより生じた損害
- 当社が関与しない機器やソフトウェアとの組み合わせが原因で生ずる損害
- 加工データや設定の消失による損害（大切なデータは定期的にバックアップしてください）


## 商標・ライセンスについて

- QR コードは株式会社デンソーウェーブの登録商標です。
- Adobe Illustrator は Adobe Inc. の商標です。
- macOS は Apple Inc. の商標です。Windows は Microsoft Corporation の商標です。
- その他、本書に記載の会社名・製品名は、各社の商標または登録商標です。

本ソフトウェアはオープンソースソフトウェアを使用しています。各ソフトウェアのライセンスは、メニューの「ヘルプ」>「SmartDIYs Marker について」（macOS では「SmartDIYs Marker」メニュー）を選択し、表示された画面の「ライセンス...」をクリックするとご確認いただけます。
