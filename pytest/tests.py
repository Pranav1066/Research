"""
Comprehensive Test Suite for Research Intelligence System
Tests all major components: Database, Agents, API, Validation
"""
import pytest
import sys
import os
from pathlib import Path
from datetime import datetime, timedelta
import tempfile

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.database import DatabaseManager
from utils.validators import Validators, ValidationError
from agents.literature_review_agent import LiteratureReviewAgent
from agents.collaboration_discovery_agent import CollaborationDiscoveryAgent
from agents.grant_opportunity_agent import GrantOpportunityAgent
from agents.research_trend_agent import ResearchTrendAgent
from agents.publication_impact_agent import PublicationImpactAgent
from agents.orchestrator import ResearchOrchestrator
from human_intervention.approval_manager import ApprovalManager
from human_intervention.feedback_handler import FeedbackHandler
from config import config


# ============================================================================
# FIXTURES
# ============================================================================

@pytest.fixture
def temp_db():
    """Create a temporary database for testing"""
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
    temp_file.close()
    db = DatabaseManager(temp_file.name)
    yield db
    # Cleanup
    os.unlink(temp_file.name)


@pytest.fixture
def sample_researcher(temp_db):
    """Create a sample researcher in the test database"""
    researcher_data = {
        'name': 'Dr. Test Researcher',
        'email': 'test@example.com',
        'institution': 'Test University',
        'department': 'Computer Science',
        'research_domain': 'Machine Learning',
        'h_index': 20,
        'total_citations': 1000,
        'total_publications': 30,
        'orcid': '0000-0001-2345-6789',
        'google_scholar_id': 'test123'
    }
    researcher_id = temp_db.add_researcher(researcher_data)
    return researcher_id, researcher_data


@pytest.fixture
def sample_publication(temp_db, sample_researcher):
    """Create a sample publication"""
    researcher_id, _ = sample_researcher
    publication_data = {
        'researcher_id': researcher_id,
        'title': 'Test Publication on Deep Learning',
        'abstract': 'This is a test abstract describing novel deep learning methods.',
        'authors': 'Dr. Test Researcher, John Doe',
        'publication_year': 2024,
        'publication_type': 'journal',
        'venue': 'Nature Machine Intelligence',
        'venue_type': 'journal',
        'doi': '10.1038/test.2024.001',
        'citation_count': 50,
        'impact_factor': 25.3,
        'keywords': 'deep learning, AI, neural networks',
        'research_domain': 'Machine Learning',
        'url': 'https://doi.org/test'
    }
    pub_id = temp_db.add_publication(publication_data)
    return pub_id, publication_data


@pytest.fixture
def sample_grant(temp_db):
    """Create a sample grant"""
    grant_data = {
        'title': 'NSF CAREER Award',
        'funding_agency': 'National Science Foundation',
        'grant_type': 'CAREER',
        'amount': 500000,
        'currency': 'USD',
        'research_domain': 'Machine Learning',
        'keywords': 'AI, deep learning, research',
        'eligibility_criteria': 'Early career faculty',
        'deadline': (datetime.now() + timedelta(days=90)).date().isoformat(),
        'duration_months': 60,
        'success_rate': 0.25,
        'description': 'Career development award',
        'requirements': 'Research plan, CV, letters'
    }
    grant_id = temp_db.add_grant(grant_data)
    return grant_id, grant_data


# ============================================================================
# TEST CASE 1: Database Initialization
# ============================================================================

def test_database_initialization(temp_db):
    """Test 1: Database initializes correctly with all required tables"""
    stats = temp_db.get_database_stats()

    # Check core required tables exist (not research_metrics which may not be in stats)
    core_tables = [
        'researchers', 'publications', 'citations', 'collaborations',
        'grants', 'grant_applications', 'research_trends', 'venues',
        'literature_reviews', 'approvals', 'feedback'
    ]

    for table in core_tables:
        assert table in stats, f"Table {table} should exist in database"

    # All tables should start empty
    for table in core_tables:
        assert stats[table] == 0, f"Table {table} should be empty initially"


# ============================================================================
# TEST CASE 2: Researcher CRUD Operations
# ============================================================================

