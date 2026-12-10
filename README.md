# 🎧 Customer Support & SLA Performance Analytics Dashboard

An interactive, 3-page **Power BI** reporting solution analyzing **12,000,000 support ticket records** across a 16-year timeline (**2010–2025**) to monitor resolution speed, Service Level Agreement (SLA) compliance, customer satisfaction (**CSAT**), and regional workload surges.

---

## 1. Purpose
Customer support and IT service leaders often struggle to spot SLA bottlenecks before customer satisfaction drops. This dashboard transforms 12 million raw ticket logs into a self-service operational hub so managers can:
* Track ticket volume, resolution speed, and SLA breach rates dynamically across categories, queues, channels, and regions.
* Evaluate how slower resolution times impact customer satisfaction (**CSAT**) across support queues.
* Pinpoint seasonal and day-of-week workload surges to optimize agent shift scheduling.

---

## 📈 Executive Findings & Strategic Recommendations

### Key Operational Findings
* **16-Year Baseline Performance:** Across **12.00M tickets raised (2010–2025)**, average resolution time sits at **3.51 days**, with an overall **23.33% SLA breach rate** and a **53.62% CSAT score**.
* **High-Volume & High-Risk Bottlenecks:** **Technical Issues** and **Order & Shipment** drive the highest ticket volume and breach pressure, while **Customer Service** leads queue volume at **1.68M tickets**.
* **Seasonal & Weekly Demand Surges:** The 12×7 workload heatmap reveals a pronounced **January–May peak season** (exceeding 1.2M–1.3M tickets per month) followed by a mid-year dip in June–August, with **Tuesdays** consistently recording the heaviest weekly volume (**1.97M** total tickets).
* **Geographic Concentration:** **United States (`4.1M`)**, **United Kingdom (`1.9M`)**, and **Canada (`1.4M`)** account for over 60% of total global support demand while maintaining a steady ~23.3% SLA breach rate across regions.

### Strategic Recommendations for Leadership
1. **Align Staffing Capacity with Q1–Q2 & Tuesday Peaks:** Increase agent shift coverage during January–May and schedule tier-2 triage capacity on Tuesdays to prevent backlog accumulation.
2. **Target High-Breach Categories with Automated Triage:** Introduce automated routing and proactive aging alerts for **Order & Shipment** and **Technical Issues** to reduce the **23.33% SLA breach rate**.
3. **Protect Customer Satisfaction Through Faster Resolution:** Monitor queue-level scatter trends (**Resolution Days vs. CSAT Score**) to intervene early whenever queue turnaround drifts above the **3.51-day** benchmark.

---

## 📸 Complete 3-Page Dashboard Gallery

| 1. Executive Overview | 2. Resolution & Channels |
| :---: | :---: |
| ![Overview](overview.png) | ![Resolution & Channels](resolution-channels.png) |
| **3. Region & Workload Heatmap** | **Interactive UX & Modeling Highlights** |
| ![Region & Workload](region-workload.png) | Dynamic `Metric Switcher` field parameter (`Tickets Raised`, `Avg Resolution Days`, `SLA Breach %`, `CSAT Score %`), live `PM` & `MoM %` variance KPIs, drill-down category hierarchies, and a one-click `Clear all slicers` reset. |

---

## 2. Implementation
Built end-to-end in **Python** and **Power BI Desktop** with performance optimization for 12 million rows:
* **Synthetic Data Engineering (Python):** Generated 12,000,000 realistic multi-year records (`2010–2025`) using vectorized NumPy chunking (`generate_12m_tickets_2010_2025.py`) incorporating seasonal growth trends, day-of-week weights, and conditional SLA-to-CSAT correlations.
* **Star-Schema Data Modeling & DAX:** Connected a dedicated `Dim_Date` calendar (`2010–2025`) via a `1:*` relationship, removed high-cardinality string IDs to optimize VertiPaq compression, and organized measures into `01. Core KPIs`, `02. Prior Month (PM)`, and `03. MoM Variance (%)` display folders.
* **Dynamic Visual Architecture:** Engineered a unified Deep Navy (`#0F172A`) and Warm Amber-Gold (`#F59E0B`) executive interface featuring a Field Parameter metric switcher, scatter correlation plots, and a three-stop conditional-formatted workload heatmap.

---

## 3. Business Impact
* **Protecting Customer Retention & Revenue:** Pinpointing high-breach categories and slow-resolving queues directly addresses the operational bottlenecks that drive customer dissatisfaction and churn.
* **Proactive SLA Risk Management:** Exposes seasonal and weekly demand spikes early so operations leaders can adjust capacity before SLA breaches escalate.
* **Scalable Analytics Performance:** Demonstrates efficient data modeling capable of querying and cross-filtering **12 million rows** in real time.

---

## 📂 Explore the Project
* **Full 3-Page Visual Walkthrough:** View [`Customer_Support_SLA_Dashboard.pdf`](Customer_Support_SLA_Dashboard.pdf) directly in your browser.
* **Reproducible 12M-Row Dataset Script:** Run [`Generate_12m_tickets_2010_2025.py`](Generate_12m_tickets_2010_2025.py) in Python (`pandas`, `numpy`) to generate the full 12,000,000-row dataset locally.
* **Power BI Report:** Open this link to view (https://app.powerbi.com/groups/cce47b3c-e809-4d42-85d8-a4e2b1a263de/reports/f3a19f33-76c0-45ce-8d65-c80d84b2dffe/635dc655bf3eea044b18?ctid=e4c189ca-42da-4df6-9978-e27409a4d18a&experience=power-bi)
