# Python BizOps Automation Lab

## Overview

This project demonstrates a Python automation workflow for business operations reporting.

The script processes VM deployment data from a CSV file, calculates operational KPIs, and generates both text and CSV reports for management review.

## Technologies Used

- Python
- CSV
- File I/O
- Automation
- Business Operations Reporting

## Project Workflow

CSV Input Data  
↓  
Python Automation Script  
↓  
Department KPI Calculation  
↓  
Text Report Output  
↓  
CSV Report Output  

## Features

- Reads VM deployment data from CSV
- Calculates total VMs built
- Counts VM builds by department
- Generates a text summary report
- Generates a CSV department summary report
- Organizes outputs into a reports folder

## Input Data

The input file contains:

- VM Name
- Department
- Tag ID
- Requestor Email
- Build Engineer

## Output Reports

The automation generates:

- `reports/vm_summary_report.txt`
- `reports/vm_department_summary.csv`

## Skills Demonstrated

- Python scripting
- CSV processing
- Business operations automation
- KPI reporting
- File handling
- Data validation
- Operational reporting

## Business Use Case

This project simulates a VM deployment reporting workflow where infrastructure build data is collected, summarized, and converted into department-level operational metrics.

This type of automation can reduce manual reporting effort, improve consistency, and provide stakeholders with clear visibility into infrastructure deployment activity.
