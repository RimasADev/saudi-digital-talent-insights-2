import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Saudi Jobs Dashboard", page_icon="💜", layout="wide")

# ---------- Design ----------
PURPLE = "#a855f7"
COLORS = {"Male": "#8b5cf6", "Female": "#f472b6", "Total": "#c4b5fd"}
SEQ = ["#a855f7", "#f472b6", "#60a5fa", "#34d399", "#fbbf24", "#c4b5fd"]
ICT = "Communication and Information Technology"
EDU_ORDER = ["Upper secondary education", "Short-cycle tertiary education",
             "Bachelor’s or equivalent level", "Master’s or equivalent level",
             "Doctoral or equivalent level"]
EDU_LABELS = dict(zip(EDU_ORDER, ["Secondary", "Diploma", "Bachelor", "Master", "PhD"]))

st.markdown("""
<style>
.block-container {padding-top: 3.5rem; max-width: 1200px;}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] {display: none;}
[data-testid="stButtonGroup"] button {background: #15111f; border: 1px solid #2a2040; color: #c9bfdc; padding: .4rem 1.1rem;}
[data-testid="stButtonGroup"] button[kind$="Active"] {background: linear-gradient(90deg,#7c3aed,#a855f7); border-color: #a855f7; color: #fff;}
.hero {
  padding: 2.2rem 2.4rem; border-radius: 22px; margin-bottom: 1.6rem;
  background: radial-gradient(900px 300px at 90% -20%, rgba(168,85,247,.45), transparent 60%),
              linear-gradient(135deg, #1a1030 0%, #0d0916 70%);
  border: 1px solid #2e2148;
}
.hero .eyebrow {color: #c084fc; font-size: .78rem; font-weight: 700; letter-spacing: .14em; text-transform: uppercase;}
.hero h1 {font-size: 2.7rem; line-height: 1.1; margin: .4rem 0 .6rem; font-weight: 800;
  background: linear-gradient(90deg, #ffffff 0%, #e9d5ff 45%, #c084fc 100%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
.hero p {color: #b9b0cc; font-size: 1.05rem; max-width: 720px; margin: 0;}
.chips {margin-top: 1rem;}
.chip {display: inline-block; padding: .25rem .75rem; margin: 0 .4rem .4rem 0; border-radius: 999px;
  border: 1px solid #3b2a5c; color: #d8c8f5; font-size: .8rem; background: rgba(168,85,247,.08);}
.kpi {background: #15111f; border: 1px solid #2a2040; border-radius: 18px; padding: 1.1rem 1.2rem; min-height: 150px;
  transition: border-color .2s, transform .2s;}
.kpi:hover {border-color: #a855f7; transform: translateY(-2px);}
.kpi .label {color: #a99cc4; font-size: .8rem; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;}
.kpi .value {font-size: 2rem; font-weight: 800; color: #fff; margin: .2rem 0;}
.kpi .delta {font-size: .8rem; font-weight: 600; padding: .15rem .55rem; border-radius: 999px; display: inline-block;}
.good {color: #4ade80; background: rgba(74,222,128,.1);}
.bad {color: #fb7185; background: rgba(251,113,133,.1);}
.insight {background: linear-gradient(180deg, rgba(168,85,247,.12), rgba(168,85,247,.02));
  border: 1px solid #2e2148; border-left: 4px solid #a855f7; border-radius: 14px; padding: 1rem 1.2rem; min-height: 150px;}
.insight .num {font-size: 1.5rem; font-weight: 800; color: #e9d5ff;}
.insight .txt {color: #c9bfdc; font-size: .92rem; margin-top: .2rem;}
.section {font-size: 1.35rem; font-weight: 800; margin: 1.6rem 0 .6rem;}
.stTabs [role="tablist"] {gap: .5rem; border-bottom: none !important; box-shadow: none !important;}
.stTabs [role="tab"] {background: #15111f; border-radius: 999px; padding: .45rem 1.2rem !important;
  border: 1px solid #2a2040 !important; color: #c9bfdc;}
.stTabs [role="tab"][aria-selected="true"] {background: linear-gradient(90deg,#7c3aed,#a855f7); border-color: #a855f7 !important; color: #fff;}
.stTabs [role="tab"][aria-selected="true"] p {color: #fff; font-weight: 700;}
.stTabs [role="tab"]::after, .stTabs [role="tablist"]::after {display: none !important;}
.footer {margin-top: 3rem; padding-top: 1.2rem; border-top: 1px solid #241b36; color: #8e83a6; font-size: .85rem;}
.footer a {color: #c084fc; text-decoration: none;}
</style>
""", unsafe_allow_html=True)


