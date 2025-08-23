import os, json, requests, pathlib

BEARER   = os.getenv("X_BEARER")
USERNAME = os.getenv("TARGET_USERNAME")
TARGET   = int(os.getenv("TARGET_COUNT", "23333"))
WINDOW   = int(os.getenv("NEAR_WINDOW", "2"))

STATE_DIR  = pathlib.Path(".state"); STATE_DIR.mkdir(exist_ok=True)
STATE_FILE = STATE_DIR / f"{USERNAME}_{TARGET}.json"

def get_followers(username: str) -> int:
    url = "https://api.x.com/2/users/by/username/" + username
    params = {"user.fields": "public_metrics"}
    headers = {"Authorization": f"Bearer {BEARER}"}
    r = requests.get(url, headers=headers, params=params, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["public_metrics"]["followers_count"]

def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {"status": None, "last_count": None}

def save_state(state):
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")

def notify(msg: str):
    discord = os.getenv("DISCORD_WEBHOOK_URL")
    if discord:
        try:
            requests.post(discord, json={"content": msg}, timeout=30)
        except Exception as e:
            print("Discord notify error:", e)

def main():
    if not BEARER:
        raise SystemExit("X_BEARER が未設定です。")
    if not USERNAME:
        raise SystemExit("TARGET_USERNAME が未設定です。")

    count = get_followers(USERNAME)
    st = load_state()
    prev = st.get("status")
    msg = None

    if count >= TARGET and prev != "reached":
        msg = f"【X】@{USERNAME} が {TARGET:,} フォロワーに到達！（現在 {count:,}）"
        st["status"] = "reached"
    elif TARGET - count <= WINDOW and prev not in ("near", "reached"):
        msg = f"【X】@{USERNAME} が目標 {TARGET:,} に接近！（残り {TARGET - count:,} / 現在 {count:,}）"
        st["status"] = "near"

    st["last_count"] = count
    save_state(st)
    if msg:
        print(msg)
        notify(msg)
    else:
        print(f"Checked: @{USERNAME} {count} followers")

if __name__ == "__main__":
    main()
