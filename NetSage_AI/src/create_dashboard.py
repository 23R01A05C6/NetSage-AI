import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.styles import Font, Alignment


# Project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent

CASES_FILE = PROJECT_ROOT / "data" / "cases.csv"
AI_RESPONSES_FILE = PROJECT_ROOT / "outputs" / "ai_responses.csv"
HUMAN_REVIEW_FILE = PROJECT_ROOT / "responsible_ai" / "human_review.csv"
RESPONSIBLE_AI_FILE = PROJECT_ROOT / "responsible_ai" / "responsible_ai_log.csv"

DASHBOARD_FILE = PROJECT_ROOT / "dashboard" / "dashboard.xlsx"


# --------------------------------------------------
# 1. Load project data
# --------------------------------------------------

cases = pd.read_csv(CASES_FILE)
human_review = pd.read_csv(HUMAN_REVIEW_FILE)
responsible_ai = pd.read_csv(RESPONSIBLE_AI_FILE)

try:
    ai_responses = pd.read_csv(AI_RESPONSES_FILE)
except Exception:
    ai_responses = pd.DataFrame()


# --------------------------------------------------
# 2. Calculate summary
# --------------------------------------------------

total_cases = len(cases)

accepted = len(
    human_review[
        human_review["human_decision"].astype(str).str.upper() == "ACCEPTED"
    ]
)

edited = len(
    human_review[
        human_review["human_decision"].astype(str).str.upper() == "EDITED"
    ]
)

rejected = len(
    human_review[
        human_review["human_decision"].astype(str).str.upper() == "REJECTED"
    ]
)


# Detect issue-type column
possible_columns = [
    "issue_type",
    "issue",
    "category",
    "type"
]

issue_column = None

for column in possible_columns:
    if column in cases.columns:
        issue_column = column
        break

if issue_column:
    issue_counts = (
        cases[issue_column]
        .astype(str)
        .value_counts()
        .reset_index()
    )

    issue_counts.columns = ["Issue Type", "Number of Cases"]

else:
    issue_counts = pd.DataFrame(
        {
            "Issue Type": ["All Cases"],
            "Number of Cases": [total_cases]
        }
    )


# --------------------------------------------------
# 3. Create Excel workbook
# --------------------------------------------------

with pd.ExcelWriter(DASHBOARD_FILE, engine="openpyxl") as writer:

    # Summary sheet
    summary = pd.DataFrame(
        {
            "Metric": [
                "Total Cases",
                "Accepted Cases",
                "Edited Cases",
                "Rejected Cases",
                "Human Corrections",
            ],
            "Value": [
                total_cases,
                accepted,
                edited,
                rejected,
                len(responsible_ai),
            ],
        }
    )

    summary.to_excel(
        writer,
        sheet_name="Dashboard",
        index=False,
        startrow=2
    )

    # Issue distribution
    issue_counts.to_excel(
        writer,
        sheet_name="Dashboard",
        index=False,
        startrow=10
    )

    # Human review data
    human_review.to_excel(
        writer,
        sheet_name="Human Review",
        index=False
    )

    # Responsible AI log
    responsible_ai.to_excel(
        writer,
        sheet_name="Responsible AI",
        index=False
    )

    # Cases
    cases.to_excel(
        writer,
        sheet_name="Cases",
        index=False
    )

    # AI responses if available
    if not ai_responses.empty:
        ai_responses.to_excel(
            writer,
            sheet_name="AI Responses",
            index=False
        )


# --------------------------------------------------
# 4. Format workbook
# --------------------------------------------------

wb = load_workbook(DASHBOARD_FILE)

ws = wb["Dashboard"]

# Title
ws["A1"] = "NetSage AI - Network Troubleshooting Dashboard"
ws["A1"].font = Font(size=16, bold=True)
ws["A1"].alignment = Alignment(horizontal="center")

ws.merge_cells("A1:B1")


# Headers
for row in ws.iter_rows():
    for cell in row:
        cell.alignment = Alignment(
            vertical="center",
            wrap_text=True
        )

# Bold headers
for cell in ws[3]:
    cell.font = Font(bold=True)

for cell in ws[11]:
    cell.font = Font(bold=True)


# Column widths
ws.column_dimensions["A"].width = 30
ws.column_dimensions["B"].width = 20


# --------------------------------------------------
# 5. Create issue distribution chart
# --------------------------------------------------

chart = BarChart()

chart.title = "Cases by Issue Type"
chart.y_axis.title = "Number of Cases"
chart.x_axis.title = "Issue Type"

data = Reference(
    ws,
    min_col=2,
    min_row=11,
    max_row=11 + len(issue_counts)
)

categories = Reference(
    ws,
    min_col=1,
    min_row=12,
    max_row=11 + len(issue_counts)
)

chart.add_data(
    data,
    titles_from_data=True
)

chart.set_categories(categories)

chart.height = 8
chart.width = 15

ws.add_chart(chart, "D3")


# --------------------------------------------------
# 6. Create decision chart
# --------------------------------------------------

decision_ws = wb.create_sheet("Decision Summary")

decision_ws.append(["Decision", "Count"])
decision_ws.append(["ACCEPTED", accepted])
decision_ws.append(["EDITED", edited])
decision_ws.append(["REJECTED", rejected])

pie = PieChart()

labels = Reference(
    decision_ws,
    min_col=1,
    min_row=2,
    max_row=4
)

data = Reference(
    decision_ws,
    min_col=2,
    min_row=1,
    max_row=4
)

pie.add_data(
    data,
    titles_from_data=True
)

pie.set_categories(labels)

pie.title = "Human Review Decisions"

decision_ws.add_chart(pie, "D2")


# --------------------------------------------------
# 7. Save
# --------------------------------------------------

wb.save(DASHBOARD_FILE)

print()
print("=" * 50)
print("NetSage AI Dashboard created successfully!")
print("=" * 50)
print(f"Total cases       : {total_cases}")
print(f"Accepted          : {accepted}")
print(f"Edited            : {edited}")
print(f"Rejected          : {rejected}")
print(f"Human corrections : {len(responsible_ai)}")
print()
print(f"Dashboard saved to:")
print(DASHBOARD_FILE)
print("=" * 50)