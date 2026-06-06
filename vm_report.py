import csv
from collections import Counter

input_file = "data/vm_builds.csv"
text_report_file = "reports/vm_summary_report.txt"
csv_report_file = "reports/vm_department_summary.csv"

department_counts = Counter()
total_vms = 0

with open(input_file, mode="r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        department = row["department"]
        department_counts[department] += 1
        total_vms += 1

report_lines = []
report_lines.append("VM Build Report")
report_lines.append("----------------")
report_lines.append(f"Total VMs Built: {total_vms}")
report_lines.append("")
report_lines.append("VM Builds by Department:")

for department, count in department_counts.items():
    report_lines.append(f"{department}: {count}")

for line in report_lines:
    print(line)

with open(text_report_file, "w") as report:
    report.write("\n".join(report_lines))

with open(csv_report_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["department", "vm_count"])

    for department, count in department_counts.items():
        writer.writerow([department, count])

print(f"\nText report saved to: {text_report_file}")
print(f"CSV report saved to: {csv_report_file}")