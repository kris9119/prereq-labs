#!/usr/bin/env bash
# lab-check.sh — one command, health of the AI lab. Prints ✓/✗ per check; exit 0 only if all pass.
# no -e on purpose: one failed check must not stop the rest
set -uo pipefail
ok=0; total=0
good() { printf '✓ %-8s %s\n' "$1" "$2"; ok=$((ok + 1)); total=$((total + 1)); }
bad()  { printf '✗ %-8s %s\n' "$1" "$2"; total=$((total + 1)); }

check_disk() {
  local free
  free=$(df -BG --output=avail / | tail -1 | tr -dc 0-9)
  if (( free >= 50 )); then good disk "$free GB free on /"
  else bad disk "only $free GB free"; fi
}

# TODO check_gpu    — nvidia-smi present? print the GPU name and memory
# TODO check_docker — is the Docker daemon answering (docker info)?
# TODO check_ollama — does http://localhost:11434/api/version answer within 2 s?
# TODO check_ports  — which of 8000 / 5432 are already in use (ss -ltn)?
#      Missing tools must print a ✗ line, never crash the script.

check_disk
echo "$ok of $total OK"
(( ok == total ))
