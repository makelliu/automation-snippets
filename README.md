# Automation snippets

Small, copy-friendly scripts for **fixed-price automation gigs**.

Portfolio repo for [makelliu](https://github.com/makelliu).

---

## Snippets

| File | Use case |
|------|----------|
| `webhook-echo/server.py` | Minimal webhook receiver (debug integrations) |
| `csv-dedupe/dedupe.py` | Dedupe CSV by column, stdout clean file |
| `health-ping/ping.sh` | Cron-friendly URL check + exit code |

---

## Run locally

```bash
# Webhook echo (port 8787)
python3 webhook-echo/server.py

# CSV dedupe
python3 csv-dedupe/dedupe.py input.csv email > clean.csv

# Health ping (cron: */5 * * * *)
./health-ping/ping.sh https://example.com/health
```

---

## Hire

Automation package from **$199**: [freelance-services](https://github.com/makelliu/freelance-services)
