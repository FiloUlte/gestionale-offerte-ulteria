#!/bin/bash
# Watch v0.3.2 (github.com/bradautomates/claude-video) per /impara-da-video:
# yt-dlp + Deno, skill "watch" in ~/.claude/skills, motore locale, solo sottotitoli.
pip install -q -U "yt-dlp[default,curl-cffi]" deno || echo "watch: pip non riuscito"
if [ ! -d /opt/claude-video ]; then
  git clone -q --depth 1 --branch v0.3.2 https://github.com/bradautomates/claude-video /opt/claude-video || echo "watch: clone non riuscito"
fi
if [ -d /opt/claude-video/skills/watch ]; then
  mkdir -p /root/.claude/skills && rm -rf /root/.claude/skills/watch
  cp -r /opt/claude-video/skills/watch /root/.claude/skills/watch
  python3 /root/.claude/skills/watch/scripts/setup.py --engine local
  python3 /root/.claude/skills/watch/scripts/setup.py --backend none --detail balanced
fi
true
