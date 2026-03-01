
# Project - CASB: SaaS Visibility & Risk Analysis


A lightweight, SaaS-native Cloud Access Security Broker (CASB) demonstration. This system provides security teams with deep visibility into Shadow IT by ingesting identity logs, discovering unsanctioned apps, and applying explainable risk scoring to automate governance.


# Overview -

In the modern enterprise,Shadow IT (unauthorized SaaS usage) creates massive blind spots. This project demonstrates how a CASB can bridge that gap by transforming raw access logs into actionable compliance insights.

# The Problem -
Security teams often lack visibility into which SaaS applications employees are using, leading to:
* Data Leakage:Sensitive info stored in unvetted "free" tools.
* Identity Risks: Reused passwords and lack of MFA on unsanctioned apps.
* Compliance Gaps: Failure to meet GDPR/SOC2 requirements due to unknown data processors.

# The Solution
This Mini-CASB automates the discovery and risk assessment lifecycle:
1.  Ingestion:  Consumes generated logs , however can be used to fetch IDS,proxy logs.
2.  Discovery: Identifies specific SaaS platforms .
3.  Enrichment: Pulls metadata (Security classification, Data retention).
4.  Risk Scoring:Calculates a 1-100 score based on security posture and usage context.
5.  Compliance: Generates automated reports for compliance audits.


# Dashboard Preview:-

| SaaS Visibility Map | Risk Distribution |

| ![Dashboard 1](screenshots/dashboard.png) | ![Dashboard 2](screenshots/Riskclassification.png) | 
| Visualizing discovered apps across departments. | Explainable risk scores for sanctioned vs unsanctioned apps. 
# Access the Images at screenshot Folder.


 # Key Features -

* Explainable Risk Scoring:Unlike "black-box" systems,this scoring engine breaks down *why* an app is risky.
* SaaS Metadata Enrichment: Automatically fetches security posture data for common SaaS applications.
* dentity-Centric Analysis:Maps app usage directly to user identities and roles.
* Compliance Mapping:Instantly flags apps that violate specific GDPR or SOC2controls.


 # Installation & Build -

  Prerequisites - 
* Python 3.9+

 # Steps :-

1. Clone the repository:
          ```bash
          git clone https://github.com/Malkitgahlawat/SaaS-Sentinel-IQ.git
          cd Saas-Sentinel-IQ           

2 Set up Virtual Environment:
		``bash  
    python3 -m venv venv
		source venv/bin/activate
    
3  Install Dependencies:
	``bash
	pip install -r requirements.txt
  
4 Run the Dashboard: 
``bash 
 python app.py
 Access at http://localhost:8050 

# Governance & Compliance-
The system automatically checks discovered apps against:
	•	SOC2 Type II Availability
	•	GDPR Data Residency

# Contributing-
Found a bug or want to add a new SaaS signature?: 
	1	Fork the Project.
	2	Create your Feature Branch (git checkout -b feature/AmazingFeature).
	3	Commit your Changes (git commit -m 'Add some AmazingFeature').
	4	Push to the Branch (git push origin feature/AmazingFeature).
	5	Open a Pull Request.
