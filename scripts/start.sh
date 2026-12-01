#!/usr/bin/env bash
set -e

if ! tailscale status &>/dev/null; then
  tailscale up
  echo "Tailscale connecting..."
  while ! tailscale status &>/dev/null; do
    echo -n '.' && sleep 0.5
  done
fi
echo 'Tailscale connected.'

if ! docker info &>/dev/null; then
  colima start
  echo "Launching docker client..."
  while ! docker info &>/dev/null; do
    echo -n '.' && sleep 1
  done
fi
echo 'Docker ready.'

docker compose up -d