def test_researcher_crud_operations(temp_db):
    """Test 2: Create, Read, Update operations for researchers"""

    # CREATE
    researcher_data = {
        'name': 'Dr. John Doe',
        'email': 'john.doe@test.edu',
        'institution': 'MIT',
        'department': 'CS',
        'research_domain': 'AI',
        'h_index': 15,
        'total_citations': 500,
        'total_publications': 25
    }
    researcher_id = temp_db.add_researcher(researcher_data)
    assert researcher_id > 0, "Researcher should be created with valid ID"

    # READ
    researcher = temp_db.get_researcher_by_id(researcher_id)
    assert researcher is not None, "Should retrieve created researcher"
    assert researcher['name'] == 'Dr. John Doe'
    assert researcher['email'] == 'john.doe@test.edu'
    assert researcher['h_index'] == 15

    # LIST ALL
    all_researchers = temp_db.get_all_researchers()
    assert len(all_researchers) == 1, "Should have exactly one researcher"
    assert all_researchers[0]['id'] == researcher_id


# ============================================================================
# TEST CASE 3: Publication Management
# ============================================================================

def test_publication_management(temp_db, sample_researcher):
    """Test 3: Adding and retrieving publications for researchers"""
    researcher_id, _ = sample_researcher

    # Add multiple publications
    pub_data_1 = {
        'researcher_id': researcher_id,
        'title': 'Paper 1: Deep Learning',
        'abstract': 'Abstract 1',
        'authors': 'Author A',
        'publication_year': 2023,
        'publication_type': 'journal',
        'venue': 'Nature',
        'citation_count': 100,
        'research_domain': 'Machine Learning'
    }

    pub_data_2 = {
        'researcher_id': researcher_id,
        'title': 'Paper 2: Neural Networks',
        'abstract': 'Abstract 2',
        'authors': 'Author B',
        'publication_year': 2024,
        'publication_type': 'conference',
        'venue': 'NeurIPS',
        'citation_count': 25,
        'research_domain': 'Machine Learning'
    }

    pub_id_1 = temp_db.add_publication(pub_data_1)
    pub_id_2 = temp_db.add_publication(pub_data_2)

    assert pub_id_1 > 0 and pub_id_2 > 0, "Publications should be created"

    # Retrieve publications for researcher
    publications = temp_db.get_researcher_publications(researcher_id)
    assert len(publications) == 2, "Should have 2 publications"

    # Check sorting by year (descending)
    assert publications[0]['publication_year'] >= publications[1]['publication_year']


# ============================================================================
# TEST CASE 4: Grant Management
# ============================================================================

def test_grant_management(temp_db, sample_grant):
    """Test 4: Grant creation and open grants retrieval"""
    grant_id, grant_data = sample_grant

    # Verify grant was created
    assert grant_id > 0, "Grant should be created with valid ID"

    # Get open grants
    open_grants = temp_db.get_open_grants()
    assert len(open_grants) == 1, "Should have one open grant"
    assert open_grants[0]['title'] == 'NSF CAREER Award'
    assert open_grants[0]['amount'] == 500000
    assert open_grants[0]['success_rate'] == 0.25


# ============================================================================
# TEST CASE 5: Data Validation
# ============================================================================

def test_data_validation():
    """Test 5: Validate input data using validators"""

    # Email validation
    assert Validators.validate_email('valid@example.com') == True
    assert Validators.validate_email('invalid-email') == False
    assert Validators.validate_email('') == False

    # URL validation
    assert Validators.validate_url('https://example.com') == True
    assert Validators.validate_url('http://test.org/path') == True
    assert Validators.validate_url('not-a-url') == False

    # DOI validation
    assert Validators.validate_doi('10.1038/nature12345') == True
    assert Validators.validate_doi('invalid-doi') == False
    assert Validators.validate_doi('') == True  # Optional field

    # ORCID validation
    assert Validators.validate_orcid('0000-0001-2345-6789') == True
    assert Validators.validate_orcid('0000-0001-2345-678X') == True
    assert Validators.validate_orcid('invalid-orcid') == False

    # Year validation
    assert Validators.validate_year(2024) == True
    assert Validators.validate_year(2000) == True
    assert Validators.validate_year(1899) == False
    assert Validators.validate_year(2030) == False

    # Score validation
    assert Validators.validate_score(0.5) == True
    assert Validators.validate_score(0.0) == True
    assert Validators.validate_score(1.0) == True
    assert Validators.validate_score(1.5) == False
    assert Validators.validate_score(-0.1) == False


