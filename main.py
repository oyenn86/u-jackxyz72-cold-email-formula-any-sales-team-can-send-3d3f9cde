import os

ENTRY = """SUBJECT (pick one)
1. [First name], quick idea for [Company]
2. Saw [trigger] - one fix for [pain]
3. [Company] + [result] in [timeframe]?
4. [First name], what is [pain] costing [Company]?

EMAIL
Hi [First name] - noticed [trigger: e.g. you just opened a second location]. Teams like yours hit [pain: e.g. slow follow-up on new leads] right after.
[Product] helps [teams like yours: e.g. 10-rep sales teams] get [result: e.g. replies in under 5 minutes] without [hated cost: e.g. extra headcount] - [proof: e.g. Acme cut it 60% in a month]. Happy to map it to [Company].

CTA
Open to a 15-min look this week? Reply "yes" and I will send two times to pick from - no deck, no pitch marathon.

FOLLOW-UP (2-3 days later)
Hi [First name], shorter offer: want a 2-line teardown of how [Product] would tackle [pain] at [Company]? No call needed - reply "send it", or "not now" and I will close the loop.

Swap the brackets, keep the bones: trigger -> pain -> proof -> one easy yes.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
