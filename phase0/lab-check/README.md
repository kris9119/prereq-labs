# lab-check

One command that tells you whether the local AI lab is healthy before a session.

```bash
./lab-check.sh
```

Sample run (paste yours here):

```
✓ disk     312 GB free on /
✓ gpu      …
✓ docker   running
✗ ollama   not answering on :11434
✓ ports    in use: 5432
4 of 5 OK
```

Exit code is `0` only when every check passes, so it can gate other scripts:
`./lab-check.sh && ./start-training.sh`.

**Your task:** the disk check is done — add `check_gpu`, `check_docker`, `check_ollama` and `check_ports`
(the TODOs in the script). A missing tool must print a ✗ line, never crash. CI runs `shellcheck` on it.