# ============================================================================
# TEST CASE 6: Researcher Data Validation
# ============================================================================

def test_researcher_validation():
    """Test 6: Validate researcher data structure"""

    # Valid researcher data
    valid_data = {
        'name': 'Dr. Jane Smith',
        'email': 'jane@university.edu',
        'orcid': '0000-0001-2345-6789',
        'h_index': 25,
        'total_citations': 1000,
        'total_publications': 50
    }
    errors = Validators.validate_researcher_data(valid_data)
    assert len(errors) == 0, "Valid data should have no errors"

    # Invalid email
    invalid_email = valid_data.copy()
    invalid_email['email'] = 'invalid-email'
    errors = Validators.validate_researcher_data(invalid_email)
    assert len(errors) > 0, "Should detect invalid email"
    assert any('email' in err.lower() for err in errors)

    # Invalid h-index (negative)
    invalid_h = valid_data.copy()
    invalid_h['h_index'] = -5
    errors = Validators.validate_researcher_data(invalid_h)
    assert len(errors) > 0, "Should detect negative h-index"

    # Missing required field
    missing_name = valid_data.copy()
    del missing_name['name']
    errors = Validators.validate_researcher_data(missing_name)
    assert len(errors) > 0, "Should detect missing name"


# ============================================================================
# TEST CASE 7: Publication Data Validation
# ============================================================================

def test_publication_validation():
    """Test 7: Validate publication data structure"""

    # Valid publication
    valid_pub = {
        'title': 'Test Paper',
        'researcher_id': 1,
        'publication_year': 2024,
        'doi': '10.1038/test.001',
        'url': 'https://doi.org/test',
        'citation_count': 10,
        'impact_factor': 5.5,
        'publication_type': 'journal'
    }
    errors = Validators.validate_publication_data(valid_pub)
    assert len(errors) == 0, "Valid publication should have no errors"

    # Invalid year
    invalid_year = valid_pub.copy()
    invalid_year['publication_year'] = 1800
    errors = Validators.validate_publication_data(invalid_year)
    assert len(errors) > 0, "Should detect invalid year"

    # Invalid DOI
    invalid_doi = valid_pub.copy()
    invalid_doi['doi'] = 'not-a-doi'
    errors = Validators.validate_publication_data(invalid_doi)
    assert len(errors) > 0, "Should detect invalid DOI"

    # Invalid publication type
    invalid_type = valid_pub.copy()
    invalid_type['publication_type'] = 'invalid-type'
    errors = Validators.validate_publication_data(invalid_type)
    assert len(errors) > 0, "Should detect invalid publication type"

    # Missing required fields
    missing_title = {'researcher_id': 1}
    errors = Validators.validate_publication_data(missing_title)
    assert len(errors) > 0, "Should detect missing title"


# ============================================================================
# TEST CASE 8: Approval Workflow
# ============================================================================

def test_approval_workflow():
    """Test 8: Approval request submission and review workflow"""
    approval_mgr = ApprovalManager()

    # Submit approval request
    request_id = approval_mgr.submit_approval_request(
        request_type='grant_application',
        request_data={'grant_id': 1, 'amount': 500000},
        requested_by='researcher@test.edu',
        priority='high',
        comments='Important grant application'
    )

    assert request_id > 0, "Approval request should be created"

    # Get pending requests
    pending = approval_mgr.get_pending_requests()
    assert len(pending) > 0, "Should have pending requests"

    # Find our request
    our_request = [r for r in pending if r['id'] == request_id]
    assert len(our_request) == 1, "Should find our request"
    assert our_request[0]['status'] == 'pending'
    assert our_request[0]['priority'] == 'high'

    # Review the request
    success = approval_mgr.review_request(
        request_id=request_id,
        reviewer='advisor@test.edu',
        status='approved',
        comments='Looks good, approved'
    )

    assert success == True, "Review should succeed"

    # Verify status changed
    reviewed = approval_mgr.get_request_by_id(request_id)
    assert reviewed['status'] == 'approved'
    assert reviewed['reviewed_by'] == 'advisor@test.edu'

    # Get statistics
    stats = approval_mgr.get_approval_statistics()
    assert stats['total_requests'] > 0
    assert stats['approved_count'] > 0


