---
name: discord-api
description: Discord Bot을 통해 특정 채널에 메시지를 전송하는 skill. "디스코드로 메시지 보내줘", "discord 채널에 전송해줘", "디스코드 알림 보내줘", "discord send message", "디코에 보내줘" 등 Discord 메시지 전송과 관련된 요청을 할 때 반드시 이 skill을 사용한다. 채널명이나 채널ID를 언급하며 메시지를 보내달라는 요청에도 트리거된다.
---

# Discord API — 채널 메시지 전송

Discord Bot API를 사용하여 특정 채널에 텍스트 메시지를 전송한다.

## 디렉토리 구조

```
discord-api/
├── SKILL.md
├── scripts/
│   ├── api_client.py       # 공통 HTTP 클라이언트
│   ├── setup_token.py      # Bot Token 저장
│   ├── search_channel.py   # 채널 이름으로 검색 + 캐싱
│   └── send_message.py     # 메시지 전송 (텍스트/파일 첨부)
└── data/
    ├── token.txt           # Bot Token (자동 생성, gitignore됨)
    └── channels.json       # 채널 캐시 (자동 생성, gitignore됨)
```

## 플로우

### 1. Token 확인

`data/token.txt` 파일을 읽어 Token이 있는지 확인한다. 없으면 **Bot 등록 안내**.

#### Bot 등록 안내 (Token이 없을 때)

> **Discord Bot 등록 가이드**
>
> 1. [Discord Developer Portal](https://discord.com/developers/applications) 접속
> 2. **New Application** → 이름 입력 → 생성
> 3. 좌측 **Bot** 메뉴 → **Reset Token** → Bot Token 복사
> 4. 좌측 **OAuth2 > URL Generator** → Scopes: `bot` → Bot Permissions: `Send Messages`, `Read Message History`, `View Channels`
> 5. 생성된 URL로 봇을 원하는 서버에 초대

저장:

```bash
python3 <skill-dir>/scripts/setup_token.py --token "<TOKEN>"
```

### 2. 채널 결정

- 채널 ID 직접 제공 → 바로 3단계
- 채널 이름 제공 → 캐시에서 검색, 없으면 API 검색

```bash
python3 <skill-dir>/scripts/search_channel.py --name "<채널이름>" --guild-id "<서버ID>"
# Guild ID 모를 때:
python3 <skill-dir>/scripts/search_channel.py --list-guilds
```

### 3. 메시지 전송

```bash
python3 <skill-dir>/scripts/send_message.py --channel-id "<채널ID>" --message "<메시지내용>"
# 파일 첨부:
python3 <skill-dir>/scripts/send_message.py --channel-id "<채널ID>" --message "<내용>" --file "<경로>"
```

전송 성공 시 메시지 ID와 타임스탬프를 출력한다.

## Invariants

- Bot Token은 `data/token.txt`에 저장하며 절대 커밋하지 않는다 (gitignore 처리됨)
- 채널 캐시는 `data/channels.json`에 저장한다
- 전송 성공 시 메시지 ID와 타임스탬프를 반드시 출력한다
- Discord API Rate Limit에 주의한다
