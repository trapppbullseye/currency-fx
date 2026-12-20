# Running on a schedule

```
*/30 * * * * cd /opt/currency-fx && .venv/bin/python currency_fx.py >> logs/run.log 2>&1
```