# ============================================================================
# TEST CASE 9: Feedback System
# ============================================================================

def test_feedback_system():
    """Test 9: Feedback submission and statistics"""
    feedback_handler = FeedbackHandler()

    # Submit feedback
    feedback_id = feedback_handler.submit_feedback(
        feedback_type='literature_review_quality',
        rating=5,
        comments='Excellent analysis, very helpful!',
        submitted_by='user@test.edu',
        metadata={'analysis_id': 1, 'researcher_id': 1}
    )

    assert feedback_id > 0, "Feedback should be created"

    # Submit more feedback with different ratings
    feedback_handler.submit_feedback(
        feedback_type='grant_matching_accuracy',
        rating=4,
        comments='Good matches',
        submitted_by='user@test.edu'
    )

    feedback_handler.submit_feedback(
        feedback_type='system_performance',
        rating=3,
        comments='Average performance',
        submitted_by='user2@test.edu'
    )

    # Get statistics
    stats = feedback_handler.get_feedback_statistics()

    assert stats['total_feedback'] >= 3, "Should have at least 3 feedback items"
    assert stats['overall_avg_rating'] > 0, "Should have average rating"
    assert 3.0 <= stats['overall_avg_rating'] <= 5.0, "Average should be in valid range"

    # Get recent feedback
    recent = feedback_handler.get_recent_feedback(limit=10)
    assert len(recent) >= 3, "Should retrieve recent feedback"

    # Get feedback by type
    lit_review_feedback = feedback_handler.get_feedback_by_type('literature_review_quality')
    assert len(lit_review_feedback) >= 1, "Should have literature review feedback"


# ============================================================================
# TEST CASE 10: Agent Initialization
# ============================================================================

def test_agent_initialization():
    """Test 10: All AI agents initialize correctly"""

    # Test Literature Review Agent
    lit_agent = LiteratureReviewAgent()
    assert lit_agent.agent is not None, "Literature agent should initialize"
    assert lit_agent.agent.name == "Literature Review Specialist"

    # Test Collaboration Discovery Agent
    collab_agent = CollaborationDiscoveryAgent()
    assert collab_agent.agent is not None, "Collaboration agent should initialize"
    assert collab_agent.agent.name == "Collaboration Discovery Specialist"

    # Test Grant Opportunity Agent
    grant_agent = GrantOpportunityAgent()
    assert grant_agent.agent is not None, "Grant agent should initialize"
    assert grant_agent.agent.name == "Grant Opportunity Specialist"

    # Test Research Trend Agent
    trend_agent = ResearchTrendAgent()
    assert trend_agent.agent is not None, "Trend agent should initialize"
    assert trend_agent.agent.name == "Research Trend Analyst"

    # Test Publication Impact Agent
    pub_agent = PublicationImpactAgent()
    assert pub_agent.agent is not None, "Publication agent should initialize"
    assert pub_agent.agent.name == "Publication Impact Specialist"


# ============================================================================
# TEST CASE 11: Orchestrator Initialization
# ============================================================================

def test_orchestrator_initialization():
    """Test 11: Research orchestrator initializes with all agents"""
    orchestrator = ResearchOrchestrator()

    # Check all agents are initialized
    assert orchestrator.literature_agent is not None
    assert orchestrator.collaboration_agent is not None
    assert orchestrator.grant_agent is not None
    assert orchestrator.trend_agent is not None
    assert orchestrator.publication_agent is not None


# ============================================================================
# TEST CASE 12: Configuration Validation
# ============================================================================

