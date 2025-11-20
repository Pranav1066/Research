"""
Streamlit Web Interface for Research Intelligence System
"""
import streamlit as st
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from config import config
from agents.orchestrator import orchestrator
from utils.database import db
from utils.logger import setup_logger
from human_intervention.approval_manager import approval_manager
from human_intervention.feedback_handler import feedback_handler

# Setup logging
logger = setup_logger('web_interface')

# Page configuration
st.set_page_config(
    page_title=config.APP_NAME,
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x80/1f77b4/ffffff?text=Research+Intelligence", use_container_width=True)
    st.title("Navigation")

    page = st.radio(
        "Select Page",
        [
            "🏠 Dashboard",
            "📚 Literature Review",
            "🤝 Collaborations",
            "💰 Grants",
            "📈 Trends",
            "📄 Publications",
            "✅ Approvals",
            "💬 Feedback",
            "⚙️ Settings"
        ]
    )

    st.divider()
    st.caption(f"Version {config.APP_VERSION}")
    st.caption(f"Environment: {config.ENVIRONMENT}")

# Main content
if page == "🏠 Dashboard":
    st.markdown('<div class="main-header">🔬 Research Intelligence Dashboard</div>', unsafe_allow_html=True)

    # System stats
    try:
        stats = db.get_database_stats()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Researchers", stats.get('researchers', 0))
        with col2:
            st.metric("Publications", stats.get('publications', 0))
        with col3:
            st.metric("Grants", stats.get('grants', 0))
        with col4:
            st.metric("Collaborations", stats.get('collaborations', 0))

        st.divider()

        # Quick Actions
        st.subheader("🚀 Quick Actions")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("📚 Run Literature Review", use_container_width=True):
                st.info("Select 'Literature Review' from the sidebar to get started")

        with col2:
            if st.button("🤝 Find Collaborators", use_container_width=True):
                st.info("Select 'Collaborations' from the sidebar to get started")

        with col3:
            if st.button("💰 Match Grants", use_container_width=True):
                st.info("Select 'Grants' from the sidebar to get started")

        st.divider()

        # Recent Activity
        st.subheader("📊 Database Statistics")

        stats_data = {
            "Table": list(stats.keys()),
            "Count": list(stats.values())
        }
        st.dataframe(stats_data, use_container_width=True)

    except Exception as e:
        st.error(f"Error loading dashboard: {str(e)}")
        logger.error(f"Dashboard error: {str(e)}")

elif page == "📚 Literature Review":
    st.header("📚 Literature Review Analysis")

    researchers = db.get_all_researchers()

    if not researchers:
        st.warning("⚠️ No researchers in database. Please add researchers first.")

        with st.expander("➕ Add Sample Researcher"):
            name = st.text_input("Name", "Dr. Jane Smith")
            email = st.text_input("Email", "jane.smith@university.edu")
            institution = st.text_input("Institution", "MIT")
            domain = st.text_input("Research Domain", "Computer Science")

            if st.button("Add Researcher"):
                try:
                    researcher_id = db.add_researcher({
                        'name': name,
                        'email': email,
                        'institution': institution,
                        'research_domain': domain,
                        'h_index': 10,
                        'total_citations': 500,
                        'total_publications': 20
                    })
                    st.success(f"✅ Added researcher with ID: {researcher_id}")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    else:
        researcher_options = {f"{r['id']}: {r['name']}": r['id'] for r in researchers}
        selected = st.selectbox("Select Researcher", list(researcher_options.keys()))
        researcher_id = researcher_options[selected]

        keywords = st.text_input("Keywords (comma-separated)", "")
        keyword_list = [k.strip() for k in keywords.split(",")] if keywords else []

        if st.button("🔍 Analyze Literature", type="primary"):
            with st.spinner("Running literature review analysis..."):
                try:
                    result = orchestrator.analyze_literature_review(
                        researcher_id,
                        keywords=keyword_list
                    )
                    st.success("✅ Analysis Complete!")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    logger.error(f"Literature review error: {str(e)}")

elif page == "🤝 Collaborations":
    st.header("🤝 Collaboration Discovery")

    researchers = db.get_all_researchers()

    if not researchers:
        st.warning("⚠️ No researchers in database. Please add researchers first.")
    else:
        researcher_options = {f"{r['id']}: {r['name']}": r['id'] for r in researchers}
        selected = st.selectbox("Select Researcher", list(researcher_options.keys()))
        researcher_id = researcher_options[selected]

        research_goals = st.text_area("Research Goals (optional)", "")

        if st.button("🔍 Discover Collaborations", type="primary"):
            with st.spinner("Finding collaboration opportunities..."):
                try:
                    result = orchestrator.discover_collaborations(
                        researcher_id,
                        research_goals=research_goals if research_goals else None
                    )
                    st.success("✅ Analysis Complete!")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    logger.error(f"Collaboration discovery error: {str(e)}")

elif page == "💰 Grants":
    st.header("💰 Grant Matching")

    researchers = db.get_all_researchers()

    if not researchers:
        st.warning("⚠️ No researchers in database. Please add researchers first.")
    else:
        researcher_options = {f"{r['id']}: {r['name']}": r['id'] for r in researchers}
        selected = st.selectbox("Select Researcher", list(researcher_options.keys()))
        researcher_id = researcher_options[selected]

        research_goals = st.text_area("Research Goals (optional)", "")

        if st.button("🔍 Match Grants", type="primary"):
            with st.spinner("Matching grant opportunities..."):
                try:
                    result = orchestrator.match_grants(
                        researcher_id,
                        research_goals=research_goals if research_goals else None
                    )
                    st.success("✅ Analysis Complete!")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    logger.error(f"Grant matching error: {str(e)}")

elif page == "📈 Trends":
    st.header("📈 Research Trend Analysis")

    domain = st.text_input("Research Domain", "Computer Science")

    if st.button("🔍 Analyze Trends", type="primary"):
        with st.spinner("Analyzing research trends..."):
            try:
                result = orchestrator.analyze_research_trends(domain)
                st.success("✅ Analysis Complete!")
                st.markdown(result)
            except Exception as e:
                st.error(f"Error: {str(e)}")
                logger.error(f"Trend analysis error: {str(e)}")

elif page == "📄 Publications":
    st.header("📄 Publication Analysis")

    st.subheader("🎯 Predict Publication Impact")

    title = st.text_input("Manuscript Title")
    abstract = st.text_area("Abstract")
    domain = st.text_input("Research Domain", "Computer Science")
    keywords = st.text_input("Keywords (comma-separated)", "")

    if st.button("🔍 Predict Impact", type="primary"):
        if title and abstract:
            with st.spinner("Predicting publication impact..."):
                try:
                    manuscript_data = {
                        'title': title,
                        'abstract': abstract,
                        'research_domain': domain,
                        'keywords': [k.strip() for k in keywords.split(",")],
                        'authors': []
                    }
                    result = orchestrator.predict_publication_impact(manuscript_data)
                    st.success("✅ Analysis Complete!")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    logger.error(f"Impact prediction error: {str(e)}")
        else:
            st.warning("Please provide title and abstract")

elif page == "✅ Approvals":
    st.header("✅ Approval Management")

    tab1, tab2, tab3 = st.tabs(["Submit Request", "Pending Approvals", "Statistics"])

    with tab1:
        st.subheader("Submit Approval Request")

        request_type = st.selectbox(
            "Request Type",
            approval_manager.VALID_REQUEST_TYPES
        )
        priority = st.selectbox("Priority", approval_manager.VALID_PRIORITIES)
        requested_by = st.text_input("Requested By", "user@example.com")
        comments = st.text_area("Comments")

        if st.button("Submit Request"):
            try:
                request_id = approval_manager.submit_approval_request(
                    request_type,
                    {"description": "Request submitted via web interface"},
                    requested_by,
                    priority,
                    comments
                )
                st.success(f"✅ Request submitted with ID: {request_id}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.subheader("Pending Approval Requests")

        try:
            pending = approval_manager.get_pending_requests()
            if pending:
                for req in pending:
                    with st.expander(f"Request #{req['id']} - {req['request_type']} ({req['priority']})"):
                        st.write(f"**Requested by:** {req['requested_by']}")
                        st.write(f"**Requested at:** {req['requested_at']}")
                        st.write(f"**Comments:** {req.get('comments', 'None')}")
            else:
                st.info("No pending requests")
        except Exception as e:
            st.error(f"Error: {str(e)}")

    with tab3:
        st.subheader("Approval Statistics")

        try:
            stats = approval_manager.get_approval_statistics()

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Requests", stats['total_requests'])
            with col2:
                st.metric("Pending", stats['pending_count'])
            with col3:
                st.metric("Approval Rate", f"{stats['approval_rate']:.1%}")
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif page == "💬 Feedback":
    st.header("💬 Feedback System")

    tab1, tab2 = st.tabs(["Submit Feedback", "Statistics"])

    with tab1:
        st.subheader("Submit Feedback")

        feedback_type = st.selectbox(
            "Feedback Type",
            feedback_handler.VALID_FEEDBACK_TYPES
        )
        rating = st.slider("Rating", 1, 5, 3)
        comments = st.text_area("Comments")
        submitted_by = st.text_input("Your Email", "user@example.com")

        if st.button("Submit Feedback"):
            try:
                feedback_id = feedback_handler.submit_feedback(
                    feedback_type,
                    rating,
                    comments,
                    submitted_by
                )
                st.success(f"✅ Feedback submitted with ID: {feedback_id}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

    with tab2:
        st.subheader("Feedback Statistics")

        try:
            stats = feedback_handler.get_feedback_statistics()

            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Feedback", stats['total_feedback'])
            with col2:
                st.metric("Average Rating", f"{stats['overall_avg_rating']:.1f} / 5.0")

            st.divider()

            st.subheader("Rating Distribution")
            rating_data = {
                "Stars": [1, 2, 3, 4, 5],
                "Count": [
                    stats['1_star_count'],
                    stats['2_star_count'],
                    stats['3_star_count'],
                    stats['4_star_count'],
                    stats['5_star_count']
                ]
            }
            st.bar_chart(rating_data, x="Stars", y="Count")

        except Exception as e:
            st.error(f"Error: {str(e)}")

elif page == "⚙️ Settings":
    st.header("⚙️ System Settings")

    st.subheader("Configuration")

    config_data = {
        "Setting": [
            "Application Name",
            "Version",
            "Environment",
            "AI Model",
            "Web Port",
            "API Port",
            "Database Path",
            "Log Level"
        ],
        "Value": [
            config.APP_NAME,
            config.APP_VERSION,
            config.ENVIRONMENT,
            config.AI_MODEL,
            config.WEB_PORT,
            config.API_PORT,
            config.DATABASE_PATH,
            config.LOG_LEVEL
        ]
    }

    st.dataframe(config_data, use_container_width=True)

    st.divider()

    st.subheader("Database Statistics")
    try:
        stats = db.get_database_stats()
        st.json(stats)
    except Exception as e:
        st.error(f"Error: {str(e)}")

# Footer
st.divider()
st.caption("🔬 Research Intelligence System - Empowering researchers with AI-driven insights")
