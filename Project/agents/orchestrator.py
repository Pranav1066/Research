"""
Research Intelligence Orchestrator
Coordinates all research agents and manages comprehensive analyses
"""
import logging
from typing import Dict, Any
from datetime import datetime

from agents.literature_review_agent import literature_agent
from agents.collaboration_discovery_agent import collaboration_agent
from agents.grant_opportunity_agent import grant_agent
from agents.research_trend_agent import trend_agent
from agents.publication_impact_agent import publication_agent
from utils.database import db

logger = logging.getLogger(__name__)


class ResearchOrchestrator:
    """
    Central orchestrator for Research Intelligence System
    Coordinates all specialized agents and manages comprehensive analyses
    """

    def __init__(self):
        """Initialize the orchestrator"""
        self.literature_agent = literature_agent
        self.collaboration_agent = collaboration_agent
        self.grant_agent = grant_agent
        self.trend_agent = trend_agent
        self.publication_agent = publication_agent
        logger.info("Research Orchestrator initialized")

    def analyze_literature_review(self, researcher_id: int, **kwargs) -> str:
        """
        Conduct literature review analysis

        Args:
            researcher_id: Researcher ID
            **kwargs: Additional parameters (keywords, date_range, etc.)

        Returns:
            Literature review analysis
        """
        logger.info(f"Starting literature review for researcher {researcher_id}")

        try:
            # Gather data
            researcher = db.get_researcher_by_id(researcher_id)
            publications = db.get_researcher_publications(researcher_id)

            # Prepare review data
            review_data = {
                'research_domain': researcher.get('research_domain'),
                'keywords': kwargs.get('keywords', []),
                'publications': publications,
                'date_range': kwargs.get('date_range', {}),
                'researcher_context': researcher
            }

            # Run analysis
            result = self.literature_agent.analyze_literature(review_data)
            logger.info("Literature review completed successfully")
            return result

        except Exception as e:
            logger.error(f"Literature review failed: {str(e)}")
            raise

    def discover_collaborations(self, researcher_id: int, **kwargs) -> str:
        """
        Discover collaboration opportunities

        Args:
            researcher_id: Researcher ID
            **kwargs: Additional parameters

        Returns:
            Collaboration recommendations
        """
        logger.info(f"Discovering collaborations for researcher {researcher_id}")

        try:
            # Gather data
            researcher = db.get_researcher_by_id(researcher_id)
            existing_collab = db.get_researcher_collaborations(researcher_id)

            # Get potential collaborators (all other researchers)
            all_researchers = db.get_all_researchers()
            potential = [r for r in all_researchers if r['id'] != researcher_id]

            # Prepare data
            collab_data = {
                'researcher': researcher,
                'potential_collaborators': potential[:50],  # Limit for performance
                'existing_collaborations': existing_collab,
                'research_goals': kwargs.get('research_goals')
            }

            # Run analysis
            result = self.collaboration_agent.discover_collaborations(collab_data)
            logger.info("Collaboration discovery completed successfully")
            return result

        except Exception as e:
            logger.error(f"Collaboration discovery failed: {str(e)}")
            raise

    def match_grants(self, researcher_id: int, **kwargs) -> str:
        """
        Match researcher with grant opportunities

        Args:
            researcher_id: Researcher ID
            **kwargs: Additional parameters

        Returns:
            Grant matching recommendations
        """
        logger.info(f"Matching grants for researcher {researcher_id}")

        try:
            # Gather data
            researcher = db.get_researcher_by_id(researcher_id)
            researcher['grant_history'] = db.get_grant_applications(researcher_id)

            available_grants = db.get_open_grants()

            # Prepare data
            matching_data = {
                'researcher': researcher,
                'available_grants': available_grants,
                'research_goals': kwargs.get('research_goals'),
                'constraints': kwargs.get('constraints', {})
            }

            # Run analysis
            result = self.grant_agent.match_grants(matching_data)
            logger.info("Grant matching completed successfully")
            return result

        except Exception as e:
            logger.error(f"Grant matching failed: {str(e)}")
            raise

    def analyze_research_trends(self, research_domain: str, **kwargs) -> str:
        """
        Analyze research trends in a domain

        Args:
            research_domain: Research domain to analyze
            **kwargs: Additional parameters

        Returns:
            Trend analysis
        """
        logger.info(f"Analyzing trends for domain: {research_domain}")

        try:
            # Gather publications in domain
            query = "SELECT * FROM publications WHERE research_domain = ? ORDER BY publication_year DESC"
            publications = db.execute_query(query, (research_domain,))

            # Get known trends
            query = "SELECT * FROM research_trends WHERE research_domain = ?"
            trends = db.execute_query(query, (research_domain,))

            # Prepare data
            trend_data = {
                'research_domain': research_domain,
                'time_period': kwargs.get('time_period', {}),
                'publications': publications,
                'keywords': kwargs.get('keywords', []),
                'known_trends': trends
            }

            # Run analysis
            result = self.trend_agent.analyze_trends(trend_data)
            logger.info("Trend analysis completed successfully")
            return result

        except Exception as e:
            logger.error(f"Trend analysis failed: {str(e)}")
            raise

    def predict_publication_impact(self, manuscript_data: Dict[str, Any]) -> str:
        """
        Predict publication impact

        Args:
            manuscript_data: Manuscript information

        Returns:
            Impact prediction
        """
        logger.info(f"Predicting impact for: {manuscript_data.get('title', 'Unknown')[:50]}")

        try:
            result = self.publication_agent.predict_impact(manuscript_data)
            logger.info("Impact prediction completed successfully")
            return result

        except Exception as e:
            logger.error(f"Impact prediction failed: {str(e)}")
            raise

    def recommend_publication_venues(self, manuscript_data: Dict[str, Any]) -> str:
        """
        Recommend publication venues

        Args:
            manuscript_data: Manuscript and author information

        Returns:
            Venue recommendations
        """
        logger.info(f"Recommending venues for: {manuscript_data.get('title', 'Unknown')[:50]}")

        try:
            # Add available venues from database
            venues = db.get_top_venues()
            manuscript_data['available_venues'] = venues

            result = self.publication_agent.recommend_venues(manuscript_data)
            logger.info("Venue recommendation completed successfully")
            return result

        except Exception as e:
            logger.error(f"Venue recommendation failed: {str(e)}")
            raise

    def comprehensive_researcher_analysis(self, researcher_id: int) -> Dict[str, str]:
        """
        Perform comprehensive analysis across all dimensions

        Args:
            researcher_id: Researcher ID

        Returns:
            Dictionary with all analysis results
        """
        logger.info(f"Starting comprehensive analysis for researcher {researcher_id}")

        results = {}

        try:
            # Literature Review
            logger.info("Running literature review...")
            results['literature_review'] = self.analyze_literature_review(researcher_id)

            # Collaboration Discovery
            logger.info("Discovering collaborations...")
            results['collaborations'] = self.discover_collaborations(researcher_id)

            # Grant Matching
            logger.info("Matching grants...")
            results['grants'] = self.match_grants(researcher_id)

            # Get researcher domain for trend analysis
            researcher = db.get_researcher_by_id(researcher_id)
            if researcher and researcher.get('research_domain'):
                logger.info("Analyzing research trends...")
                results['trends'] = self.analyze_research_trends(researcher['research_domain'])

            logger.info("Comprehensive analysis completed successfully")
            return results

        except Exception as e:
            logger.error(f"Comprehensive analysis failed: {str(e)}")
            raise

    def get_analysis_summary(self, researcher_id: int) -> Dict[str, Any]:
        """
        Get summary statistics for a researcher

        Args:
            researcher_id: Researcher ID

        Returns:
            Summary dictionary
        """
        try:
            researcher = db.get_researcher_by_id(researcher_id)
            publications = db.get_researcher_publications(researcher_id)
            collaborations = db.get_researcher_collaborations(researcher_id)
            grant_apps = db.get_grant_applications(researcher_id)

            summary = {
                'researcher': researcher,
                'publication_count': len(publications),
                'total_citations': researcher.get('total_citations', 0),
                'h_index': researcher.get('h_index', 0),
                'collaboration_count': len(collaborations),
                'grant_application_count': len(grant_apps),
                'grant_success_rate': self._calculate_grant_success_rate(grant_apps),
                'avg_citations_per_paper': (
                    researcher.get('total_citations', 0) / len(publications)
                    if publications else 0
                ),
                'recent_publications': publications[:5] if publications else []
            }

            return summary

        except Exception as e:
            logger.error(f"Failed to get analysis summary: {str(e)}")
            raise

    def _calculate_grant_success_rate(self, applications: list) -> float:
        """Calculate grant success rate"""
        if not applications:
            return 0.0

        awarded = len([a for a in applications if a.get('status') == 'awarded'])
        return awarded / len(applications) if applications else 0.0


# Global orchestrator instance
orchestrator = ResearchOrchestrator()
