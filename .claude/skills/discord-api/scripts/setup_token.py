"""Discord Bot Token을 저장하고 유효성을 검증한다."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from api_client import api_request, DATA_DIR, TOKEN_FILE


def validate_token(token: str) -> bool:
    result = api_request("/users/@me", token)
    if isinstance(result, dict) and result.get("error"):
        print(f"✗ Token 인증 실패 (HTTP {result['code']}): {result['message']}")
        return False
    print(f"✓ Bot 인증 성공: {result.get('username')}#{result.get('discriminator')}")
    return True


def save_token(token: str) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    TOKEN_FILE.write_text(token.strip())
    print(f"✓ Token 저장 완료: {TOKEN_FILE}")


def main():
    parser = argparse.ArgumentParser(description="Discord Bot Token 설정")
    parser.add_argument("--token", required=True, help="Discord Bot Token")
    parser.add_argument("--skip-validation", action="store_true", help="유효성 검증 건너뛰기")
    args = parser.parse_args()

    token = args.token.strip()
    if not token:
        print("✗ Token이 비어있습니다.")
        sys.exit(1)

    if not args.skip_validation:
        if not validate_token(token):
            sys.exit(1)

    save_token(token)


if __name__ == "__main__":
    main()
