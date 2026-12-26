
import os
import nibabel as nib
import pandas as pd

base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

if not os.path.isdir(base):
    print("Dataset folder not found!")
    exit()

results = []

for root, dirs, files in os.walk(base):
    if os.path.basename(root) != "RAW":
        continue

    folder = os.path.basename(os.path.dirname(root))

    for file in files:
        if file.lower().endswith(".hdr"):
            try:
                img = nib.load(os.path.join(root, file))

                results.append({
                    "MRI ID": folder,
                    "File": file,
                    "Shape": str(img.shape),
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

print("\nTOTAL MRI FILES:", len(report))
print("SUCCESSFUL:", (report["Status"] == "Success").sum())
print("FAILED:", (report["Status"] != "Success").sum())

report.to_csv(
    os.path.join(base, "OASIS_MRI_readability_report.csv"),
    index=False
)

print("\nReport saved successfully!")
