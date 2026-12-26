
import os
import pandas as pd

base = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2"

df = pd.read_excel(
    os.path.join(base, "oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx")
)

roots = [
    os.path.join(base, "OAS2_RAW_PART1"),
    os.path.join(base, "OAS2_RAW_PART2")
]

results = []

for mri_id in df["MRI ID"].astype(str).str.strip():

    hdr = set()
    img = set()

    for root in roots:
        folder = os.path.join(root, mri_id)

        if os.path.isdir(folder):
            for path, dirs, files in os.walk(folder):
                for file in files:
                    name, ext = os.path.splitext(file)
                    if ext.lower() == ".hdr":
                        hdr.add((name.lower(), file))
                    elif ext.lower() == ".img":
                        img.add((name.lower(), file))

    hdr_names = {x[0] for x in hdr}
    img_names = {x[0] for x in img}
    pairs = hdr_names & img_names

    results.append({
        "MRI ID": mri_id,
        "HDR Files": len(hdr),
        "IMG Files": len(img),
        "Complete Pairs": len(pairs),
        "Status": "Matched" if pairs else "Missing"
    })

report = pd.DataFrame(results)

print("TOTAL MRI RECORDS:", len(report))
print("MRI FOLDERS WITH COMPLETE PAIRS:",
      (report["Complete Pairs"] > 0).sum())
print("MRI FOLDERS WITHOUT PAIRS:",
      (report["Complete Pairs"] == 0).sum())
print("TOTAL HDR FILES:", report["HDR Files"].sum())
print("TOTAL IMG FILES:", report["IMG Files"].sum())
print("TOTAL COMPLETE PAIRS:", report["Complete Pairs"].sum())

report.to_csv(
    os.path.join(base, "OASIS_NIfTI_pair_report.csv"),
    index=False
)

print("\nReport saved successfully!")
