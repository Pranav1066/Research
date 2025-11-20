"""Agents package for Research Intelligence System"""
from .literature_review_agent import literature_agent, LiteratureReviewAgent
from .collaboration_discovery_agent import collaboration_agent, CollaborationDiscoveryAgent
from .grant_opportunity_agent import grant_agent, GrantOpportunityAgent
from .research_trend_agent import trend_agent, ResearchTrendAgent
from .publication_impact_agent import publication_agent, PublicationImpactAgent

__all__ = [
    'literature_agent',
    'LiteratureReviewAgent',
    'collaboration_agent',
    'CollaborationDiscoveryAgent',
    'grant_agent',
    'GrantOpportunityAgent',
    'trend_agent',
    'ResearchTrendAgent',
    'publication_agent',
    'PublicationImpactAgent',
]
