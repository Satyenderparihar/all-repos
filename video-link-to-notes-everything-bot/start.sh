#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PID_FILE="$DIR/bot.pid"
LOG_FILE="$DIR/bot.log"

case "${1:-start}" in
  start)
    if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
      echo "Bot is already running (PID $(cat "$PID_FILE"))."
      exit 0
    fi
    cd "$DIR"
    if command -v setsid >/dev/null 2>&1; then
      nohup setsid python3 "$DIR/bot.py" </dev/null >> "$LOG_FILE" 2>&1 &
    else
      nohup python3 "$DIR/bot.py" </dev/null >> "$LOG_FILE" 2>&1 &
    fi
    echo $! > "$PID_FILE"
    sleep 1
    if kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
      echo "Bot started (PID $(cat "$PID_FILE")). Logs: $LOG_FILE"
    else
      echo "Bot failed to start. Last log lines:"
      tail -n 20 "$LOG_FILE" || true
      exit 1
    fi
    ;;
  stop)
    if [[ -f "$PID_FILE" ]]; then
      PID="$(cat "$PID_FILE")"
      if kill -0 "$PID" 2>/dev/null; then
        kill "$PID"
        sleep 1
        kill -9 "$PID" 2>/dev/null || true
        echo "Bot stopped (PID $PID)."
      else
        echo "Bot PID $PID is not running."
      fi
      rm -f "$PID_FILE"
    else
      echo "No bot.pid found."
    fi
    ;;
  restart)
    "$0" stop
    "$0" start
    ;;
  status)
    if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
      echo "Bot running (PID $(cat "$PID_FILE"))."
    else
      echo "Bot is not running."
    fi
    tail -n 10 "$LOG_FILE" 2>/dev/null || true
    ;;
  logs)
    tail -f "$LOG_FILE"
    ;;
  *)
    echo "Usage: $0 {start|stop|restart|status|logs}"
    exit 1
    ;;
esac
