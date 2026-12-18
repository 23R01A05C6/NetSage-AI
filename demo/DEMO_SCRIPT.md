# NetSage AI Demo Script

## Introduction

Hello everyone.

This project is called NetSage AI.

NetSage AI is an AI-assisted network troubleshooting helper designed for Cisco-style lab networks.

The purpose of this project is to help junior network engineers connect network symptoms with possible root causes using network evidence, deterministic rule checks, AI-assisted diagnosis, and human review.

---

## 1. Project Structure

First, this is the project structure.

The project contains the following main folders:

- data
- prompts
- src
- outputs
- dashboard
- responsible_ai
- docs
- demo

The data folder contains the network troubleshooting cases.

The prompts folder contains the structured AI diagnosis prompt.

The src folder contains the Python programs.

The outputs folder contains generated results.

The dashboard folder contains the final dashboard.

The responsible_ai folder contains human correction records.

The docs folder contains the project documentation.

---

## 2. Case Dataset

Next, I will show the case dataset.

The project contains 30 network troubleshooting cases.

The cases cover different networking problems including:

- VLAN
- Gateway
- DHCP
- DNS
- Routing
- ACL
- NAT
- Wireless
- Interface

Each case contains troubleshooting information that can be used by the rule checker and AI diagnosis process.

---

## 3. Rule Checker

Next is the rule checker.

The rule checker is implemented using Python.

It performs deterministic checks for common networking problems.

For example, it can check:

- Duplicate IP addresses
- Incorrect subnet masks
- Gateway mismatch
- Interface down conditions
- Missing VLANs
- Missing routes
- NAT configuration problems

The purpose of the rule checker is to provide deterministic evidence that can support or challenge the AI diagnosis.

---

## 4. AI Prompt Generation

Next, the system prepares structured AI prompts.

The prompts request information such as:

- Root cause
- Confidence
- Evidence
- Next command
- Fix steps

The generated prompts are stored in the outputs folder.

This makes the AI diagnosis process structured and consistent.

---

## 5. Human Review

The next important part is human review.

The AI diagnosis is not automatically accepted.

Every diagnosis is reviewed by a human.

The reviewer can classify the diagnosis as:

- ACCEPTED
- EDITED
- REJECTED

In this project, there are 30 cases.

25 cases were accepted.

5 cases were edited.

There were 5 human corrections.

This demonstrates human oversight of the AI system.

---

## 6. Responsible AI

Next is the Responsible AI log.

The responsible AI log records cases where human review was required.

For example, a human reviewer may identify that the AI selected the wrong root cause or provided an incomplete explanation.

The reviewer records the correction and the reason for the correction.

This ensures that the AI is being used as an assistant rather than as the final decision maker.

---

## 7. Dashboard

Now I will show the final dashboard.

The dashboard contains:

- Total Cases
- Accepted Cases
- Edited Cases
- Rejected Cases
- Human Corrections
- Cases by Issue Type

The current results are:

Total Cases: 30

Accepted Cases: 25

Edited Cases: 5

Rejected Cases: 0

Human Corrections: 5

The chart also shows the distribution of cases across the different networking issue types.

---

## 8. Example Troubleshooting Case

Now let's consider an example.

Suppose a PC receives an IP address but cannot reach a server.

The system can use the available evidence to determine whether the problem may involve:

- VLAN
- Gateway
- Routing
- ACL
- NAT
- DNS

The rule checker provides deterministic checks.

The AI then provides a likely diagnosis, supporting evidence, the next command to run, and possible fix steps.

Finally, a human reviewer verifies the recommendation.

If the recommendation is correct, it is accepted.

If it needs modification, it is edited.

If it is incorrect, it can be rejected.

---

## 9. Final Workflow

The complete NetSage AI workflow is:

Network Case

↓

Rule-Based Validation

↓

AI-Assisted Diagnosis

↓

Evidence Verification

↓

Human Review

↓

Accepted / Edited / Rejected

↓

Responsible AI Log

↓

Dashboard

---

## Conclusion

NetSage AI demonstrates how AI can assist network troubleshooting while keeping humans responsible for the final decision.

The project combines networking knowledge, deterministic Python validation, structured AI prompting, human review, responsible AI practices, and dashboard-based reporting.

Thank you.