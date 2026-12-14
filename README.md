# x-followers-watch

Watch an X (Twitter) account's follower count and get notified when it
approaches or reaches a target number.

A small single-file Python script. It queries the X API v2 for the target
account's `followers_count`, keeps a small JSON state file so each
notification fires only once, and optionally posts the notification to a
Discord webhook.

## Requirements

- Python 3.10+
- `requests` (`pip install requests`)
- An X API Bearer Token

## Usage

Set the environment variables, then run the script (e.g. from cron or
GitHub Actions on a schedule):

| Variable | Required | Description |
| --- | --- | --- |
| `X_BEARER` | yes | X API Bearer Token |
| `TARGET_USERNAME` | yes | X username to watch (without `@`) |
| `TARGET_COUNT` | no | Follower target to watch for (default: `1`) |
| `NEAR_WINDOW` | no | Notify when within this many followers of the target (default: `2`) |
| `DISCORD_WEBHOOK_URL` | no | Discord webhook URL for notifications |

```bash
X_BEARER=... TARGET_USERNAME=example TARGET_COUNT=10000 python watcher.py
```

State is stored in `.state/<username>_<target>.json`, so the "near" and
"reached" notifications are each sent only once. Delete the state file to
reset.

## License

MIT — see [LICENSE](LICENSE).
