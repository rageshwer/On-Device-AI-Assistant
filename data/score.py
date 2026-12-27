import csv
from pathlib import Path

folder = Path(__file__).parent
with (folder / "universities.csv").open() as file:
    universities = list(csv.DictReader(file))

for university in universities:
    university["Score"] = (
        0.30 * float(university["AI"])
        + 0.30 * float(university["Teaching"])
        + 0.25 * float(university["Research"])
        + 0.15 * float(university["Inclusion"])
    )

universities.sort(key=lambda university: university["Score"], reverse=True)

with (folder / "rankings.csv").open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Rank", "University", "Score", "AI", "Teaching", "Research", "Inclusion", "AI evidence"])
    for rank, u in enumerate(universities[:25], 1):
        writer.writerow([rank, u["University"], round(u["Score"], 2), u["AI"], u["Teaching"],
                         u["Research"], u["Inclusion"], u["AI evidence"]])
