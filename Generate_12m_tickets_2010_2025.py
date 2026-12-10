import time
import numpy as np
import pandas as pd

start_time = time.time()
np.random.seed(42)

total_rows = 12_000_000
chunk_size = 2_000_000
output_csv = "customer_support_12M_tickets_2010_2025.csv"

all_dates = pd.date_range(start="2010-01-01", end="2025-12-31", freq="D")

month_weights = {
    1: 1.35, 2: 1.25, 3: 1.35, 4: 1.30, 5: 1.25, 6: 0.80,
    7: 0.85, 8: 0.80, 9: 0.85, 10: 0.90, 11: 0.85, 12: 0.90
}
dow_weights = {0: 1.05, 1: 1.15, 2: 0.95, 3: 1.02, 4: 1.05, 5: 0.90, 6: 0.88}

year_weights = np.linspace(0.65, 1.35, len(all_dates))
date_probs = np.array([month_weights[d.month] * dow_weights[d.dayofweek] for d in all_dates]) * year_weights
date_probs /= date_probs.sum()
date_strings = all_dates.strftime("%Y-%m-%d").to_numpy()

categories_map = {
    "Order & Shipment": ["Delayed Delivery", "Missing Item", "Damaged Package", "Tracking Issue"],
    "Technical Issues": ["App Crash", "Login Failure", "Sync Error", "API Timeout"],
    "Billing & Payments": ["Double Charge", "Refund Delay", "Invoice Request", "Payment Declined"],
    "User & Account": ["Password Reset", "Profile Update", "2FA Lockout", "Account Closure"],
    "Product & Features": ["Feature Request", "How-To Guide", "Compatibility", "Bug Report"],
    "Customer Support": ["General Feedback", "Policy Question", "Escalation Request", "Account Review"],
    "Sales & Marketing": ["Pricing Inquiry", "Demo Request", "Promo Code", "Plan Upgrade"],
    "IT & Infrastructure": ["VPN Access", "Server Latency", "Hardware Request", "Network Drop"],
    "Training & HR": ["Onboarding", "Policy Clarification", "Benefits Access", "Training Portal"],
    "Digital & Online": ["Website Error", "Broken Link", "Mobile UI", "Checkout Bug"],
    "Specialized Topics": ["Compliance Audit", "Custom Integration", "Enterprise SLA", "Security Review"],
    "Other": ["Miscellaneous", "Vendor Inquiry", "General Routing", "Unclassified"]
}
cat_names = np.array(list(categories_map.keys()))
cat_probs = [0.12, 0.14, 0.11, 0.10, 0.10, 0.09, 0.08, 0.07, 0.06, 0.06, 0.04, 0.03]
sub_matrix = np.array([categories_map[c] for c in cat_names])

queues = np.array([
    "General Inquiry", "Human Resources", "Customer Service", "Billing and Payments",
    "Sales and Pre-Sales", "Product Support", "Returns and Exchanges",
    "IT Support", "Technical Support", "Service Outages and Maintenance"
])
queue_probs = [0.13, 0.08, 0.14, 0.11, 0.09, 0.12, 0.09, 0.09, 0.09, 0.06]

ticket_types = np.array(["Incident", "Request", "Problem", "Change"])
type_probs = [0.35, 0.30, 0.20, 0.15]

priorities = np.array(["Medium", "Low", "High"])
priority_probs = [0.48, 0.32, 0.20]

channels = np.array(["Email", "Call Center", "Chatbot"])
channel_probs = [0.40, 0.35, 0.25]

countries = np.array(["United States", "United Kingdom", "Canada", "Germany", "Kenya", "Australia", "India", "South Africa"])
country_probs = [0.34, 0.16, 0.12, 0.10, 0.09, 0.08, 0.06, 0.05]

for start_idx in range(0, total_rows, chunk_size):
    n = min(chunk_size, total_rows - start_idx)
    
    date_idx = np.random.choice(len(all_dates), size=n, p=date_probs)
    created_dt = all_dates[date_idx]
    
    cat_idx = np.random.choice(len(cat_names), size=n, p=cat_probs)
    primary_cat = cat_names[cat_idx]
    sub_idx = np.random.randint(0, 4, size=n)
    sub_cat = sub_matrix[cat_idx, sub_idx]
    
    queue = np.random.choice(queues, size=n, p=queue_probs)
    t_type = np.random.choice(ticket_types, size=n, p=type_probs)
    prio = np.random.choice(priorities, size=n, p=priority_probs)
    chan = np.random.choice(channels, size=n, p=channel_probs)
    ctry = np.random.choice(countries, size=n, p=country_probs)
    
    breach_prob = np.full(n, 0.18, dtype=np.float32)
    breach_prob = np.where(cat_idx == 0, 0.50, breach_prob)
    breach_prob = np.where(cat_idx == 10, 0.38, breach_prob)
    breach_prob = np.where(prio == "High", breach_prob * 0.55, breach_prob)
    breach_prob = np.where(prio == "Medium", breach_prob * 1.25, breach_prob)
    breach_prob = np.clip(breach_prob, 0.05, 0.85)
    
    breached_flag = np.random.rand(n) < breach_prob
    sla_breached = np.where(breached_flag, "Yes", "No")
    
    res_days = np.where(
        breached_flag,
        np.round(np.random.uniform(4.5, 8.5, size=n), 2),
        np.round(np.random.uniform(1.0, 4.2, size=n), 2)
    )
    resolved_dt = created_dt + pd.to_timedelta(np.rint(res_days).astype(np.int64), unit="D")
    
    csat = np.round(np.clip(68 - (res_days * 4.1) + np.random.normal(0, 12, size=n), 10, 100), 1)
    sentiment = np.select(
        [csat >= 75, csat >= 60, csat >= 45, csat >= 30],
        ["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied"],
        default="Very Dissatisfied"
    )
    sentiment = np.where(np.random.rand(n) < 0.08, "No Feedback", sentiment)
    
    ticket_ids = "TCK-" + pd.Series(np.arange(10000001 + start_idx, 10000001 + start_idx + n)).astype(str)
    
    chunk_df = pd.DataFrame({
        "Ticket_ID": ticket_ids,
        "Created_Date": date_strings[date_idx],
        "Resolved_Date": resolved_dt.strftime("%Y-%m-%d"),
        "Resolution_Days": res_days,
        "SLA_Breached": sla_breached,
        "CSAT_Score": csat,
        "Customer_Sentiment": sentiment,
        "Ticket_Type": t_type,
        "Priority": prio,
        "Primary_Category": primary_cat,
        "Sub_Category": sub_cat,
        "Queue": queue,
        "Channel": chan,
        "Country": ctry
    })
    
    mode = "w" if start_idx == 0 else "a"
    header = (start_idx == 0)
    chunk_df.to_csv(output_csv, mode=mode, header=header, index=False)
    print(f"Written {start_idx + n:,} / {total_rows:,} rows...")

print(f"Completed 12,000,000 rows (2010–2025) in {time.time() - start_time:.1f} seconds!")