# ---------- Data ----------
@st.cache_data
def load_data():
    return pd.read_csv("labor_market_clean.csv")


df = load_data()


def get_table(keywords, **filters):
    d = df[df["Table_Title"].str.contains(keywords, regex=True)]
    for col, val in filters.items():
        d = d[d[col] == val]
    return d


def style(fig, height=420):
    fig.update_layout(height=height, margin=dict(l=10, r=10, t=56, b=10),
                      template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      font=dict(color="#d9d2e9"), title_font=dict(size=16, color="#ffffff"),
                      legend_title_text="", hovermode="x unified",
                      hoverlabel=dict(bgcolor="#1a1030", bordercolor="#a855f7"))
    fig.update_xaxes(gridcolor="rgba(168,85,247,0.08)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(168,85,247,0.12)", zeroline=False)
    return fig


def kpi_card(label, value, delta, good):
    cls = "good" if good else "bad"
    return (f'<div class="kpi"><div class="label">{label}</div>'
            f'<div class="value">{value}</div><span class="delta {cls}">{delta}</span></div>')


# ---------- Hero ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">Saudi Labour Market · Official GASTAT data</div>
  <h1>Saudi Jobs Dashboard</h1>
  <p>Who is working, who is looking for work, and what each degree pays. Quarterly data from 2021 to 2026
  in one interactive view. </p>
  <div class="chips"><span class="chip">Unemployment</span><span class="chip">Participation</span>
  <span class="chip">Fields of study</span><span class="chip">Wages</span></div>
