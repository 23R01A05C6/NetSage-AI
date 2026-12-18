# NetSage AI – Network Troubleshooting Assistant

## 1. Project Overview

NetSage AI is an AI-assisted network troubleshooting helper designed for Cisco-style lab networks.

The system takes network troubleshooting cases containing symptoms, topology information, and show-command outputs. It uses structured AI prompts and rule-based validation to identify a likely root cause, recommend the next command to run, and suggest evidence-based fix steps.

A human reviewer is included in the workflow to approve, edit, or reject AI diagnoses.

---

## 2. Problem Statement

Junior network engineers may know individual networking commands but can struggle to connect a network symptom with its actual root cause.

For example, when a PC receives an IP address but cannot reach a server, the problem could involve:

- VLAN configuration
- Gateway configuration
- DHCP
- DNS
- Routing
- ACL
- NAT
- Wireless configuration
- Network interface configuration

NetSage AI helps organize the troubleshooting process by combining network evidence, AI-assisted diagnosis, deterministic rule checks, and human review.

---

## 3. Objectives

The main objectives of NetSage AI are:

1. Create a dataset containing at least 30 network troubleshooting cases.
2. Provide evidence for each troubleshooting case.
3. Generate structured AI diagnosis prompts.
4. Use AI to suggest likely root causes.
5. Use Python-based deterministic checks to validate common network errors.
6. Include human review for every diagnosis.
7. Record cases where the AI diagnosis requires correction.
8. Create a dashboard summarizing project results.
9. Maintain a responsible AI log.
10. Demonstrate the complete troubleshooting workflow.

---

## 4. System Workflow

The NetSage AI workflow consists of the following steps:

1. Collect network troubleshooting cases.
2. Store the cases in `data/cases.csv`.
3. Generate structured AI prompts.
4. Run deterministic rule checks.
5. Generate AI-assisted diagnoses.
6. Compare the AI diagnosis with known troubleshooting evidence.
7. Perform human review.
8. Record accepted, edited, or rejected decisions.
9. Record human corrections.
10. Generate the project dashboard.

### Workflow

