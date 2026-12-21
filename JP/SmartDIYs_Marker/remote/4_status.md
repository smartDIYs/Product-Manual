# 状態と通知

この章では、`getStatus` で読み出せる状態と、SmartDIYs Marker から届く通知を説明します。

## 状態（getStatus）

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


## 通知の種類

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
| `reason` | 失敗した理由です。失敗のときだけ付きます。（[加工が失敗したときの理由](#加工が失敗したときの理由)） |
| `markCount` | 加工回数です。停止・失敗した加工は数えません。 |

- `mark` に `ok` が返ったときは、加工が成功しても失敗しても、`markFinished` が必ず 1 回届きます。加工の終わりは `markFinished` だけで判断できます。
- 停止・失敗した加工では、変数（カウンタなど）は進みません。
