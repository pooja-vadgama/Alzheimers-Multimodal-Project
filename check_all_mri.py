
import os
import nibabel as nib
import pandas as pd

base = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2"

roots = [
    os.path.join(base, "OAS2_RAW_PART1"),
    os.path.join(base, "OAS2_RAW_PART2")
]

results = []

for root in roots:
    for folder in os.listdir(root):
        path = os.path.join(root, folder, "RAW")

        if not os.path.isdir(path):
            continue

        for file in os.listdir(path):
            if file.lower().endswith(".hdr"):
                try:
                    img = nib.load(os.path.join(path, file))
                    shape = img.shape

                    results.append({
                        "MRI ID": folder,
                        "File": file,
                        "Shape": str(shape),
                        "Status": "Success"
                    })

                except Exception as e:
                    results.append({
                        "MRI ID": folder,
                        "File": file,
                        "Shape": "",
                        "Status": "Failed: " + str(e)
                    })

report = pd.DataFrame(results)

print("TOTAL MRI FILES:", len(report))
print("SUCCESSFUL:", (report["Status"] == "Success").sum())
print("FAILED:", (report["Status"] != "Success").sum())

report.to_csv(
    os.path.join(base, "OASIS_MRI_readability_report.csv"),
    index=False
)

print("Report saved successfully!")

