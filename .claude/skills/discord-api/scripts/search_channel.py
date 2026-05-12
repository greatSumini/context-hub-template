"""Discord 서버의 채널을 검색하고 캐싱한다."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from api_client import api_request, load_token, DATA_DIR

CHANNELS_FILE = DATA_DIR / "channels.json"


def load_channels_cache() -> list:
    if not CHANNELS_FILE.exists():
        return []
    try:
        return json.loads(CHANNELS_FILE.read_text())
    except (json.JSONDecodeError, Exception):
        return []


def save_channels_cache(channels: list) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    CHANNELS_FILE.write_text(json.dumps(channels, ensure_ascii=False, indent=2))


def add_to_cache(name: str, channel_id: str) -> None:
    channels = load_channels_cache()
    if any(c["id"] == channel_id for c in channels):
        return
    channels.append({"name": name, "id": channel_id})
    save_channels_cache(channels)


def list_guilds(token: str) -> None:
    result = api_request("/users/@me/guilds", token)
    if isinstance(result, dict) and result.get("error"):
        print(f"✗ API 오류 (HTTP {result['code']}): {result['message']}")
        sys.exit(1)
    if not result:
        print("봇이 속한 서버가 없습니다.")
        return
    print("봇이 속한 서버 목록:")
    for g in result:
        print(f"  - {g['name']} (ID: {g['id']})")


def search_channel(name: str, guild_id: str, token: str) -> None:
    cache = load_channels_cache()
    for c in cache:
        if c["name"].lower() == name.lower():
            print(json.dumps({"name": c["name"], "id": c["id"], "source": "cache"}))
            return

    result = api_request(f"/guilds/{guild_id}/channels", token)
    if isinstance(result, dict) and result.get("error"):
        print(f"✗ API 오류 (HTTP {result['code']}): {result['message']}")
        sys.exit(1)

    text_channels = [c for c in result if c.get("type") == 0]
    matches = [c for c in text_channels if c["name"].lower() == name.lower()]
    if not matches:
        matches = [c for c in text_channels if name.lower() in c["name"].lower()]

    if not matches:
        print(f"✗ '{name}' 채널을 찾을 수 없습니다.")
        print("사용 가능한 텍스트 채널:")
        for c in text_channels:
            print(f"  - {c['name']} (ID: {c['id']})")
        sys.exit(1)

    if len(matches) == 1:
        ch = matches[0]
        add_to_cache(ch["name"], ch["id"])
        print(json.dumps({"name": ch["name"], "id": ch["id"], "source": "api"}))
    else:
        print(f"'{name}'과 일치하는 채널이 여러 개 있습니다:")
        for c in matches:
            print(f"  - {c['name']} (ID: {c['id']})")


def list_cache() -> None:
    channels = load_channels_cache()
    if not channels:
        print("캐시된 채널이 없습니다.")
        return
    print("캐시된 채널 목록:")
    for c in channels:
        print(f"  - {c['name']} (ID: {c['id']})")


def main():
    parser = argparse.ArgumentParser(description="Discord 채널 검색")
    parser.add_argument("--name", help="검색할 채널 이름")
    parser.add_argument("--guild-id", help="서버(Guild) ID")
    parser.add_argument("--list-guilds", action="store_true", help="봇이 속한 서버 목록 조회")
    parser.add_argument("--list-cache", action="store_true", help="캐시된 채널 목록 조회")
    args = parser.parse_args()

    token = load_token()

    if args.list_guilds:
        list_guilds(token)
    elif args.list_cache:
        list_cache()
    elif args.name:
        if not args.guild_id:
            print("✗ --guild-id가 필요합니다. --list-guilds로 서버 ID를 먼저 확인하세요.")
            sys.exit(1)
        search_channel(args.name, args.guild_id, token)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
