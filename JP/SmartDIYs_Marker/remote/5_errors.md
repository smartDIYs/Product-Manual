# エラー

この章では、要求が失敗したときのエラーコードと、加工が失敗したときの理由を説明します。

## エラーコード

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

## 加工が失敗したときの理由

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
