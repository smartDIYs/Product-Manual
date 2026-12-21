# プログラムの例

この章では、外部通信を使用するプログラムの例を説明します。

## Python

ロット番号を差し替えながら、3 回加工する例です。Python 3 の標準ライブラリだけで動きます。

あらかじめ SmartDIYs Marker の画面でプロジェクトを作成し、ロット番号のテキストに「lot」という名前を付けて、`C:/jobs/label.smpj` に保存しておきます。外部通信は TCP（ポート 5020）に設定しておきます。（[接続の準備](#接続の準備)）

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
