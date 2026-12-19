
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
from pathlib import Path

# ==================================================
# PAGE SETTINGS
# ==================================================

st.set_page_config(
    page_title="GROW MATE | Business Intelligence Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# BACKEND CONFIGURATION
# ==================================================

API_BASE_URL = "http://localhost:5000"

def api_request(method, endpoint, **kwargs):
    """Send requests to the Node.js backend."""
    try:
        response = requests.request(
            method,
            f"{API_BASE_URL}{endpoint}",
            timeout=120,
            **kwargs
        )

        try:
            result = response.json()
        except ValueError:
            result = {"message": response.text}

        if response.ok:
            return result

        st.error("Something went wrong. Please try again.")

        return None

    except requests.exceptions.ConnectionError:
        st.error("We couldn't complete that action. Please try again shortly.")
        return None

    except requests.exceptions.Timeout:
        st.error("This is taking longer than expected. Please try again.")
        return None

    except requests.exceptions.RequestException:
        st.error("Something went wrong. Please try again.")
        return None


def load_businesses():
    """Retrieve saved businesses from Supabase through Node.js."""
    result = api_request("GET", "/api/business")

    if result:
        return result.get("data", [])

    return []


def run_competitor_analysis(business_id):
    """Trigger the Python competitor agent through Node.js."""
    return api_request(
        "POST",
        f"/api/business/{business_id}/competitor-analysis"
    )


# ==================================================
# LOAD CSS
# ==================================================

APP_DIR = Path(__file__).parent
css_file = APP_DIR / "styles" / "main.css"

if css_file.exists():
    with open(css_file, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

# ==================================================
# SESSION STATE
# ==================================================

if "tasks" not in st.session_state:
    st.session_state.tasks = [
        {
            "Task": "Analyze competitor pricing",
            "Status": "In Progress",
            "Priority": "High"
        },
        {
            "Task": "Prepare monthly sales report",
            "Status": "Pending",
            "Priority": "Medium"
        },
        {
            "Task": "Review customer feedback",
            "Status": "Completed",
            "Priority": "Low"
        },
        {
            "Task": "Identify market opportunities",
            "Status": "Pending",
            "Priority": "High"
        }
    ]

if "business_name" not in st.session_state:
    st.session_state.business_name = "Your Business"

if "business_id" not in st.session_state:
    st.session_state.business_id = None

if "business_domain" not in st.session_state:
    st.session_state.business_domain = ""

if "business_location" not in st.session_state:
    st.session_state.business_location = ""

if "business_goal" not in st.session_state:
    st.session_state.business_goal = ""

if "quick_notes" not in st.session_state:
    st.session_state.quick_notes = []

if "competitor_report" not in st.session_state:
    st.session_state.competitor_report = None

if "saved_competitors" not in st.session_state:
    st.session_state.saved_competitors = []

if "workflow_step" not in st.session_state:
    st.session_state.workflow_step = 0

if "workflow_tasks" not in st.session_state:
    st.session_state.workflow_tasks = []

if "workflow_generated_for_business_id" not in st.session_state:
    st.session_state.workflow_generated_for_business_id = None

# ==================================================
# NAVIGATION
# ==================================================

pages = [
    "Overview",
    "Business Onboarding",
    "Dashboard",
    "AI Workflow",
    "Competitor Intelligence",
    "Business Gap Analysis",
    "Task Management",
    "Execution & Approval"
]

def navigate(page):
    st.session_state.page = page

if "page" not in st.session_state:
    st.session_state.page = "Overview"

# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:10px 0 18px 0;">
        <div style="
            color:#35D9FF;
            font-size:25px;
            font-weight:800;
            letter-spacing:1px;">
            ✦ GROW MATE
        </div>
        <div style="
            color:#EAF3FF;
            font-size:14px;
            font-weight:600;
            letter-spacing:2px;">
            INTELLIGENCE
        </div>
        <div style="
            color:#9292B8;
            font-size:10px;
            letter-spacing:1.5px;
            margin-top:7px;">
            BUSINESS EXECUTION PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### WORKSPACE")

    selected_page = st.radio(
        "Navigation",
        pages,
        key="page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### WORKSPACE STATUS")
    st.markdown("🟢 System Online")

    if st.session_state.business_id:
        st.caption(
            f"Connected business: {st.session_state.business_name}"
        )
    else:
        st.caption("No business selected")

    st.divider()
    st.caption("GROW MATE | v1.0")

# ==================================================
# HEADER
# ==================================================

st.markdown(
    "<p class='muted-text'>BUSINESS INTELLIGENCE PLATFORM</p>",
    unsafe_allow_html=True
)

# ==================================================
# 1. OVERVIEW PAGE
# ==================================================

if selected_page == "Overview":

    st.markdown("""
    <section class="nova-hero">
        <div class="nova-hero-copy">
            <div class="nova-eyebrow">
                <span class="eyebrow-spark">✦</span>
                GROW MATE / BUSINESS PARTNERSHIP &amp; GROWTH
            </div>
            <h1>Discover the market.<br>
            <span>Decode the competition.</span></h1>
            <p class="nova-hero-description">
                Two minds. One shared vision. Discover market opportunities,
                turn business insights into smart strategies and grow together.
            </p>
            <div class="nova-ready-pill">
                <span class="live-dot"></span>
                YOUR INTELLIGENCE WORKSPACE IS READY
            </div>
            <div class="nova-hero-tags">
                <span>✦ Creativity</span>
                <span>🤝 Collaboration</span>
                <span>⚡ Persistence</span>
                <span>🚀 Continuous learning</span>
            </div>
        </div>
        <div class="nova-hero-visual">
            <div class="hero-orbit orbit-one"></div>
            <div class="hero-orbit orbit-two"></div>
            <div class="hero-art-card">
                <div class="hero-art-fallback" role="img"
                aria-label="Two professional partners shaking hands">
                    <div class="professional-handshake">
                        <div class="suit-arm suit-arm-left">
                            <span class="suit-jacket"></span>
                            <span class="shirt-cuff"></span>
                        </div>
                        <div class="suit-arm suit-arm-right">
                            <span class="shirt-cuff"></span>
                            <span class="suit-jacket"></span>
                        </div>
                        <span class="yellow-handshake">🤝</span>
                    </div>
                    <div class="hero-fallback-title"></div>
                </div>
                <div class="handshake-glow"></div>
                <div class="coin-rain">
                    <span>🪙</span><span>🪙</span>
                    <span>🪙</span><span>🪙</span>
                    <span>🪙</span><span>🪙</span>
                    <span>🪙</span><span>🪙</span>
                </div>
                <div class="grow-mate-label">
                    GROW MATE
                    <span>✦ PARTNERSHIP IN ACTION</span>
                </div>
            </div>
            <div class="floating-chip chip-chart">
                📊 <span>Market insights</span>
            </div>
            <div class="floating-chip chip-ai">
                🤖 <span>AI assistant</span>
            </div>
            <div class="floating-chip chip-growth">
                ↗ <span>Growth detected</span>
            </div>
            <div class="hero-spark spark-a">✦</div>
            <div class="hero-spark spark-b">✧</div>
        </div>
    </section>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="team-strengths">
        <div class="team-strengths-heading">THE GROW MATE DNA</div>
        <div class="team-strengths-items">
            <span><b>✦</b> Creativity</span>
            <span><b>↗</b> Collaboration</span>
            <span><b>◎</b> Persistence</span>
            <span><b>⚡</b> Continuous learning</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # QUICK NOTES

    st.markdown(
        "<div class='quick-notes-heading'>YOUR QUICK NOTES</div>",
        unsafe_allow_html=True
    )

    with st.expander("＋ Add or view your project notes"):

        with st.form(
            "grow_mate_quick_note_form",
            clear_on_submit=True
        ):

            note_title = st.text_input(
                "Note title",
                placeholder="e.g. Ideas for the next presentation"
            )

            note_body = st.text_area(
                "Your note",
                placeholder="Write an idea, reminder or task..."
            )

            save_note = st.form_submit_button(
                "Save note",
                use_container_width=True
            )

            if save_note:

                if note_title.strip() or note_body.strip():

                    st.session_state.quick_notes.append({
                        "title": note_title.strip() or "Untitled note",
                        "body": note_body.strip()
                    })

                    st.success("Your note has been saved.")

                else:
                    st.warning("Enter a title or some note text.")

        if st.session_state.quick_notes:

            st.markdown("**Saved notes**")

            for note_index, note in enumerate(
                st.session_state.quick_notes
            ):

                note_col, delete_col = st.columns([5, 1])

                with note_col:
                    st.markdown(
                        f"""
                        <div class='quick-note-card'>
                            <strong>{note['title']}</strong>
                            <p>{note['body']}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                with delete_col:

                    if st.button(
                        "Delete",
                        key=f"delete_quick_note_{note_index}"
                    ):
                        st.session_state.quick_notes.pop(note_index)
                        st.rerun()

        else:
            st.caption("No notes yet.")

    # QUICK ACTIONS

    st.subheader("Your Workspace")
    st.caption("Jump directly into the tools you need.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button(
            "Explore Dashboard →",
            width="stretch",
            on_click=navigate,
            args=("Dashboard",)
        )

    with col2:
        st.button(
            "Run AI Workflow →",
            width="stretch",
            on_click=navigate,
            args=("AI Workflow",)
        )

    with col3:
        st.button(
            "Manage Tasks →",
            width="stretch",
            on_click=navigate,
            args=("Task Management",)
        )

    st.divider()

    # KPI SECTION

    st.subheader("Business at a Glance")

    active_tasks = len([
        t for t in st.session_state.tasks
        if t["Status"] != "Completed"
    ])

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div style="background:#211D48;border:1px solid #7652E8;
        border-radius:13px;padding:19px;">
        <p style="color:#B8B7D5;font-size:13px;">BUSINESS HEALTH</p>
        <h1 style="color:#35D9FF;margin:0;">86%</h1>
        <p style="color:#36DCCB;font-size:12px;">↑ 8% improvement</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div style="background:#17172F;border:1px solid #35D9FF;
        border-radius:13px;padding:19px;">
        <p style="color:#B8B7D5;font-size:13px;">ACTIVE TASKS</p>
        <h1 style="color:#36DCCB;margin:0;">{active_tasks}</h1>
        <p style="color:#B8B7D5;font-size:12px;">Tasks in progress</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div style="background:#211D48;border:1px solid #9D6CFF;
        border-radius:13px;padding:19px;">
        <p style="color:#B8B7D5;font-size:13px;">OPPORTUNITIES</p>
        <h1 style="color:#B78BFF;margin:0;">12</h1>
        <p style="color:#B8B7D5;font-size:12px;">Growth opportunities</p>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div style="background:#17172F;border:1px solid #35D9FF;
        border-radius:13px;padding:19px;">
        <p style="color:#B8B7D5;font-size:13px;">EFFICIENCY SCORE</p>
        <h1 style="color:#36DCCB;margin:0;">92%</h1>
        <p style="color:#B8B7D5;font-size:12px;">Operational score</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # PLATFORM FEATURES

    st.subheader("Intelligence Modules")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div style="background:#17172F;border:1px solid #7652E8;
        border-radius:14px;padding:23px;min-height:190px;">
        <p style="color:#35D9FF;font-size:12px;font-weight:700;">
        01 / BUSINESS INTELLIGENCE</p>
        <h3 style="color:#F7F5FF;">Performance Analytics</h3>
        <p style="color:#B8B7D5;font-size:14px;">
        Monitor revenue, business performance, KPIs and trends.
        </p></div>
        """, unsafe_allow_html=True)

        st.button(
            "Open Analytics →",
            key="overview_analytics",
            width="stretch",
            on_click=navigate,
            args=("Dashboard",)
        )

    with b:
        st.markdown("""
        <div style="background:#17172F;border:1px solid #35D9FF;
        border-radius:14px;padding:23px;min-height:190px;">
        <p style="color:#36DCCB;font-size:12px;font-weight:700;">
        02 / MARKET INTELLIGENCE</p>
        <h3 style="color:#F7F5FF;">Competitor Analysis</h3>
        <p style="color:#B8B7D5;font-size:14px;">
        Explore competitor activity and identify growth areas.
        </p></div>
        """, unsafe_allow_html=True)

        st.button(
            "Explore Market →",
            key="overview_market",
            width="stretch",
            on_click=navigate,
            args=("Competitor Intelligence",)
        )

    with c:
        st.markdown("""
        <div style="background:#1D1C3D;border:1px solid #9D6CFF;
        border-radius:14px;padding:23px;min-height:190px;">
        <p style="color:#B78BFF;font-size:12px;font-weight:700;">
        03 / ACTION INTELLIGENCE</p>
        <h3 style="color:#F7F5FF;">Strategy & Execution</h3>
        <p style="color:#B8B7D5;font-size:14px;">
        Convert recommendations into tasks and approvals.
        </p></div>
        """, unsafe_allow_html=True)

        st.button(
            "View Execution →",
            key="overview_execution",
            width="stretch",
            on_click=navigate,
            args=("Execution & Approval",)
        )

    st.divider()

    # WORKFLOW SECTION

    st.subheader("How GROW MATE Works")

    stages_overview = [
        ("01", "DATA COLLECTION", "Collect business information."),
        ("02", "INTELLIGENCE", "Analyze data and identify patterns."),
        ("03", "STRATEGY", "Discover opportunities and build plans."),
        ("04", "EXECUTION", "Convert insights into actions.")
    ]

    cols = st.columns(4)

    for col, stage in zip(cols, stages_overview):

        with col:
            st.markdown(f"""
            <div style="background:#13243A;border:1px solid #2B4563;
            border-radius:12px;padding:19px;min-height:150px;">
            <h2 style="color:#35D9FF;margin:0;">{stage[0]}</h2>
            <p style="color:#F7F5FF;font-weight:700;font-size:13px;
            margin-top:12px;">{stage[1]}</p>
            <p style="color:#B8B7D5;font-size:13px;">{stage[2]}</p>
            </div>
            """, unsafe_allow_html=True)

# ==================================================
# 2. BUSINESS ONBOARDING
# ==================================================

elif selected_page == "Business Onboarding":

    st.title("Business Onboarding")
    st.write("Set up your business workspace.")

    with st.form("business_form"):

        name = st.text_input(
            "Business Name",
            value=st.session_state.business_name
        )

        domain = st.text_input(
            "Business Domain",
            value=st.session_state.business_domain,
            placeholder="e.g. Fashion, Retail, Food"
        )

        industry = st.selectbox(
            "Industry",
            [
                "Retail", "Technology", "Healthcare",
                "Finance", "Education", "Manufacturing", "Other"
            ]
        )

        size = st.selectbox(
            "Business Size",
            [
                "Startup", "Small Business",
                "Medium Business", "Enterprise"
            ]
        )

        location = st.text_input(
            "Business Location",
            value=st.session_state.business_location,
            placeholder="e.g. Hyderabad, India"
        )

        goal = st.selectbox(
            "Primary Business Goal",
            [
                "Increase Revenue",
                "Improve Efficiency",
                "Understand Competitors",
                "Expand Market"
            ]
        )

        submitted = st.form_submit_button(
            "Save Business Profile",
            width="stretch"
        )

        if submitted:

            if not name.strip():
                st.error("Please enter your business name.")

            elif not domain.strip():
                st.error("Please enter your business domain.")

            elif not location.strip():
                st.error("Please enter your business location.")

            else:

                payload = {
                    "businessName": name.strip(),
                    "domain": domain.strip(),
                    "location": location.strip(),
                    "goal": goal
                }

                with st.spinner("Saving your business profile..."):

                    result = api_request(
                        "POST",
                        "/api/business",
                        json=payload
                    )

                if result:

                    business_data = result.get("data")

                    if isinstance(business_data, list):
                        business_data = (
                            business_data[0] if business_data else None
                        )

                    if business_data:

                        st.session_state.business_id = business_data.get("id")
                        st.session_state.business_name = name.strip()
                        st.session_state.business_domain = domain.strip()
                        st.session_state.business_location = location.strip()
                        st.session_state.business_goal = goal

                        st.success(
                            "Business profile saved successfully!"
                        )


# ==================================================
# 3. DASHBOARD
# ==================================================

elif selected_page == "Dashboard":

    st.title("Business Dashboard")

    st.caption(
        "Monitor business performance, revenue and growth opportunities."
    )

    st.markdown("""
    <div style="background:linear-gradient(110deg,#211D48,#101126);
    border:1px solid #7652E8;border-radius:14px;padding:22px;
    margin-bottom:22px;">
    <p style="color:#35D9FF;font-size:12px;font-weight:700;">
    BUSINESS PERFORMANCE CENTER</p>
    <h2 style="color:#FFFFFF;margin:5px 0;">
    Your business, at a glance.</h2>
    <p style="color:#B8B7D5;margin:0;">
    A consolidated view of your key business performance indicators.
    </p></div>
    """, unsafe_allow_html=True)

    st.subheader("Key Performance Indicators")

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.metric("Total Revenue", "₹8.45L", "+12.8%")

    with k2:
        st.metric("Total Customers", "2,840", "+8.4%")

    with k3:
        st.metric("Conversion Rate", "4.8%", "+1.2%")

    with k4:
        st.metric("Customer Satisfaction", "94%", "+3.5%")

    st.divider()

    st.subheader("Revenue Analytics")

    revenue_data = pd.DataFrame({
        "Month": [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ],
        "Revenue": [
            42000, 46000, 51000, 49000, 58000, 62000,
            59000, 68000, 72000, 75000, 81000, 84500
        ]
    })

    fig_revenue = px.area(
        revenue_data,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Growth"
    )

    fig_revenue.update_traces(
        line=dict(color="#22D3EE", width=3),
        fillcolor="rgba(34,211,238,0.16)"
    )

    fig_revenue.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101D30",
        plot_bgcolor="#17172F",
        font=dict(color="#DCEBFA"),
        margin=dict(l=20, r=20, t=45, b=20),
        height=370,
        xaxis=dict(showgrid=False),
        yaxis=dict(
            showgrid=True,
            gridcolor="#302B59",
            title="Revenue (₹)"
        )
    )

    st.plotly_chart(fig_revenue, width="stretch")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Business Performance")

        performance_data = pd.DataFrame({
            "Department": [
                "Marketing", "Sales", "Operations",
                "Customer Support", "Finance"
            ],
            "Performance": [82, 91, 76, 88, 85]
        })

        fig_performance = px.bar(
            performance_data,
            x="Department",
            y="Performance",
            color="Performance",
            title="Department Performance",
            color_continuous_scale=["#7652E8", "#35D9FF"]
        )

        fig_performance.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101D30",
            plot_bgcolor="#17172F",
            font=dict(color="#DCEBFA"),
            showlegend=False,
            coloraxis_showscale=False,
            yaxis=dict(range=[0, 100], gridcolor="#302B59"),
            height=350
        )

        st.plotly_chart(fig_performance, width="stretch")

    with right:

        st.subheader("Customer Segments")

        customer_data = pd.DataFrame({
            "Segment": [
                "New Customers",
                "Returning Customers",
                "Premium Customers"
            ],
            "Customers": [1200, 1050, 590]
        })

        fig_customers = px.pie(
            customer_data,
            names="Segment",
            values="Customers",
            hole=0.62,
            title="Customer Distribution"
        )

        fig_customers.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101D30",
            plot_bgcolor="#17172F",
            font=dict(color="#DCEBFA"),
            height=350,
            legend=dict(orientation="h", y=-0.15)
        )

        fig_customers.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        st.plotly_chart(fig_customers, width="stretch")

    st.divider()

    st.subheader("Business Insights")

    i1, i2 = st.columns(2)

    with i1:
        st.markdown("""
        <div style="background:#211D48;border:1px solid #7652E8;
        border-radius:12px;padding:20px;">
        <p style="color:#35D9FF;font-weight:700;">REVENUE GROWTH</p>
        <h3 style="color:#FFFFFF;">Positive revenue trend</h3>
        <p style="color:#B8B7D5;">
        Revenue increases across the illustrated reporting period.
        </p></div>
        """, unsafe_allow_html=True)

    with i2:
        st.markdown("""
        <div style="background:#192D35;border:1px solid #35D9FF;
        border-radius:12px;padding:20px;">
        <p style="color:#36DCCB;font-weight:700;">
        CUSTOMER PERFORMANCE</p>
        <h3 style="color:#FFFFFF;">Strong customer engagement</h3>
        <p style="color:#B8B7D5;">
        Returning and premium customers are key customer segments.
        </p></div>
        """, unsafe_allow_html=True)

# ==================================================
# 4. AI WORKFLOW
# ==================================================

elif selected_page == "AI Workflow":

    st.title("AI Workflow Intelligence")

    st.write(
        "Transform business data into insights, strategies "
        "and actionable tasks."
    )

    stages = [
        {
            "name": "Data Collection",
            "description": "Collect information from business sources.",
            "details": "Gather revenue, sales, customer records, products and business goals.",
            "output": "Business data collected and organized.",
            "icon": "01"
        },
        {
            "name": "Data Processing",
            "description": "Clean and organize collected information.",
            "details": "Check missing values, remove duplicate records and prepare structured data.",
            "output": "Clean and structured business dataset.",
            "icon": "02"
        },
        {
            "name": "Business Analysis",
            "description": "Understand business performance.",
            "details": "Evaluate revenue, customer growth, sales trends and operational performance.",
            "output": "Business performance report generated.",
            "icon": "03"
        },
        {
            "name": "Competitor Research",
            "description": "Understand the competitive market.",
            "details": "Research competitor products, pricing, offers and market positioning.",
            "output": "Competitor comparison report generated.",
            "icon": "04"
        },
        {
            "name": "Strategy Generation",
            "description": "Identify opportunities and improvements.",
            "details": "Generate recommendations for marketing, sales and business growth.",
            "output": "Recommended business strategies prepared.",
            "icon": "05"
        },
        {
            "name": "Task Execution",
            "description": "Convert strategies into business actions.",
            "details": "Create tasks, assign priorities and send proposed actions for approval.",
            "output": "Actionable tasks prepared for review.",
            "icon": "06"
        }
    ]

    completed = st.session_state.workflow_step
    total_stages = len(stages)
    progress = completed / total_stages

    st.markdown("""
    <div style="background:linear-gradient(120deg,#142B45,#173D5C);
    border:1px solid #315778;border-radius:16px;padding:25px;
    margin:10px 0 25px 0;">
    <div style="color:#35D9FF;font-size:12px;font-weight:700;">
    GROW MATE AUTOMATION ENGINE</div>
    <h2 style="color:#FFFFFF;margin:10px 0;">
    Intelligent Business Workflow</h2>
    <p style="color:#B9C9DF;margin:0;">
    Six connected stages designed to turn business information
    into measurable business actions.</p></div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Stages", "06")

    with col2:
        st.metric("Completed", completed)

    with col3:
        st.metric("Remaining", total_stages - completed)

    st.subheader("Workflow Progress")
    st.progress(progress)
    st.caption(f"{int(progress * 100)}% completed")

    st.subheader("Execution Pipeline")

    for i, stage in enumerate(stages):

        if i < completed:
            status = "COMPLETED"
            status_color = "#36C98F"
            status_bg = "#123D35"

        elif i == completed and completed < total_stages:
            status = "READY TO RUN"
            status_color = "#35D9FF"
            status_bg = "#173B59"

        else:
            status = "PENDING"
            status_color = "#91A2B8"
            status_bg = "#202D40"

        with st.container(border=True):

            col1, col2, col3 = st.columns([0.8, 4, 1.5])

            with col1:
                st.markdown(
                    f"<h3 style='color:#35D9FF;'>{stage['icon']}</h3>",
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(f"**{stage['name']}**")
                st.caption(stage["description"])

            with col3:
                st.markdown(
                    f"""
                    <div style="background:{status_bg};
                    color:{status_color};border:1px solid {status_color};
                    border-radius:20px;padding:6px 8px;
                    text-align:center;font-size:10px;font-weight:700;">
                    {status}</div>
                    """,
                    unsafe_allow_html=True
                )

    st.subheader("Explore Workflow Stages")

    selected_stage = st.selectbox(
        "Select a stage to explore",
        [stage["name"] for stage in stages]
    )

    for i, stage in enumerate(stages):

        if stage["name"] == selected_stage:

            with st.container(border=True):

                st.markdown(f"### {stage['icon']} {stage['name']}")
                st.write(stage["details"])

                st.divider()
                st.markdown("**Expected Output**")
                st.info(stage["output"])

                if i < completed:
                    st.success("This stage has been completed.")

                elif i == completed:
                    st.warning("This stage is ready to run.")

                else:
                    st.caption(
                        "This stage is waiting for earlier stages."
                    )

    st.subheader("Workflow Controls")

    col1, col2 = st.columns(2)

    with col1:

        if completed < total_stages:

            if st.button("Run Next Stage →", width="stretch"):
                st.session_state.workflow_step += 1
                st.rerun()

        else:
            st.success("All workflow stages completed!")

    with col2:

        if st.button("↻ Reset Workflow", width="stretch"):
            st.session_state.workflow_step = 0
            st.rerun()

# ==================================================
# 5. COMPETITOR INTELLIGENCE
# ==================================================

elif selected_page == "Competitor Intelligence":

    st.title("Competitor Intelligence")

    st.write(
        "Understand your market position and discover "
        "opportunities to outperform competitors."
    )

    st.markdown("""
    <div style="background:linear-gradient(120deg,#142B45,#173D5C);
    border:1px solid #315778;border-radius:16px;padding:24px;
    margin:15px 0 25px 0;">
    <div style="color:#35D9FF;font-size:12px;font-weight:700;">
    MARKET INTELLIGENCE CENTER</div>
    <h2 style="color:white;margin:10px 0;">
    Know Your Competition. Lead Your Market.</h2>
    <p style="color:#B9C9DF;margin:0;">
    Explore competitors, products, pricing, offers and market recommendations.
    </p></div>
    """, unsafe_allow_html=True)

    # ----------------------------------------------
    # SELECT BUSINESS
    # ----------------------------------------------

    st.subheader("Select Your Business")

    businesses = load_businesses()

    if not businesses:

        st.warning(
            "No saved businesses found. Please complete Business "
            "Onboarding first."
        )

        st.button(
            "Go to Business Onboarding →",
            on_click=navigate,
            args=("Business Onboarding",)
        )

    else:

        business_options = {
            f"{b.get('business_name', 'Business')} "
            f"({b.get('location', 'Unknown location')})": b
            for b in businesses
        }

        labels = list(business_options.keys())

        default_index = 0

        for index, label in enumerate(labels):
            if (
                business_options[label].get("id")
                == st.session_state.business_id
            ):
                default_index = index
                break

        selected_business_label = st.selectbox(
            "Choose a saved business",
            labels,
            index=default_index
        )

        selected_business = business_options[
            selected_business_label
        ]

        selected_business_id = selected_business.get("id")

        st.session_state.business_id = selected_business_id
        st.session_state.business_name = selected_business.get(
            "business_name", "Your Business"
        )

        st.session_state.business_domain = selected_business.get(
            "domain", ""
        )

        st.session_state.business_location = selected_business.get(
            "location", ""
        )

        st.markdown(
            f"**Business:** {selected_business.get('business_name', '')}"
        )

        st.markdown(
            f"**Domain:** {selected_business.get('domain', '')}"
        )

        st.markdown(
            f"**Location:** {selected_business.get('location', '')}"
        )

        st.divider()

        # ------------------------------------------
        # RUN PYTHON COMPETITOR AGENT
        # ------------------------------------------

        st.subheader("AI Competitor Research")

        st.write(
            "Explore your competitors and understand the market around your business."
        )

        if st.button(
            "🚀 Run Competitor Analysis",
            type="primary",
            width="stretch"
        ):

            with st.spinner(
                "Analysing your competitors..."
            ):

                result = run_competitor_analysis(
                    selected_business_id
                )

            if result:

                report = result.get("report")

                if report and isinstance(
                    report.get("competitors"), list
                ):

                    st.session_state.competitor_report = report

                    st.session_state.saved_competitors = (
                        result.get("competitors", [])
                    )

                    st.success(
                        "Competitor analysis completed successfully!"
                    )

                else:
                    st.error(
                        "We couldn't prepare the competitor report. Please try again."
                    )

        # ------------------------------------------
        # DISPLAY AGENT REPORT
        # ------------------------------------------

        report = st.session_state.competitor_report

        if report:

            st.divider()

            st.subheader("AI Competitor Analysis Report")

            competitor_list = report.get("competitors", [])

            recommendations = report.get(
                "recommendations", []
            )

            if not isinstance(competitor_list, list):
                competitor_list = []

            if not isinstance(recommendations, list):
                recommendations = []

            # COMPETITOR KPI

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Competitors Found",
                    len(competitor_list)
                )

            with col2:
                st.metric(
                    "Recommendations",
                    len(recommendations)
                )

            with col3:
                st.metric(
                    "Saved Competitors",
                    len(st.session_state.saved_competitors)
                )

            st.divider()

            # COMPETITOR DIRECTORY

            st.subheader("Competitor Directory")

            if competitor_list:

                rows = []

                for competitor in competitor_list:

                    if not isinstance(competitor, dict):
                        continue

                    rows.append({
                        "Competitor": competitor.get("name", "Unknown"),
                        "Products": ", ".join(
                            competitor.get("products", [])
                            if isinstance(
                                competitor.get("products"), list
                            )
                            else []
                        ),
                        "Pricing": ", ".join(
                            competitor.get("pricing", [])
                            if isinstance(
                                competitor.get("pricing"), list
                            )
                            else []
                        ),
                        "Offers": ", ".join(
                            competitor.get("offers", [])
                            if isinstance(
                                competitor.get("offers"), list
                            )
                            else []
                        ),
                        "Website": ", ".join(
                            competitor.get("source_urls", [])
                            if isinstance(
                                competitor.get("source_urls"), list
                            )
                            else []
                        )
                    })

                if rows:

                    competitors_df = pd.DataFrame(rows)

                    search = st.text_input(
                        "Search competitor",
                        placeholder="Enter competitor name..."
                    )

                    filtered = competitors_df.copy()

                    if search:
                        filtered = filtered[
                            filtered["Competitor"].str.contains(
                                search,
                                case=False,
                                na=False
                            )
                        ]

                    st.dataframe(
                        filtered,
                        width="stretch",
                        hide_index=True
                    )

                    st.caption(
                        f"Showing {len(filtered)} of "
                        f"{len(competitors_df)} competitors."
                    )

                else:
                    st.info("No valid competitor records were returned.")

            else:
                st.info(
                    "The agent did not identify any competitors."
                )

            st.divider()

            # COMPETITOR DEEP DIVE

            st.subheader("Competitor Deep Dive")

            valid_competitors = [
                c for c in competitor_list
                if isinstance(c, dict) and c.get("name")
            ]

            if valid_competitors:

                competitor_names = [
                    c["name"] for c in valid_competitors
                ]

                selected_name = st.selectbox(
                    "Choose a competitor to analyze",
                    competitor_names
                )

                selected_competitor = next(
                    c for c in valid_competitors
                    if c["name"] == selected_name
                )

                st.markdown(f"### {selected_name}")

                products = selected_competitor.get("products", [])
                pricing = selected_competitor.get("pricing", [])
                offers = selected_competitor.get("offers", [])
                source_urls = selected_competitor.get("source_urls", [])

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Products Identified",
                        len(products) if isinstance(products, list) else 0
                    )

                with col2:
                    st.metric(
                        "Pricing Details",
                        len(pricing) if isinstance(pricing, list) else 0
                    )

                with col3:
                    st.metric(
                        "Offers Identified",
                        len(offers) if isinstance(offers, list) else 0
                    )

                st.markdown("#### Products")

                if isinstance(products, list) and products:
                    for product in products:
                        st.markdown(f"- {product}")
                else:
                    st.caption("No product details available.")

                st.markdown("#### Pricing")

                if isinstance(pricing, list) and pricing:
                    for price in pricing:
                        st.markdown(f"- {price}")
                else:
                    st.caption("No pricing details available.")

                st.markdown("#### Offers")

                if isinstance(offers, list) and offers:
                    for offer in offers:
                        st.markdown(f"- {offer}")
                else:
                    st.caption("No offer details available.")

                st.markdown("#### Research Sources")

                if isinstance(source_urls, list) and source_urls:

                    for url in source_urls:
                        if isinstance(url, str) and url.startswith(
                            ("http://", "https://")
                        ):
                            st.markdown(f"- [{url}]({url})")

                else:
                    st.caption("No source URLs available.")

            # --------------------------------------
            # RECOMMENDATIONS
            # --------------------------------------

            st.divider()

            st.subheader("AI Business Recommendations")

            if recommendations:

                for index, recommendation in enumerate(
                    recommendations,
                    start=1
                ):

                    if isinstance(recommendation, dict):

                        title = recommendation.get(
                            "title",
                            recommendation.get(
                                "name",
                                f"Recommendation {index}"
                            )
                        )

                        description = recommendation.get(
                            "description",
                            recommendation.get(
                                "recommendation",
                                str(recommendation)
                            )
                        )

                        st.markdown(f"**{index}. {title}**")
                        st.info(str(description))

                    else:

                        st.markdown(f"**{index}.** {recommendation}")

                    if st.button(
                        "＋ Add as Task",
                        key=f"add_recommendation_{index}"
                    ):

                        task_text = (
                            recommendation.get("description")
                            or recommendation.get("recommendation")
                            or recommendation.get("title")
                            or str(recommendation)
                            if isinstance(recommendation, dict)
                            else str(recommendation)
                        )

                        st.session_state.tasks.append({
                            "Task": str(task_text),
                            "Status": "Pending",
                            "Priority": "High"
                        })

                        st.success(
                            "Recommendation added to Task Management."
                        )

            else:
                st.info(
                    "No recommendations are available in this report yet."
                )

            # --------------------------------------
            # RAW REPORT
            # --------------------------------------

            with st.expander("View Complete AI Report"):

                st.json(report)

        else:

            st.info(
                "No competitor analysis is available yet. Select Run Competitor Analysis to begin."
            )


# ==================================================
# 6. BUSINESS GAP ANALYSIS
# ==================================================

elif selected_page == "Business Gap Analysis":

    st.title("Business Gap Analysis")

    st.write(
        "Identify business weaknesses, understand competitor gaps "
        "and discover AI-powered growth opportunities."
    )

    st.markdown("""
    <div style="background:linear-gradient(120deg,#142B45,#173D5C);
    border:1px solid #315778;border-radius:16px;padding:24px;
    margin:15px 0 25px 0;">
    <div style="color:#35D9FF;font-size:12px;font-weight:700;">
    BUSINESS GAP INTELLIGENCE</div>
    <h2 style="color:white;margin:10px 0;">
    Discover. Improve. Grow.</h2>
    <p style="color:#B9C9DF;margin:0;">
    AI-powered business gap detection and actionable recommendations.
    </p></div>
    """, unsafe_allow_html=True)

    # ----------------------------------------------
    # SELECTED BUSINESS
    # ----------------------------------------------

    business_id = st.session_state.get("business_id")

    if not business_id:
        st.warning(
            "Please select or register a business before running "
            "Gap Analysis."
        )
        st.stop()

    business_name = st.session_state.get(
        "business_name", "Selected Business"
    )

    st.info(f"Selected Business: **{business_name}**")

    # ----------------------------------------------
    # RUN GAP ANALYSIS
    # ----------------------------------------------

    st.subheader("Run AI Gap Analysis")

    st.write(
        "Discover business gaps, improvement areas and new growth opportunities."
    )

    if st.button(
        "Run AI Gap Analysis",
        type="primary",
        width="stretch"
    ):

        with st.spinner(
            "Analysing your business and identifying opportunities..."
        ):

            result = api_request(
                "POST",
                f"/api/business/{business_id}/gap-analysis"
            )

            if result and result.get("report"):

                st.session_state.gap_analysis_result = result["report"]

                st.session_state.gap_analysis_business_id = business_id

                st.success(
                    "Your business analysis is ready!"
                )

            elif result:
                st.error(
                    "We couldn't prepare the business analysis. Please try again."
                )

    # ----------------------------------------------
    # LOAD REAL AI RESULTS
    # ----------------------------------------------

    report = st.session_state.get("gap_analysis_result")

    report_business_id = st.session_state.get(
        "gap_analysis_business_id"
    )

    if report_business_id != business_id:
        report = None

    if not report:

        st.info(
            "Select Run AI Gap Analysis to generate "
            "real business insights."
        )

    else:

        st.divider()

        # ------------------------------------------
        # BUSINESS SUMMARY
        # ------------------------------------------

        st.subheader("AI Business Summary")

        st.markdown(
            f"""
            <div style="background:#142B45;
            border:1px solid #315778;border-radius:12px;
            padding:20px;color:#DCEBFA;">
            {report.get("business_summary", "No summary available")}
            </div>
            """,
            unsafe_allow_html=True
        )

        # ------------------------------------------
        # PREPARE REAL GAP DATA
        # ------------------------------------------

        gap_list = report.get("gaps", [])
        opportunities = report.get("opportunities", [])

        if not isinstance(gap_list, list):
            gap_list = []

        if not isinstance(opportunities, list):
            opportunities = []

        gaps = pd.DataFrame(gap_list)

        if not gaps.empty:

            gaps["department"] = gaps["department"].fillna(
                "General"
            )

            gaps["priority"] = gaps["priority"].fillna(
                "Medium"
            )

            gaps["gap_type"] = gaps["gap_type"].fillna(
                "Potential"
            )

            gaps["confidence"] = gaps["confidence"].fillna(
                "Medium"
            )

            # --------------------------------------
            # METRICS
            # --------------------------------------

            st.divider()

            st.subheader("Gap Analysis Overview")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Total Gaps", len(gaps))

            with col2:
                st.metric(
                    "High Priority",
                    len(
                        gaps[
                            gaps["priority"].str.lower() == "high"
                        ]
                    )
                )

            with col3:
                st.metric(
                    "Confirmed Gaps",
                    len(
                        gaps[
                            gaps["gap_type"].str.lower()
                            == "confirmed"
                        ]
                    )
                )

            with col4:
                st.metric(
                    "Potential Gaps",
                    len(
                        gaps[
                            gaps["gap_type"].str.lower()
                            == "potential"
                        ]
                    )
                )

            # --------------------------------------
            # PRIORITY CHART
            # --------------------------------------

            st.divider()

            st.subheader("Priority Distribution")

            priority_counts = (
                gaps["priority"].str.title()
                .value_counts()
                .reset_index()
            )

            priority_counts.columns = ["Priority", "Count"]

            priority_fig = px.pie(
                priority_counts,
                names="Priority",
                values="Count",
                hole=0.65,
                title="AI-Identified Business Gap Priorities",
                color="Priority",
                color_discrete_map={
                    "High": "#E76F75",
                    "Medium": "#A78BFA",
                    "Low": "#36C99A"
                }
            )

            priority_fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#101D30",
                plot_bgcolor="#17172F",
                font=dict(color="#DCEBFA")
            )

            st.plotly_chart(
                priority_fig,
                width="stretch"
            )

            # --------------------------------------
            # IDENTIFIED GAPS
            # --------------------------------------

            st.divider()

            st.subheader("Identified Business Gaps")

            priority_filter = st.selectbox(
                "Filter by priority",
                ["All", "High", "Medium", "Low"],
                key="ai_gap_priority_filter"
            )

            filtered_gaps = gaps.copy()

            if priority_filter != "All":

                filtered_gaps = filtered_gaps[
                    filtered_gaps["priority"].str.lower()
                    == priority_filter.lower()
                ]

            display_columns = [
                "department",
                "problem",
                "gap_type",
                "priority",
                "confidence"
            ]

            st.dataframe(
                filtered_gaps[display_columns],
                width="stretch",
                hide_index=True
            )

            st.caption(
                f"Showing {len(filtered_gaps)} of "
                f"{len(gaps)} identified gaps."
            )

            # --------------------------------------
            # EXPLORE INDIVIDUAL GAPS
            # --------------------------------------

            st.divider()

            st.subheader("Explore Improvement Opportunities")

            selected_gap_index = st.selectbox(
                "Select a business gap",
                gaps.index.tolist(),
                format_func=lambda i: (
                    f"{gaps.loc[i, 'department']} - "
                    f"{gaps.loc[i, 'problem'][:65]}"
                ),
                key="selected_ai_gap"
            )

            selected_gap = gaps.loc[selected_gap_index]

            st.markdown(
                f"### {selected_gap['department']}"
            )

            st.write("**Identified Problem**")
            st.write(selected_gap["problem"])

            st.write("**Gap Type**")
            st.write(selected_gap["gap_type"])

            st.write("**Priority**")

            if selected_gap["priority"].lower() == "high":
                st.error("HIGH PRIORITY")

            elif selected_gap["priority"].lower() == "medium":
                st.warning("MEDIUM PRIORITY")

            else:
                st.success("LOW PRIORITY")

            st.write("**Confidence**")
            st.write(selected_gap["confidence"])

            st.write("**Supporting Evidence**")

            evidence = selected_gap.get("evidence", [])

            if isinstance(evidence, list) and evidence:

                for item in evidence:
                    st.markdown(f"- {item}")

            else:
                st.write("No additional evidence provided.")

            st.markdown("### Recommended Improvement")

            st.info(selected_gap["recommendation"])

            # --------------------------------------
            # CREATE IMPROVEMENT TASK
            # --------------------------------------

            st.divider()

            st.subheader("Convert Insight into Action")

            if st.button(
                "＋ Create Improvement Task",
                width="stretch"
            ):

                task_name = (
                    "Improve " + str(selected_gap["department"])
                )

                existing_tasks = [
                    task["Task"]
                    for task in st.session_state.tasks
                ]

                if task_name not in existing_tasks:

                    st.session_state.tasks.append({
                        "Task": task_name,
                        "Status": "Pending",
                        "Priority": selected_gap["priority"].title()
                    })

                    st.success(
                        "Improvement task added to Task Management!"
                    )

                else:

                    st.warning(
                        "This improvement task already exists."
                    )

        else:

            st.info(
                "The AI report did not identify any business gaps."
            )

        # ------------------------------------------
        # GROWTH OPPORTUNITIES
        # ------------------------------------------

        st.divider()

        st.subheader("AI-Identified Growth Opportunities")

        if opportunities:

            for index, opportunity in enumerate(
                opportunities,
                start=1
            ):

                with st.expander(
                    f"Opportunity {index}: "
                    f"{opportunity.get('title', 'Growth Opportunity')}",
                    expanded=True
                ):

                    st.write(
                        opportunity.get(
                            "description",
                            "No description available."
                        )
                    )

        else:

            st.info("No growth opportunities were returned.")

        # ------------------------------------------
        # GENERATE AI TASKS + EXECUTION DRAFTS
        # ------------------------------------------

        st.divider()
        st.subheader("Turn Business Gaps into an Action Plan")
        st.write(
            "Send the identified gaps to the Task Planning Agent, "
            "then prepare an execution draft for every generated task."
        )

        if st.button(
            "Generate AI Tasks & Execution Drafts",
            type="primary",
            width="stretch",
            disabled=not gap_list
        ):
            with st.spinner(
                "Task Planning Agent is creating tasks and the Execution Agent is preparing drafts..."
            ):
                workflow_result = api_request(
                    "POST",
                    "/api/workflow/generate",
                    json={"identified_gaps": gap_list}
                )

            if workflow_result and workflow_result.get("status") == "success":
                generated_tasks = workflow_result.get("tasks", [])
                st.session_state.workflow_tasks = generated_tasks
                st.session_state.workflow_generated_for_business_id = business_id
                st.success(
                    f"Generated {len(generated_tasks)} AI task(s) with execution drafts. "
                    "Review them in Task Management and Execution & Approval."
                )
            elif workflow_result:
                st.error(
                    workflow_result.get(
                        "message",
                        "The workflow could not generate tasks. Please try again."
                    )
                )

        if (
            st.session_state.workflow_generated_for_business_id == business_id
            and st.session_state.workflow_tasks
        ):
            st.info(
                f"{len(st.session_state.workflow_tasks)} AI-generated task(s) "
                "are available for review."
            )

        st.divider()

        st.caption(
            "GROW MATE | Business Gap Analysis"
        )

# ==================================================
# 7. TASK MANAGEMENT
# ==================================================

elif selected_page == "Task Management":

    st.title("Task Management Center")

    st.write(
        "Plan, organize and track business activities "
        "from one centralized workspace."
    )

    st.markdown("""
    <div style="background:linear-gradient(120deg,#142B45,#173D5C);
    border:1px solid #315778;border-radius:16px;padding:24px;
    margin:15px 0 25px 0;">
    <div style="color:#35D9FF;font-size:12px;font-weight:700;">
    GROW MATE EXECUTION CENTER</div>
    <h2 style="color:white;margin:10px 0;">
    Turn Strategy Into Action.</h2>
    <p style="color:#B9C9DF;margin:0;">
    Organize priorities, monitor task progress and keep every
    business action moving forward.</p></div>
    """, unsafe_allow_html=True)

    st.subheader("＋ Create New Task")

    with st.form("new_task_form", clear_on_submit=True):

        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            task_name = st.text_input(
                "Task Name",
                placeholder="Enter a business task..."
            )

        with col2:
            priority = st.selectbox(
                "Priority",
                ["High", "Medium", "Low"]
            )

        with col3:
            status = st.selectbox(
                "Status",
                ["Pending", "In Progress", "Completed"]
            )

        submitted = st.form_submit_button(
            "＋ Add Task",
            width="stretch"
        )

        if submitted:

            if task_name.strip():

                st.session_state.tasks.append({
                    "Task": task_name.strip(),
                    "Status": status,
                    "Priority": priority
                })

                st.success("New task created successfully!")

            else:
                st.error("Please enter a task name.")

    # AI-generated tasks from the Task Planning Agent
    workflow_tasks = st.session_state.get("workflow_tasks", [])

    if workflow_tasks:
        st.divider()
        st.subheader("AI-Generated Business Tasks")
        st.caption(
            "Tasks generated from your Gap Analysis report. "
            "Execution drafts are prepared for approval."
        )

        for workflow_index, workflow_task in enumerate(workflow_tasks):
            with st.container(border=True):
                st.markdown(
                    f"**{workflow_index + 1}. {workflow_task.get('task', 'Untitled task')}**"
                )
                meta_col1, meta_col2, meta_col3 = st.columns(3)
                with meta_col1:
                    st.caption(
                        f"Department: {workflow_task.get('department', 'General')}"
                    )
                with meta_col2:
                    st.caption(
                        f"Priority: {workflow_task.get('priority', 'Medium')}"
                    )
                with meta_col3:
                    st.caption(
                        f"Approval: {workflow_task.get('approval_status', 'Pending')}"
                    )

                if workflow_task.get("expected_result"):
                    st.write("**Expected result:** " + str(workflow_task["expected_result"]))

                with st.expander("View execution draft"):
                    st.write(
                        workflow_task.get(
                            "execution_draft",
                            "No execution draft was returned."
                        )
                    )

        st.button(
            "Open Execution & Approval →",
            width="stretch",
            on_click=navigate,
            args=("Execution & Approval",),
            key="open_ai_task_approval"
        )

    tasks = st.session_state.tasks

    pending = sum(
        1 for task in tasks if task["Status"] == "Pending"
    )

    in_progress = sum(
        1 for task in tasks if task["Status"] == "In Progress"
    )

    completed = sum(
        1 for task in tasks if task["Status"] == "Completed"
    )

    st.subheader("Task Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Total Tasks", len(tasks))

    with c2:
        st.metric("Pending", pending)

    with c3:
        st.metric("In Progress", in_progress)

    with c4:
        st.metric("Completed", completed)

    st.divider()

    st.subheader("Task Board")

    col1, col2 = st.columns([2, 1])

    with col1:
        search = st.text_input(
            "Search tasks",
            placeholder="Search by task name..."
        )

    with col2:
        priority_filter = st.selectbox(
            "Filter priority",
            ["All", "High", "Medium", "Low"]
        )

    filtered_tasks = []

    for index, task in enumerate(tasks):

        matches_search = (
            search.lower() in task["Task"].lower()
        )

        matches_priority = (
            priority_filter == "All"
            or task["Priority"] == priority_filter
        )

        if matches_search and matches_priority:
            filtered_tasks.append((index, task))

    status_options = [
        "Pending",
        "In Progress",
        "Completed"
    ]

    columns = st.columns(3)

    status_colors = {
        "Pending": "#A78BFA",
        "In Progress": "#35D9FF",
        "Completed": "#36C99A"
    }

    for column, task_status in zip(columns, status_options):

        with column:

            st.markdown(
                f"""
                <div style="background:#172A40;
                border:1px solid #2C4968;border-radius:10px;
                padding:12px;margin-bottom:12px;">
                <h4 style="color:{status_colors[task_status]};
                margin:0;text-align:center;">
                {task_status.upper()}</h4></div>
                """,
                unsafe_allow_html=True
            )

            status_tasks = [
                (index, task)
                for index, task in filtered_tasks
                if task["Status"] == task_status
            ]

            st.caption(f"{len(status_tasks)} tasks")

            for task_index, task in status_tasks:

                with st.container(border=True):

                    st.markdown("**" + task["Task"] + "**")

                    if task["Priority"] == "High":
                        st.error("HIGH PRIORITY")

                    elif task["Priority"] == "Medium":
                        st.warning("MEDIUM PRIORITY")

                    else:
                        st.success("LOW PRIORITY")

                    new_status = st.selectbox(
                        "Update Status",
                        status_options,
                        index=status_options.index(task["Status"]),
                        key=f"kanban_{task_index}"
                    )

                    if new_status != task["Status"]:

                        st.session_state.tasks[
                            task_index
                        ]["Status"] = new_status

                        st.rerun()

                    if st.button(
                        "Delete Task",
                        key=f"delete_task_{task_index}",
                        width="stretch"
                    ):

                        st.session_state.tasks.pop(task_index)
                        st.rerun()

    st.divider()

    st.subheader("Overall Task Progress")

    total = len(st.session_state.tasks)

    if total > 0:

        completed_count = sum(
            1 for task in st.session_state.tasks
            if task["Status"] == "Completed"
        )

        completion = completed_count / total

        st.progress(completion)

        st.markdown(
            f"**{completed_count} of {total} tasks completed** "
            f"({completion * 100:.0f}%)."
        )

        st.caption(f"{total - completed_count} tasks remaining.")

    else:
        st.info("No tasks available. Create your first task above.")

# ==================================================
# 8. EXECUTION & APPROVAL
# ==================================================

elif selected_page == "Execution & Approval":

    st.markdown("""
    <div style="background:linear-gradient(110deg,#211642,#10283B);
    border:1px solid rgba(53,217,255,.45);border-radius:18px;padding:25px;
    margin-bottom:22px;">
    <div style="color:#35D9FF;font-size:12px;font-weight:700;">
    GROW MATE • ACTION CONTROL CENTER</div>
    <h1 style="color:#F1F7FF;margin:10px 0 8px 0;">
    Execution & Approval</h1>
    <p style="color:#B9C9DF;margin:0;">
    Review AI-generated tasks, approve or reject them, and send approved tasks to the Execution Agent.
    </p></div>
    """, unsafe_allow_html=True)

    workflow_tasks = st.session_state.get("workflow_tasks", [])

    if not workflow_tasks:
        st.info(
            "No AI-generated workflow tasks are available yet. "
            "Run AI Gap Analysis, then select 'Generate AI Tasks & Execution Drafts'."
        )
        st.button(
            "Go to Business Gap Analysis →",
            width="stretch",
            on_click=navigate,
            args=("Business Gap Analysis",)
        )
    else:
        task_labels = [
            f"{index + 1}. {task.get('task', 'Untitled task')[:90]}"
            for index, task in enumerate(workflow_tasks)
        ]

        selected_task_index = st.selectbox(
            "Choose an AI-generated task",
            range(len(workflow_tasks)),
            format_func=lambda index: task_labels[index],
            key="workflow_approval_task_index"
        )

        selected_task = workflow_tasks[selected_task_index]

        st.divider()
        st.subheader("01 | Task Details")
        st.markdown(f"### {selected_task.get('task', 'Untitled task')}")

        info_col1, info_col2, info_col3 = st.columns(3)
        with info_col1:
            st.metric("Department", selected_task.get("department", "General"))
        with info_col2:
            st.metric("Priority", selected_task.get("priority", "Medium"))
        with info_col3:
            st.metric("Approval", selected_task.get("approval_status", "Pending"))

        if selected_task.get("problem"):
            st.write("**Business problem:**")
            st.write(selected_task["problem"])

        if selected_task.get("recommendation"):
            st.write("**Recommended improvement:**")
            st.write(selected_task["recommendation"])

        if selected_task.get("expected_result"):
            st.write("**Expected result:**")
            st.write(selected_task["expected_result"])

        st.divider()
        st.subheader("02 | Execution Draft")
        st.text_area(
            "Draft prepared by the Task Execution Agent",
            value=selected_task.get(
                "execution_draft",
                "No execution draft was returned."
            ),
            height=180,
            disabled=True,
            key=f"workflow_draft_view_{selected_task_index}"
        )

        current_approval = selected_task.get("approval_status", "Pending")
        current_execution = selected_task.get("execution_status", "Not executed")

        st.divider()
        st.subheader("03 | Approval Decision")

        approve_col, reject_col = st.columns(2)

        with approve_col:
            if st.button(
                "✓ Approve & Execute Task",
                type="primary",
                width="stretch",
                disabled=current_approval == "Approved"
            ):
                with st.spinner("Sending approved task to the Execution Agent..."):
                    execution_result = api_request(
                        "POST",
                        "/api/workflow/execute",
                        json={
                            "task": selected_task.get("task", ""),
                            "approval_status": "Approved"
                        }
                    )

                if execution_result and execution_result.get("status") == "success":
                    selected_task["approval_status"] = "Approved"
                    selected_task["execution_status"] = (
                        execution_result.get("execution_status")
                        or execution_result.get("result")
                        or "Completed (simulated)"
                    )
                    selected_task["execution_result"] = execution_result
                    st.session_state.workflow_tasks[selected_task_index] = selected_task
                    st.success(
                        "The Execution Agent accepted the approved task. "
                        "Check the returned result below."
                    )
                    st.rerun()
                elif execution_result:
                    st.error(
                        execution_result.get(
                            "message",
                            "The Execution Agent could not process this task."
                        )
                    )

        with reject_col:
            if st.button(
                "✕ Reject Task",
                width="stretch",
                disabled=current_approval == "Approved"
            ):
                selected_task["approval_status"] = "Rejected"
                selected_task["execution_status"] = "Not executed"
                st.session_state.workflow_tasks[selected_task_index] = selected_task
                st.warning("Task rejected. It has not been sent for execution.")
                st.rerun()

        if current_approval == "Approved":
            st.success("Approval status: Approved")
        elif current_approval == "Rejected":
            st.error("Approval status: Rejected")
        else:
            st.info("Approval status: Pending review")

        if selected_task.get("execution_result"):
            st.divider()
            st.subheader("04 | Execution Agent Response")
            st.json(selected_task["execution_result"])
            st.warning(
                "The current Execution Agent uses simulated execution. "
                "This confirms the workflow endpoint was called; it does not "
                "publish posts or perform external business actions."
            )

        st.divider()
        st.subheader("Workflow Task Summary")
        summary_rows = []
        for item in workflow_tasks:
            summary_rows.append({
                "Task": item.get("task", ""),
                "Department": item.get("department", "General"),
                "Priority": item.get("priority", "Medium"),
                "Approval": item.get("approval_status", "Pending"),
                "Execution": item.get("execution_status", "Not executed")
            })
        st.dataframe(
            pd.DataFrame(summary_rows),
            width="stretch",
            hide_index=True
        )

    st.divider()
    st.caption("GROW MATE | Business Execution Platform")
