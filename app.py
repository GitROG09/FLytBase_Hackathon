import json
from pathlib import Path

import pandas as pd
import streamlit as st


DATA_FILE = Path(
    "data/account_intelligence.json"
)


st.set_page_config(
    page_title="FlytBase GTM Intelligence",
    page_icon="✈️",
    layout="wide",
)


@st.cache_data
def load_data():

    with open(
        DATA_FILE,
        "r",
        encoding="utf-8",
    ) as file:
        return json.load(file)


data = load_data()

df = pd.DataFrame(data)


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.title("✈️ FlytBase GTM Intelligence")

st.caption(
    "AI-powered Customer Success intelligence "
    "across the Book of Business"
)


# ---------------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------------

total_accounts = len(df)

total_arr = df["arr"].sum()

at_risk = df[
    df["health"].isin(
        ["At Risk", "Watch"]
    )
]

at_risk_arr = at_risk["arr"].sum()

churned = df[
    df["category"] == "churned"
]

churned_arr = churned["arr"].sum()


# ---------------------------------------------------------
# KPI CARDS
# ---------------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Accounts",
        total_accounts,
    )

with col2:
    st.metric(
        "Total ARR",
        f"${total_arr:,.0f}",
    )

with col3:
    st.metric(
        "At-Risk / Watch ARR",
        f"${at_risk_arr:,.0f}",
    )

with col4:
    st.metric(
        "Churned ARR",
        f"${churned_arr:,.0f}",
    )


st.divider()


# ---------------------------------------------------------
# PRIORITY QUEUE
# ---------------------------------------------------------

st.subheader("🔥 Priority Accounts")

priority_order = {
    "At Risk": 0,
    "Watch": 1,
    "Healthy": 2,
    "Churned": 3,
}

priority_df = df.copy()

priority_df["priority"] = (
    priority_df["health"]
    .map(priority_order)
)

priority_df = (
    priority_df
    .sort_values(
        ["priority", "arr"],
        ascending=[True, False],
    )
)


display_df = priority_df[
    [
        "account_name",
        "health",
        "crm_health",
        "arr",
        "category",
    ]
].copy()

display_df.columns = [
    "Account",
    "AI Health",
    "CRM Health",
    "ARR",
    "Lifecycle",
]

display_df["ARR"] = display_df[
    "ARR"
].apply(
    lambda x: f"${x:,.0f}"
)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
)


# ---------------------------------------------------------
# ACCOUNT SELECTOR
# ---------------------------------------------------------

st.divider()

st.subheader("🔎 Account Intelligence")

account_names = sorted(
    df["account_name"].tolist()
)

selected_name = st.selectbox(
    "Select an account",
    account_names,
)

account = next(
    x
    for x in data
    if x["account_name"] == selected_name
)


# ---------------------------------------------------------
# ACCOUNT HEADER
# ---------------------------------------------------------

st.markdown(
    f"## {account['account_name']}"
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "AI Health",
        account["health"],
    )

with c2:
    st.metric(
        "CRM Health",
        account["crm_health"],
    )

with c3:
    st.metric(
        "ARR",
        f"${account['arr']:,.0f}",
    )

with c4:
    st.metric(
        "Lifecycle",
        account["category"].replace(
            "-",
            " "
        ).title(),
    )


# ---------------------------------------------------------
# HEALTH EXPLANATION
# ---------------------------------------------------------

st.info(
    f"**Why this health status?** "
    f"{account['health_reason']}"
)


# ---------------------------------------------------------
# ACCOUNT EXPLAINER
# ---------------------------------------------------------

st.markdown("### 💬 Ask about this account")

question = st.text_input(
    "Ask a question",
    placeholder=(
        "Why is this account at risk? "
        "What should the CSM do next?"
    ),
    key="account_question",
)

if question:

    q = question.lower()

    if (
        "why" in q
        or "risk" in q
        or "health" in q
    ):

        st.markdown("#### AI Explanation")

        st.write(
            account["health_reason"]
        )

        if account.get("evidence"):
            st.markdown("**Evidence:**")

            for item in account["evidence"]:

                if item.get("signal") == "negative":

                    st.info(
                        f"_{item['supporting_text']}_"
                    )

        if account.get("top_risks"):

            st.markdown("**Supporting risks:**")

            for risk in account["top_risks"]:
                st.markdown(
                    f"- {risk}"
                )

    elif (
        "action" in q
        or "next" in q
        or "do" in q
    ):

        st.markdown("#### Recommended Actions")

        for action in account["next_actions"]:
            st.markdown(
                f"- {action}"
            )

    elif (
        "opportun" in q
        or "growth" in q
    ):

        st.markdown("#### Opportunities")

        if account["opportunities"]:

            for opportunity in account[
                "opportunities"
            ]:
                st.markdown(
                    f"- {opportunity}"
                )

        else:
            st.write(
                "No opportunities detected "
                "from the available evidence."
            )

    else:

        st.info(
            "Try asking about the account's "
            "risk, health, opportunities, "
            "or next actions."
        )


# ---------------------------------------------------------
# THREE COLUMNS
# ---------------------------------------------------------

risk_col, opp_col, action_col = st.columns(3)


with risk_col:

    st.markdown("### 🔴 Risks")

    if account["top_risks"]:

        for risk in account["top_risks"]:
            st.markdown(
                f"- {risk}"
            )

    else:
        st.write(
            "No significant risks detected."
        )


with opp_col:

    st.markdown("### 🟢 Opportunities")

    if account["opportunities"]:

        for opportunity in account[
            "opportunities"
        ]:
            st.markdown(
                f"- {opportunity}"
            )

    else:
        st.write(
            "No opportunities detected."
        )


with action_col:

    st.markdown("### ⚡ Next Actions")

    for action in account[
        "next_actions"
    ]:

        st.markdown(
            f"- {action}"
        )


# ---------------------------------------------------------
# RELATIONSHIP / RENEWAL
# ---------------------------------------------------------

st.divider()

c1, c2 = st.columns(2)

with c1:

    st.markdown(
        "### 👥 Stakeholders"
    )

    st.write(
        account.get(
            "stakeholder_summary",
            "No stakeholder evidence detected.",
        )
        or "No stakeholder evidence detected."
    )


with c2:

    st.markdown(
        "### 🔄 Renewal"
    )

    st.write(
        account.get(
            "renewal_status",
            "No renewal signal detected.",
        )
    )


# ---------------------------------------------------------
# EVIDENCE
# ---------------------------------------------------------

st.divider()

st.subheader(
    "📚 Evidence & Source Grounding"
)

evidence = account.get(
    "evidence",
    [],
)

if evidence:

    for index, item in enumerate(
        evidence,
        start=1,
    ):

        with st.expander(
            f"{index}. {item['evidence_type'].title()} — "
            f"{item['claim']}"
        ):

            st.markdown(
                f"**Signal:** {item['signal']}"
            )

            if item.get("severity"):
                st.markdown(
                    f"**Severity:** {item['severity']}"
                )

            st.markdown(
                "**Source:** "
                f"`{item['source_file']}`"
            )

            st.markdown(
                "**Evidence:**"
            )

            st.info(
                item["supporting_text"]
            )

            st.caption(
                f"Confidence: "
                f"{item['confidence']:.2f}"
            )

else:

    st.write(
        "No evidence available."
    )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "Generated from FlytBase Book of Business data "
    "using evidence-grounded AI analysis."
)