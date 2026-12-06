# Optional small example

This fictional example illustrates a starting point, not a factual claim or required structure. Adapt it from actual repository evidence; do not ask the user to fill fields or add tools merely to match it.

## Agent execution note

Useful when a precise input/output contract and a non-obvious failure matter. Omit failure notes that have no real counterpart.

```markdown
# Arrival import

Convert observation CSV files into the model's canonical input. The parser in `src/import_arrivals.py` owns the schema.

Input rows contain station ID and an arrival time with an explicit UTC offset. Output is `arrival.json` in the selected run directory; timestamps are normalized to UTC. Keep station IDs unchanged.

Run `python -m tools.import_arrivals observations.csv --out run/arrival.json`. Success means every input row has one output record and no timestamp is ambiguous. Check `python -m tools.check_arrivals run/arrival.json`.

An absent UTC offset is an input error. Report the affected row and stop; do not infer a timezone from the machine's locale.
```

Use actual project interfaces and constraints; do not create these tools merely because they appear in the example.
