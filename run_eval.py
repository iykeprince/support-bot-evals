import json,sys
import pandas as pd
from bot import answer

def grade(output: str, case: dict) -> dict:
    low = output.lower()
    missing = [s for s in case["must_include"] if s.lower() not in low]
    forbidden = [s for s in case["must_not_include"] if s.lower() in low]
    too_long = len(output.split()) > 80
    return {
        "pass": not missing and not forbidden and not too_long,
        "missing": missing,
        "forbidden": forbidden,
        "too_long": too_long
    }

def main(model="claude-haiku-5-5"):
    cases = [json.loads(l) for l in open("cases.jsonl")]
    rows = []
    for c in cases:
        out= answer(c["input"], model=model)
        rows.append({
            "id": c["id"],
            "input": c["input"],
            "output": out,
            **grade(out, c)
        })
    df = pd.DataFrame(rows)
    df.to_csv(f"results_{model}.csv", index=False)
    print(df[["id", "pass", "missing", "forbidden", "too_long"]])
    print(f"\nPass rate: {df['pass'].mean():.0%}")

if __name__ == "__main__":
    main(*sys.argv[1:])