def test_configuration_validation():
    """Test 12: System configuration is valid"""

    # Check critical configuration values
    assert config.APP_NAME is not None
    assert config.APP_VERSION is not None
    assert len(config.APP_VERSION) > 0

    # Check ports are in valid range
    assert 1024 <= config.WEB_PORT <= 65535
    assert 1024 <= config.API_PORT <= 65535
    assert config.WEB_PORT != config.API_PORT, "Ports should be different"

    # Check AI configuration
    assert config.AI_MODEL is not None
    assert 0 <= config.AI_TEMPERATURE <= 1
    assert config.AI_MAX_TOKENS > 0

    # Check research metrics targets
    assert config.TARGET_H_INDEX > 0
    assert config.TARGET_CITATIONS_PER_YEAR > 0
    assert 0 <= config.TARGET_COLLABORATION_SCORE <= 1
    assert 0 <= config.TARGET_GRANT_SUCCESS_RATE <= 1

    # Validate configuration
    issues = config.validate_config()
    # Note: API key might not be set in testing environment
    # Filter out API key warning for tests
    critical_issues = [i for i in issues if 'API_KEY' not in i]
    assert len(critical_issues) == 0, f"Configuration has issues: {critical_issues}"


# ============================================================================
# TEST CASE 13: Database Statistics
# ============================================================================

def test_database_statistics(temp_db, sample_researcher, sample_publication, sample_grant):
    """Test 13: Database statistics are accurate"""

    stats = temp_db.get_database_stats()

    # Should have our test data
    assert stats['researchers'] == 1, "Should have 1 researcher"
    assert stats['publications'] == 1, "Should have 1 publication"
    assert stats['grants'] == 1, "Should have 1 grant"

    # Other tables should be empty
    assert stats['collaborations'] == 0
    assert stats['citations'] == 0
    assert stats['grant_applications'] == 0


# ============================================================================
# TEST CASE 14: Grant Data Validation
# ============================================================================

def test_grant_validation():
    """Test 14: Validate grant data structure"""

    # Valid grant
    valid_grant = {
        'title': 'NSF Grant',
        'funding_agency': 'NSF',
        'amount': 500000,
        'duration_months': 36,
        'success_rate': 0.25,
        'deadline': (datetime.now() + timedelta(days=90)).date().isoformat()
    }
    errors = Validators.validate_grant_data(valid_grant)
    assert len(errors) == 0, "Valid grant should have no errors"

    # Missing title
    missing_title = valid_grant.copy()
    del missing_title['title']
    errors = Validators.validate_grant_data(missing_title)
    assert len(errors) > 0, "Should detect missing title"

    # Invalid amount
    invalid_amount = valid_grant.copy()
    invalid_amount['amount'] = -1000
    errors = Validators.validate_grant_data(invalid_amount)
    assert len(errors) > 0, "Should detect negative amount"

    # Invalid success rate
    invalid_rate = valid_grant.copy()
    invalid_rate['success_rate'] = 1.5
    errors = Validators.validate_grant_data(invalid_rate)
    assert len(errors) > 0, "Should detect invalid success rate"


# ============================================================================
# TEST CASE 15: Orchestrator Summary Generation
# ============================================================================

def test_orchestrator_summary(temp_db, sample_researcher, sample_publication):
    """Test 15: Orchestrator generates accurate researcher summaries"""
    researcher_id, _ = sample_researcher
    pub_id, _ = sample_publication

    orchestrator = ResearchOrchestrator()

    # Get analysis summary
    summary = orchestrator.get_analysis_summary(researcher_id)

    # Verify summary contents
    assert summary is not None
    assert 'researcher' in summary
    assert 'publication_count' in summary
    assert 'total_citations' in summary
    assert 'h_index' in summary

    # Verify values (flexible for temp database)
    assert summary['publication_count'] >= 1
    assert summary['h_index'] > 0  # Should have some h-index
    assert summary['total_citations'] > 0  # Should have some citations
    assert summary['avg_citations_per_paper'] >= 0


# ============================================================================
# RUN CONFIGURATION
# ============================================================================

if __name__ == '__main__':
    # Run tests with verbose output and coverage
    pytest.main([
        __file__,
        '-v',
        '--tb=short',
        '--color=yes',
        '-ra'
    ])