</div>
""", unsafe_allow_html=True)

# ---------- Filters (buttons on the page) ----------
f1, f2, _ = st.columns([1.3, 1.3, 1])
with f1:
    nationality = st.segmented_control("Nationality", ["Saudi", "Non Saudi", "Total"], default="Saudi", key="nat")
with f2:
    sexes = st.segmented_control("Sex", ["Male", "Female", "Total"], selection_mode="multi",
                                 default=["Male", "Female", "Total"], key="sex")
nationality = nationality or "Saudi"
if not sexes:
    st.warning("Please select at least one option under **Sex**.")
    st.stop()
st.caption(f"Showing **{nationality}** · Source: GASTAT – Labour Market Statistics, 2021–2026")

# ---------- KPIs ----------
unemp_q = get_table("quarterly unemployment rate", Nationality=nationality, Sex="Total").sort_values("Category")
lfpr_q = get_table("quarterly labor force participation", Nationality=nationality, Sex="Total").sort_values("Category")
spec = get_table("unemployment rate for holders", Nationality=nationality)
wages = get_table("wages.*education", Nationality=nationality)

last_q, prev_q = unemp_q["Category"].iloc[-1], unemp_q["Category"].iloc[-5]
latest_year = int(spec["File_Year"].max())


def kpi(series_df, period, prev_period):
    s = series_df.set_index("Category")["Value"]
    return s.get(period), s.get(period) - s.get(prev_period)


u, du = kpi(unemp_q, last_q, prev_q)
p, dp = kpi(lfpr_q, last_q, prev_q)
ict = spec[(spec["Category"] == ICT) & (spec["Sex"] == "Total")].set_index("File_Year")["Value"]
bach = wages[(wages["Category"] == EDU_ORDER[2]) & (wages["Sex"] == "Total")].set_index("File_Year")["Value"]
ict_now, ict_d = ict[latest_year], ict[latest_year] - ict[latest_year - 1]
wage_now, wage_d = bach[latest_year], (bach[latest_year] / bach[latest_year - 1] - 1) * 100

k1, k2, k3, k4 = st.columns(4)
k1.markdown(kpi_card(f"Unemployment rate · {last_q}", f"{u:.1f}%", f"{du:+.1f} pts YoY", du <= 0), unsafe_allow_html=True)
k2.markdown(kpi_card(f"Participation rate · {last_q}", f"{p:.1f}%", f"{dp:+.1f} pts YoY", dp >= 0), unsafe_allow_html=True)
k3.markdown(kpi_card(f"ICT graduates unemployment · {latest_year}", f"{ict_now:.1f}%", f"{ict_d:+.1f} pts YoY", ict_d <= 0), unsafe_allow_html=True)
k4.markdown(kpi_card(f"Avg wage, Bachelor · {latest_year}", f"{wage_now:,.0f} SAR", f"{wage_d:+.1f}% YoY", wage_d >= 0), unsafe_allow_html=True)

# ---------- Key insights ----------
st.markdown('<div class="section">✨ Key insights</div>', unsafe_allow_html=True)
first_q = unemp_q["Category"].iloc[0]
u_first = unemp_q.set_index("Category")["Value"][first_q]
ranked = spec[(spec["File_Year"] == latest_year) & (spec["Sex"] == "Total") &
              (spec["Category"] != "Unknown programs")].sort_values("Value", ascending=False).reset_index(drop=True)
ict_rank = int(ranked.index[ranked["Category"] == ICT][0]) + 1 if ICT in ranked["Category"].values else None
sec = wages[(wages["Category"] == EDU_ORDER[0]) & (wages["Sex"] == "Total")].set_index("File_Year")["Value"]
premium = (bach[latest_year] / sec[latest_year] - 1) * 100 if latest_year in sec.index else None

i1, i2, i3 = st.columns(3)
i1.markdown(f'<div class="insight"><div class="num">{u_first:.1f}% → {u:.1f}%</div>'
            f'<div class="txt">Unemployment from {first_q} to {last_q}.</div></div>', unsafe_allow_html=True)
if ict_rank:
    rank_txt = "the highest" if ict_rank == 1 else f"#{ict_rank} highest"
    i2.markdown(f'<div class="insight"><div class="num">{ict_now:.1f}%</div>'
                f'<div class="txt">ICT graduates have {rank_txt} unemployment rate of all fields of study in {latest_year}.</div></div>',
                unsafe_allow_html=True)
if premium is not None:
    i3.markdown(f'<div class="insight"><div class="num">+{premium:.0f}%</div>'
                f'<div class="txt">A bachelor\'s degree pays more per month than secondary school ({latest_year}).</div></div>',
                unsafe_allow_html=True)

st.markdown('<div class="section">Explore the data</div>', unsafe_allow_html=True)
tab1, tab2, tab3, tab4 = st.tabs(["Trends", "Fields of study", "Wages", "All tables"])

# ---------- Trends ----------
with tab1:
    metric = st.radio("Indicator", ["Unemployment rate", "Participation rate"], horizontal=True)
    kw = "quarterly unemployment rate" if metric == "Unemployment rate" else "quarterly labor force participation"
    d = get_table(kw, Nationality=nationality)
    d = d[d["Sex"].isin(sexes)].sort_values("Category")
    fig = px.line(d, x="Category", y="Value", color="Sex", markers=True, color_discrete_map=COLORS,
                  labels={"Category": "Quarter", "Value": "%"},
                  title=f"{metric} by quarter · {nationality}")
    fig.update_traces(line=dict(width=3), marker=dict(size=7))
    st.plotly_chart(style(fig), width="stretch")

    gap = d.pivot_table(index="Category", columns="Sex", values="Value")
    if {"Male", "Female"} <= set(gap.columns):
        gap["Gap (F − M)"] = gap["Female"] - gap["Male"]
        fig = px.bar(gap.reset_index(), x="Category", y="Gap (F − M)",
                     title="Gender gap (Female − Male, percentage points)",
                     labels={"Category": "Quarter"}, color_discrete_sequence=["#f472b6"])
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(style(fig, 320), width="stretch")

# ---------- Fields of study ----------
with tab2:
    years = sorted(spec["File_Year"].unique())
    c1, c2 = st.columns([1, 2])
    with c1:
        year = st.select_slider("Year (Q2)", options=years, value=years[-1])
        sex_one = st.radio("Sex", ["Total", "Male", "Female"], horizontal=True, key="sex_spec")
        st.caption("ICT is highlighted in pink.")
    d = (spec[(spec["File_Year"] == year) & (spec["Sex"] == sex_one) &
              (spec["Category"] != "Unknown programs")].sort_values("Value"))
    d["Highlight"] = d["Category"].eq(ICT).map({True: "ICT", False: "Other"})
    fig = px.bar(d, x="Value", y="Category", orientation="h", color="Highlight", text_auto=".1f",
                 color_discrete_map={"ICT": "#f472b6", "Other": "#7c3aed"},
                 labels={"Value": "Unemployment rate (%)", "Category": ""},
                 title=f"Unemployment by field of study · {sex_one}, Q2 {year}")
    fig.update_layout(showlegend=False, hovermode="closest")
    with c2:
        st.plotly_chart(style(fig, 460), width="stretch")

    fields = sorted(spec["Category"].unique())
    chosen = st.multiselect("Compare fields over time", fields,
                            default=[ICT, "Business, Management and Law", "Engineering, manufacturing and Building"])
    d = spec[spec["Category"].isin(chosen) & (spec["Sex"] == sex_one)].sort_values("File_Year")
    fig = px.line(d, x="File_Year", y="Value", color="Category", markers=True, color_discrete_sequence=SEQ,
                  labels={"File_Year": "Year (Q2)", "Value": "%"},
                  title="Unemployment rate trend by field")
    fig.update_traces(line=dict(width=3), marker=dict(size=7))
    fig.update_xaxes(dtick=1)
    st.plotly_chart(style(fig), width="stretch")

# ---------- Wages ----------
with tab3:
    years_w = sorted(wages["File_Year"].unique())
    year_w = st.select_slider("Year (Q2)", options=years_w, value=years_w[-1], key="year_w")
    d = wages[(wages["File_Year"] == year_w) & wages["Category"].isin(EDU_ORDER) & wages["Sex"].isin(sexes)].copy()
    d["Education"] = pd.Categorical(d["Category"].map(EDU_LABELS), list(EDU_LABELS.values()), ordered=True)
    d = d.sort_values("Education")
    fig = px.bar(d, x="Education", y="Value", color="Sex", barmode="group", color_discrete_map=COLORS,
                 text_auto=",.0f", labels={"Value": "SAR / month", "Education": ""},
                 title=f"Average monthly wage by education · Q2 {year_w}")
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(style(fig), width="stretch")

    d = wages[wages["Category"].isin(EDU_ORDER) & (wages["Sex"] == "Total")].copy()
    d["Education"] = d["Category"].map(EDU_LABELS)
    fig = px.line(d.sort_values("File_Year"), x="File_Year", y="Value", color="Education", markers=True,
                  color_discrete_sequence=SEQ, labels={"File_Year": "Year (Q2)", "Value": "SAR / month"},
                  title="Average wage trend by education (Total)")
    fig.update_traces(line=dict(width=3), marker=dict(size=7))
    fig.update_xaxes(dtick=1)
    st.plotly_chart(style(fig), width="stretch")

# ---------- All tables ----------
with tab4:
    titles = sorted(df["Table_Title"].unique())
    st.caption(f"Browse any of the {len(titles)} GASTAT tables and download the data.")
    title = st.selectbox("Table", titles)
    d = df[(df["Table_Title"] == title) & (df["Nationality"] == nationality) & df["Sex"].isin(sexes)]
    if d.empty:
        available = ", ".join(df.loc[df["Table_Title"] == title, "Nationality"].unique())
        st.info(f"This table is only available for: {available}. Change the nationality filter at the top.")
    else:
        if d["Quarter"].isna().all():
            yrs = sorted(d["File_Year"].unique())
            y = st.select_slider("Year (Q2)", options=yrs, value=yrs[-1], key="year_x")
            d = d[d["File_Year"] == y]
        breakdowns = d["Column_Breakdown"].unique()
        if len(breakdowns) > 1:
            b = st.selectbox("Breakdown", breakdowns)
            d = d[d["Column_Breakdown"] == b]
        unit = d["Unit"].iloc[0] if len(d) else ""
        if len(d):
            if d["Quarter"].notna().all():
                fig = px.line(d.sort_values("Category"), x="Category", y="Value", color="Sex", markers=True,
                              color_discrete_map=COLORS, labels={"Category": "", "Value": unit})
            else:
                fig = px.bar(d, x="Value", y="Category", color="Sex", barmode="group", orientation="h",
                             color_discrete_map=COLORS, labels={"Category": "", "Value": unit})
                fig.update_layout(height=max(400, 30 * d["Category"].nunique()), hovermode="closest")
            st.plotly_chart(style(fig, fig.layout.height or 420), width="stretch")
            table = d.pivot_table(index="Category", columns="Sex", values="Value", sort=False)
            st.dataframe(table, width="stretch")
            st.download_button("Download CSV", d.to_csv(index=False).encode("utf-8-sig"),
                               file_name="table.csv", mime="text/csv")
        else:
            st.info("No data for this selection.")

# ---------- Footer ----------
st.markdown("""
<div class="footer">
  Built by <b>Rimas Abdulrhman</b> ·
  <a href="https://github.com/RimasADev/saudi-digital-talent-insights-2" target="_blank">GitHub</a> ·
  <a href="https://www.linkedin.com/in/rimas-abdulrhman-a0018a3b6" target="_blank">LinkedIn</a><br>
  Data: General Authority for Statistics (GASTAT), Labour Market Statistics. Figures are survey-based estimates.
</div>
""", unsafe_allow_html=True)
