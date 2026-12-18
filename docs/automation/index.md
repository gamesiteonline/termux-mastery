# Automation

## Cron Jobs

Termux can schedule tasks with cron.

### Installation
```bash
pkg install cron
```

### Setup
```bash
# Edit the crontab
crontab -e
```

### Example: Run a script every day at midnight
```bash
0 0 * * * /data/data/com.termux/files/home/scripts/backup.sh
```

### List scheduled jobs
```bash
crontab -l
```

### Android Compatibility
Cron daemon runs in the background; works on Termux‑AX2025+.

## Shell Scripts

### Creating a Script
```bash
#!/data/data/com.termux/files/usr/bin/bash
echo "Hello, automation!"
chmod +x script.sh
./script.sh
```

### Example: Backup Home Directory
```bash
#!/bin/bash
tar -czf ~/backup-$(date +%F).tar.gz ~/storage/shared/
echo "Backup completed"
```

### Android Compatibility
Scripts run in Termux bash; storage paths require `termux-setup-storage`.

## Termux:API Automation

Use the API to trigger actions based on events.

```bash
# Example: Send a notification at a specific time
termux-notification --title "Reminder" --text "Take your medicine"
```

### Android Compatibility
Requires `pkg install termux-api`.

## Tasker Integration

Termux can be automated via Tasker using intents.

### Example: Launch Termux command when headset is plugged
```java
// Tasker action: Run Shell Command
am start -n com.termux/com.termux.app.TermuxActivity -a android.intent.action.RUN_COMMAND -e command "pkg update"
```

### Android Compatibility
Tasker is a third‑party app; the intent pattern works on Android 5.0+.

## References
- [Cron Wikipedia](https://en.wikipedia.org/wiki/Cron)
- [Termux:API documentation](https://developer.android.com/termux)
