# backend/query.py
import pandas as pd
import os

PARQUET_PATH = r'C:\Users\jbens\OneDrive\Desktop\automated-report-generator\data\processed\contracts_clean.parquet'

def load_data():
    print("Loading contract data...")
    df = pd.read_parquet(PARQUET_PATH)
    print(f"  Loaded {len(df):,} records")
    return df

# Load once at startup
df = load_data()

def get_summary_stats():
    return {
        'total_contracts': len(df),
        'total_obligated': df['Obligated Amount'].sum(),
        'avg_contract_value': df['Obligated Amount'].mean(),
        'unique_agencies': df['Agency'].nunique(),
        'unique_contractors': df['Contractor'].nunique(),
        'high_risk_count': len(df[df['Risk Flag'] == 'HIGH']),
    }

def get_top_agencies(n=10):
    return df.groupby('Agency')['Obligated Amount'].sum()\
             .sort_values(ascending=False)\
             .head(n)\
             .reset_index()\
             .rename(columns={'Obligated Amount': 'Total_Obligated'})\
             .to_dict(orient='records')

def get_top_contractors(n=10):
    return df.groupby('Contractor')['Obligated Amount'].sum()\
             .sort_values(ascending=False)\
             .head(n)\
             .reset_index()\
             .rename(columns={'Obligated Amount': 'Total_Obligated'})\
             .to_dict(orient='records')

def get_agency_detail(agency_name: str):
    agency_df = df[df['Agency'].str.contains(agency_name, case=False, na=False)]
    if agency_df.empty:
        return None
    return {
        'agency': agency_name,
        'total_contracts': len(agency_df),
        'total_obligated': agency_df['Obligated Amount'].sum(),
        'avg_contract_value': agency_df['Obligated Amount'].mean(),
        'high_risk_count': len(agency_df[agency_df['Risk Flag'] == 'HIGH']),
        'top_contractors': agency_df.groupby('Contractor')['Obligated Amount']\
                           .sum().sort_values(ascending=False)\
                           .head(5).reset_index()\
                           .rename(columns={'Obligated Amount': 'Total_Obligated'})\
                           .to_dict(orient='records'),
        'top_industries': agency_df.groupby('Industry')['Obligated Amount']\
                          .sum().sort_values(ascending=False)\
                          .head(5).reset_index()\
                          .rename(columns={'Obligated Amount': 'Total_Obligated'})\
                          .to_dict(orient='records'),
    }

def get_contractor_detail(contractor_name: str):
    contractor_df = df[df['Contractor'].str.contains(
        contractor_name, case=False, na=False
    )]
    if contractor_df.empty:
        return None
    return {
        'contractor': contractor_name,
        'total_contracts': len(contractor_df),
        'total_obligated': contractor_df['Obligated Amount'].sum(),
        'avg_contract_value': contractor_df['Obligated Amount'].mean(),
        'agencies_served': contractor_df['Agency'].nunique(),
        'top_agencies': contractor_df.groupby('Agency')['Obligated Amount']\
                        .sum().sort_values(ascending=False)\
                        .head(5).reset_index()\
                        .rename(columns={'Obligated Amount': 'Total_Obligated'})\
                        .to_dict(orient='records'),
    }

def get_risk_summary():
    return df.groupby('Risk Flag')['Obligated Amount']\
             .agg(['count', 'sum'])\
             .reset_index()\
             .rename(columns={'count': 'Contract_Count', 'sum': 'Total_Obligated'})\
             .to_dict(orient='records')

def query_data_for_question(question: str) -> str:
    question_lower = question.lower()
    context_parts = []

    # Always include summary stats
    stats = get_summary_stats()
    context_parts.append(f"""
PORTFOLIO SUMMARY:
- Total Contracts: {stats['total_contracts']:,}
- Total Obligated Value: ${stats['total_obligated']:,.0f}
- Average Contract Value: ${stats['avg_contract_value']:,.0f}
- Unique Agencies: {stats['unique_agencies']}
- Unique Contractors: {stats['unique_contractors']}
- High Risk Contracts: {stats['high_risk_count']:,}
""")

    # Agency questions
    if any(word in question_lower for word in ['agency', 'agencies', 'department', 'spending']):
        agencies = get_top_agencies(10)
        agency_text = "\n".join([
            f"  {i+1}. {a['Agency']}: ${a['Total_Obligated']:,.0f}"
            for i, a in enumerate(agencies)
        ])
        context_parts.append(f"TOP 10 AGENCIES BY SPEND:\n{agency_text}")

    # Contractor questions
    if any(word in question_lower for word in ['contractor', 'vendor', 'company', 'winner', 'boeing', 'lockheed']):
        contractors = get_top_contractors(10)
        contractor_text = "\n".join([
            f"  {i+1}. {c['Contractor']}: ${c['Total_Obligated']:,.0f}"
            for i, c in enumerate(contractors)
        ])
        context_parts.append(f"TOP 10 CONTRACTORS BY AWARD VALUE:\n{contractor_text}")

    # Risk questions
    if any(word in question_lower for word in ['risk', 'expir', 'expiring', 'high risk']):
        risk = get_risk_summary()
        risk_text = "\n".join([
            f"  {r['Risk Flag']}: {r['Contract_Count']:,} contracts (${r['Total_Obligated']:,.0f})"
            for r in risk
        ])
        context_parts.append(f"RISK DISTRIBUTION:\n{risk_text}")

    # Specific agency lookup
    agencies_to_check = [
        'defense', 'dod', 'health', 'hhs', 'homeland', 'dhs',
        'nasa', 'energy', 'education', 'agriculture', 'commerce',
        'justice', 'state', 'treasury', 'transportation', 'veterans'
    ]
    for agency_keyword in agencies_to_check:
        if agency_keyword in question_lower:
            detail = get_agency_detail(agency_keyword)
            if detail:
                context_parts.append(f"""
AGENCY DETAIL — {detail['agency']}:
- Total Contracts: {detail['total_contracts']:,}
- Total Obligated: ${detail['total_obligated']:,.0f}
- Avg Contract Value: ${detail['avg_contract_value']:,.0f}
- High Risk Contracts: {detail['high_risk_count']:,}
""")
            break

    return "\n\n".join(context_parts)