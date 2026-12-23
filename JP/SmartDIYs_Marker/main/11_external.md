# 外部制御

この章では、加工機の外部端子につないだスイッチやセンサー（[入出力ポート](#入出力ポート)）と、ほかのソフトウェアや PLC からのコマンド（[外部通信](#外部通信)）で、SmartDIYs Marker を操作する方法を説明します。


## 入出力ポート

<div class="img-float-left" style="page-break-inside:avoid">

<img src="../images/external_ports.png" width="330px"/>

メニューの「設定」>「機械設定...」で加工機を選択し、「ポート」タブで設定します。設定は加工機ごとです。<br>
使用する入力に、つないだ端子の番号を選択します。使用しない入力は「なし」にします。端子の番号は、加工機の取扱説明書でご確認ください。

</div>

<div class="subentry">入力</div>

| 入力 | 動作 |
|-----|-----|
| 加工開始 | 信号が入ると、「スタート」をクリックしたときと同じく加工を開始します（フットスイッチなど）。 |
| ドア | 信号が入っている間（ドアが開いている間）は、加工を開始しません（「スタート」に理由が表示されます）。加工中に信号が入ると、加工を中断します。ドアを閉じても、加工は再開しません。 |
| 赤色ガイド | 信号が入ると、赤色ガイドを表示します。 |
| レーザー準備完了 | 信号が入っていないときは、加工を開始しません。 |

| 項目 | 内容 |
|-----|-----|
| 有効レベル | 信号が「HIGH」と「LOW」のどちらのときに、入力が入ったとみなすかを選択します。 |
| パルスモード | オンにすると、信号が入ったときに 1 回だけ加工します。オフにすると、信号が入っている間、加工を繰り返します。 |
| 輪郭確認 | オンにすると、赤色ガイドの入力で輪郭確認（図形の輪郭）をします。オフにすると、範囲確認（全体を囲む四角）をします。 |

<div class="subentry">出力</div>

「加工完了」は、加工が終わったときに、右の欄で設定した時間だけ信号を出力します。<br>
「刻印」と「赤色ガイド」の出力は、加工機がレーザーと赤色ガイドを点灯するための端子です。製品ごとに決まっているため、変更できません。


<div style="page-break-before:always"></div>

## 外部通信

TCP（LAN）またはシリアルポートで、外部のソフトウェアや PLC から、文字の差し替え・加工の開始・状態の確認などを行えます。

<div class="img-float-left" style="page-break-inside:avoid">

<img src="../images/external_remote.png" width="380px"/>

1. メニューの「ツール」>「外部通信...」を選択します。
2. 「通信方法」で「TCP」または「シリアルポート」を選択します。
3. 通信の設定を入力し、「適用」をクリックします。

</div>

TCP のポート番号の初期値は 5020 です。ほかの PC から接続する場合は「この PC からの接続のみ許可する」をオフにします。シリアルポートは、ボーレート・パリティ・ストップビットを相手の機器に合わせます（初期値は 115200・なし・1。データビット 8・フロー制御なし）。

画面の「状態」には接続を受け付けているか（開けなかったときはその理由）、「コンソール」には送受信した内容が表示されます。

<div class="caution">

外部通信には認証がありません。「この PC からの接続のみ許可する」をオフにすると、同じネットワークからつながるすべての機器が、加工の開始やファイルの読み書きを行えます。オフにする場合は、外部とつながっていないネットワークでご使用ください。

</div>

<div class="annotation">

- TCP とシリアルポートは、どちらか一方だけを使用できます。コマンドと形式は同じです。
- 外部通信で図形を変更すると、それまでの「元に戻す」の履歴は消えます。
- ほかの PC から接続するときは、PC のファイアウォールで、設定したポート番号の通信を許可してください。

</div>


### 通信の形式

1 行に 1 つの JSON を、UTF-8 で送ります。行の終わりは LF（CR LF も使えます）です。

```
→ {"id": 1, "cmd": "setText", "params": {"target": "lot", "text": "B-2409-001"}}
← {"id": 1, "ok": true}
← {"event": "markFinished", "success": true, "cycleTimeSec": 1.82, "markCount": 41}
```

| 種類 | 形 |
|-----|-----|
| 要求 | `{"id": 番号, "cmd": "コマンド名", "params": {...}}`。`id` は任意で、応答にそのまま返ります。 |
| 成功 | `{"id": 番号, "ok": true, "result": {...}}`。返す値の無いコマンドは `result` が付きません。 |
| 失敗 | `{"id": 番号, "ok": false, "error": {"code": "エラーコード", "message": "説明"}}` |
| 通知 | `{"event": "通知の名前", ...}`。加工の開始・終了や、状態の変化を知らせます。 |

- 応答は、要求と同じ順に返ります。通知は応答の間に入ることがあるため、`event` を持つ行は応答と分けて読んでください。
- 知らない項目が入った要求は、`invalidParam` で断ります。
- 座標と寸法の単位は mm です。原点は加工エリアの中心で、+Y が上です。
- 図形は、オブジェクトリストの名前か番号（`id`）で指定します（`target`）。外部から操作する図形には、重ならない名前を付けておくと確実です。
- レイヤーは、レイヤーの表の番号（0 から）か名前で指定します（`layer`）。

<div class="annotation">

生産で文字だけを差し替えて加工する場合は、あらかじめ画面でプロジェクトを作って図形に名前を付けておき、外部からは「`openProject` → `setText` → `mark`」を繰り返すのが簡単です。

</div>


### コマンド一覧

<div class="subentry">プロジェクトと図形</div>

| コマンド | 主なパラメータ | 内容 |
|-----|-----|-----|
| `newProject` | — | 新しいプロジェクトにします（保存の確認はしません）。 |
| `openProject` | `path` | プロジェクトファイルを開きます（保存の確認はしません）。 |
| `saveProject` | `path` | プロジェクトファイル（.smpj）に保存します。 |
| `importFile` | `path`, `x`, `y` | SVG・DXF・AI・画像をインポートします。 |
| `listObjects` / `getObject` | `target` | 図形の一覧・1 つの図形の情報を返します。 |
| `addText` | `text`, `x`, `y`, `size`, `font`, `layer`, `name` など | テキストを追加します。 |
| `addBarcode` | `text`, `symbology`, `x`, `y`, `module`, `layer`, `name` など | バーコード・2 次元コードを追加します。 |
| `addRect` / `addEllipse` / `addLine` | 大きさ・位置, `layer`, `name` | 四角形・円・直線を追加します。 |
| `setText` | `target`, `text` | テキスト・バーコードの文字を差し替えます。 |
| `setObject` | `target`, `x`, `y`, `width`, `height`, `rotation`, `layer`, `visible` など | 図形の位置・大きさ・レイヤーなどを変更します。 |
| `removeObjects` / `clearObjects` | `targets` | 指定した図形・すべての図形を削除します。 |
| `listLayers` / `setLayer` | `layer`, `power`, `speed`, `frequency`, `repeat` など | レイヤーの値を返す・変更します。 |
| `listVariables` / `setVariable` | `name`, `value` | 変数の一覧を返す・カウンタの値やファイルの行などを変更します。 |

<div style="page-break-before:always"></div>

<div class="subentry">加工と状態</div>

| コマンド | 主なパラメータ | 内容 |
|-----|-----|-----|
| `getStatus` | — | 接続の状態・加工回数・入力の状態・開いているプロジェクトなどを返します。 |
| `connect` / `disconnect` | — | 加工機と接続・切断します。 |
| `mark` | `variables` | 加工を開始します。キーボード入力の変数があれば、その値を渡します。開始できるとすぐに応答し、終了は `markFinished` で知らせます。 |
| `redLight` | `mode`（`frame` / `outline`） | 赤色ガイドを表示します。 |
| `stop` | — | 加工・赤色ガイドを停止します。 |

<div class="subentry">通知</div>

| 通知 | 内容 |
|-----|-----|
| `statusChanged` | 接続の状態（`device`）か入力の状態（`inputs`）が変わったときに送ります。 |
| `markStarted` | 加工が始まったときに送ります。画面やフットスイッチから始めた加工でも送ります。 |
| `markFinished` | 加工が終わったときに送ります。成功なら加工時間、失敗なら理由（`reason`）が付きます。 |

`mark` が成功したときは、加工が成功しても失敗しても、`markFinished` が必ず 1 回届きます。

加工が失敗したときの `reason` は次のとおりです。

| `reason` | 意味 |
|-----|-----|
| `stopped` | 停止しました（`stop`・画面の「停止」・Esc キー）。 |
| `doorOpen` | 加工中にドアが開きました。 |
| `disconnected` | USB ケーブルが抜けたか、加工機の電源が切れました。 |
| `deviceError` | 加工機との通信に失敗しました。 |

`mark` を受け付けた後に加工を開始できなかった場合は、`markStarted` が届かずに `markFinished` が届き、`reason` には開始できなかった理由のエラーコード（`doorOpen`・`laserNotReady` など）が入ります。`reason` は今後増えることがあります。知らない値は失敗として扱ってください。

<div class="annotation">

パラメータと返す値の詳しい内容は、別冊の「SmartDIYs Marker 外部通信コマンド リファレンス」をご確認ください。

</div>


<div style="page-break-before:always"></div>

### エラーコード

| コード | 意味 |
|-----|-----|
| `badRequest` | 行が JSON として読めないなど、要求の形が正しくありません。 |
| `unknownCommand` | コマンド名が正しくありません。 |
| `invalidParam` | パラメータの名前・型・値が正しくないか、必要なパラメータがありません。 |
| `notFound` | 指定した図形・レイヤー・変数がありません。 |
| `busy` | 加工中・赤色ガイドの表示中などで、受け付けられません。 |
| `ioError` | ファイルを開けない・保存できません。 |
| `deviceError` | 加工機に接続できないなど、下のどれにも当たらない理由で加工できません。 |
| `doorOpen` | ドアが開いています。 |
| `laserNotReady` | レーザーの準備ができていません。 |
| `machineNotIdentified` | 接続した加工機が、登録したどの加工機とも一致しません。画面で識別情報を登録してください。 |
| `countLimitReached` | 加工回数が上限に達しています。 |
| `missingVariable` | キーボード入力の変数の値が足りません。 |
| `variableError` | ファイルの変数が最後の行まで進んだか、ファイルを読めません。 |
| `nothingToMark` | 加工する図形がありません。 |
| `outOfRange` | レイヤーの値や図形の位置が、加工機の範囲を超えています。外部通信では、範囲内に収めて加工するかを確認せず、加工を開始しません。 |

エラーコードは今後増えることがあります。知らないコードは失敗として扱ってください。`message` は確認用の説明（英語）で、内容が変わることがあります。処理の分岐にはコードを使ってください。

<div class="subentry">通信の例</div>

```
→ {"id":1,"cmd":"openProject","params":{"path":"C:/jobs/label.smpj"}}
← {"id":1,"ok":true,"result":{"path":"C:/jobs/label.smpj","objectCount":3}}
→ {"id":2,"cmd":"setText","params":{"target":"lot","text":"B-2409-001"}}
← {"id":2,"ok":true}
→ {"id":3,"cmd":"mark"}
← {"id":3,"ok":true}
← {"event":"statusChanged","device":"marking"}
← {"event":"markStarted"}
← {"event":"statusChanged","device":"connected"}
← {"event":"markFinished","success":true,"cycleTimeSec":1.82,"markCount":42}
→ {"id":4,"cmd":"mark"}
← {"id":4,"ok":false,"error":{"code":"doorOpen","message":"The door is open. Please close it."}}
```
