"""Discord 채널에 텍스트 메시지 또는 파일 첨부 메시지를 전송한다."""

import argparse
import json
import sys
import urllib.request
import urllib.error
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from api_client import load_token, BASE_URL, USER_AGENT, SSL_CTX


def send_message(channel_id: str, message: str, token: str) -> None:
    headers = {
        "Authorization": f"Bot {token}",
        "User-Agent": USER_AGENT,
        "Content-Type": "application/json",
    }
    body = json.dumps({"content": message}).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}/channels/{channel_id}/messages",
        data=body,
        headers=headers,
        method="POST",
    )
    _handle_response(req)


def send_message_with_file(channel_id: str, message: str, file_path: Path, token: str) -> None:
    boundary = uuid.uuid4().hex
    payload_json = json.dumps({"content": message}).encode("utf-8")
    file_bytes = file_path.read_bytes()
    mime = _guess_mime(file_path)

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="payload_json"\r\n'
        f"Content-Type: application/json\r\n\r\n"
    ).encode() + payload_json + b"\r\n"

    body += (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="files[0]"; filename="{file_path.name}"\r\n'
        f"Content-Type: {mime}\r\n\r\n"
    ).encode() + file_bytes + f"\r\n--{boundary}--\r\n".encode()

    headers = {
        "Authorization": f"Bot {token}",
        "User-Agent": USER_AGENT,
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    }
    req = urllib.request.Request(
        f"{BASE_URL}/channels/{channel_id}/messages",
        data=body,
        headers=headers,
        method="POST",
    )
    _handle_response(req)


def _guess_mime(path: Path) -> str:
    ext = path.suffix.lower()
    return {
        ".pdf": "application/pdf",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".txt": "text/plain",
        ".zip": "application/zip",
    }.get(ext, "application/octet-stream")


def _handle_response(req: urllib.request.Request) -> None:
    try:
        with urllib.request.urlopen(req, context=SSL_CTX) as resp:
            result = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        raw = e.read().decode()
        try:
            err = json.loads(raw)
            msg = err.get("message", raw)
        except json.JSONDecodeError:
            msg = raw
        result = {"error": True, "code": e.code, "message": msg}

    if isinstance(result, dict) and result.get("error"):
        code = result["code"]
        msg = result["message"]
        print(f"✗ 전송 실패 (HTTP {code}): {msg}")
        if code == 401:
            print("  → Token이 잘못되었거나 만료되었습니다.")
        elif code == 403:
            print("  → Bot에 해당 채널 전송 권한이 없습니다.")
        elif code == 404:
            print("  → 채널 ID가 잘못되었습니다.")
        elif code == 429:
            print("  → Rate limit. 잠시 후 재시도하세요.")
        sys.exit(1)

    print(f"✓ 전송 성공")
    print(f"  메시지 ID: {result.get('id')}")
    print(f"  타임스탬프: {result.get('timestamp')}")


def main():
    parser = argparse.ArgumentParser(description="Discord 메시지 전송")
    parser.add_argument("--channel-id", required=True, help="대상 채널 ID")
    parser.add_argument("--message", default="", help="전송할 메시지 내용")
    parser.add_argument("--file", help="첨부할 파일 경로 (선택)")
    args = parser.parse_args()

    token = load_token()

    if args.file:
        file_path = Path(args.file)
        if not file_path.exists():
            print(f"✗ 파일을 찾을 수 없습니다: {file_path}")
            sys.exit(1)
        send_message_with_file(args.channel_id, args.message, file_path, token)
    else:
        if not args.message:
            print("✗ --message 또는 --file 중 하나는 필요합니다.")
            sys.exit(1)
        send_message(args.channel_id, args.message, token)


if __name__ == "__main__":
    main()