```text
Network Case
     |
     v
Case Dataset
     |
     v
Rule Checker
     |
     v
AI Diagnosis
     |
     v
Human Review
     |
     +----> Accepted
     |
     +----> Edited
     |
     +----> Rejected
     |
     v
Responsible AI Log
     |
     v
Dashboard
5. Project Structure
NetSage_AI/
│
├── data/
│   └── cases.csv
│
├── prompts/
│   └── diagnose_prompt.md
│
├── src/
│   ├── rule_checker.py
│   ├── ai_diagnosis.py
│   └── create_dashboard.py
│
├── outputs/
│   ├── ai_prompts/
│   ├── ai_prompt_index.csv
│   ├── ai_responses.csv
│   └── rule_checker_results.csv
│
├── dashboard/
│   └── dashboard.xlsx
│
├── responsible_ai/
│   └── responsible_ai_log.csv
│
├── docs/
│   └── PROJECT_DOCUMENTATION.md
│
└── demo/
6. Case Dataset

The project contains 30 network troubleshooting cases.

The cases cover multiple networking issue categories including:

VLAN
Gateway
DHCP
DNS
Routing
ACL
NAT
Wireless
Interface

Each case contains troubleshooting information such as symptoms, network evidence, command output, and the expected root cause.

The dataset is stored in:

data/cases.csv
7. AI Prompt Library

The project uses structured prompts to ensure that AI responses contain useful troubleshooting information.

The prompts request information such as:

Root cause
Confidence
Evidence
Next command
Fix steps

The prompt template is stored in:

prompts/diagnose_prompt.md

Generated prompt files are stored under:

outputs/ai_prompts/
8. Rule-Based Checker

A Python rule checker is used to perform deterministic validation before or alongside AI diagnosis.

The checker verifies common networking problems such as:

Duplicate IP addresses
Incorrect subnet masks
Gateway mismatch
Administratively down interfaces
Missing VLANs
Missing routes
NAT configuration problems

The implementation is located at:

src/rule_checker.py

The generated results are stored in:

outputs/rule_checker_results.csv
9. AI Diagnosis

The AI diagnosis workflow prepares structured troubleshooting prompts for the network cases.

The implementation is located at:

src/ai_diagnosis.py

The generated prompt index is stored at:

outputs/ai_prompt_index.csv

AI-related results are stored in:

outputs/ai_responses.csv
10. Human Review

Human review is an important part of NetSage AI.

Every AI diagnosis is reviewed and classified as:

ACCEPTED
EDITED
REJECTED

The reviewer can correct an AI diagnosis when the evidence does not support the AI's conclusion.

Human corrections are recorded separately so that incorrect or incomplete AI reasoning can be analyzed.

The human review data is included in the dashboard workbook.

11. Responsible AI

The project includes a responsible AI log containing examples where human review was required.

The responsible AI process records:

Case ID
AI diagnosis
Human decision
Human correction
Reason for correction

This helps demonstrate that AI recommendations are not automatically accepted without human verification.

The responsible AI log is stored in:

responsible_ai/responsible_ai_log.csv
12. Dashboard

A dashboard was created to summarize the troubleshooting dataset and human review results.

The dashboard contains:

Total number of cases
Accepted cases
Edited cases
Rejected cases
Human corrections
Cases grouped by issue type
Human review information

The dashboard is stored at:

dashboard/dashboard.xlsx
Current Project Results
Metric	Result
Total Cases	30
Accepted Cases	25
Edited Cases	5
Rejected Cases	0
Human Corrections	5
13. Technologies Used

The project uses:

Python
Pandas
OpenPyXL
CSV
Markdown
Microsoft Excel / WPS Office
AI-assisted structured prompting
14. Key Features
AI-Assisted Diagnosis

Provides a likely root cause based on the available network evidence.

Evidence-Based Troubleshooting

Uses symptoms, topology information, and command outputs to support the diagnosis.

Deterministic Validation

Python rules check common networking configuration problems.

Human Oversight

A human reviewer can approve, edit, or reject every AI diagnosis.

Responsible AI Logging

Human corrections are recorded to demonstrate AI oversight.

Dashboard

Provides a simple visual summary of cases and review decisions.

15. Example Troubleshooting Process

Example:

Symptom:
PC gets an IP address but cannot reach a server.

        |
        v

Check gateway connectivity

        |
        v

Check routing information

        |
        v

Check ACL configuration

        |
        v

AI suggests likely root cause

        |
        v

Human reviews the evidence

        |
        v

Accepted / Edited / Rejected

        |
        v

Record final decision
16. Human-in-the-Loop Safety

NetSage AI does not automatically apply network configuration changes.

The AI provides recommendations only.

A human reviewer must verify the diagnosis and approve the appropriate action.

This reduces the risk of applying an incorrect network configuration based solely on an AI recommendation.

17. Project Deliverables

The completed project contains the following deliverables:

cases.csv
diagnose_prompt.md
AI prompt files
rule_checker.py
Rule checker results
AI diagnosis outputs
Human review records
Responsible AI log
Dashboard workbook
Project documentation
Demo video
18. Conclusion

NetSage AI demonstrates how modern AI techniques can be combined with traditional networking knowledge and deterministic validation.

The system provides a structured troubleshooting workflow where AI assists the engineer while human review remains responsible for the final diagnosis.

This approach combines:

Networking Knowledge
        +
Rule-Based Validation
        +
AI Assistance
        +
Human Review
        +
Responsible AI

The result is an AI-assisted troubleshooting system designed to help junior network engineers analyze network problems in a structured and evidence-based manner.


### Step 7C — Save the file

Press:

**Ctrl + S**

Then check that your folder looks like:

```text
NetSage_AI
│
├── data
├── prompts
├── src
├── outputs
├── dashboard
├── responsible_ai
├── docs
│   └── PROJECT_DOCUMENTATION.md   ✅
└── demo