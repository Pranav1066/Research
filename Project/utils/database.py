"""
Database utilities for Research Intelligence System
Handles SQLite database operations with comprehensive schema
"""
import sqlite3
import json
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime
from pathlib import Path
import logging

from config import config

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages all database operations for Research Intelligence"""

    def __init__(self, db_path: Optional[str] = None):
        """Initialize database manager"""
        self.db_path = db_path or config.DATABASE_PATH
        self._ensure_database_exists()
        self._initialize_schema()

    def _ensure_database_exists(self):
        """Ensure database file and directory exist"""
        db_file = Path(self.db_path)
        db_file.parent.mkdir(parents=True, exist_ok=True)

    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection with row factory"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _initialize_schema(self):
        """Initialize all database tables"""
        conn = self._get_connection()
        cursor = conn.cursor()

        # Researchers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS researchers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                institution TEXT,
                department TEXT,
                research_domain TEXT,
                h_index INTEGER DEFAULT 0,
                total_citations INTEGER DEFAULT 0,
                total_publications INTEGER DEFAULT 0,
                orcid TEXT,
                google_scholar_id TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Publications table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS publications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                researcher_id INTEGER,
                title TEXT NOT NULL,
                abstract TEXT,
                authors TEXT,
                publication_year INTEGER,
                publication_type TEXT,
                venue TEXT,
                venue_type TEXT,
                doi TEXT,
                citation_count INTEGER DEFAULT 0,
                impact_factor REAL,
                keywords TEXT,
                research_domain TEXT,
                url TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (researcher_id) REFERENCES researchers(id)
            )
        """)

        # Citations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS citations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                publication_id INTEGER,
                citing_publication_title TEXT,
                citing_authors TEXT,
                citation_year INTEGER,
                citation_context TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (publication_id) REFERENCES publications(id)
            )
        """)

        # Collaborations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS collaborations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                researcher1_id INTEGER,
                researcher2_id INTEGER,
                collaboration_strength REAL,
                shared_publications INTEGER DEFAULT 0,
                shared_grants INTEGER DEFAULT 0,
                collaboration_years TEXT,
                last_collaboration_year INTEGER,
                research_overlap_score REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (researcher1_id) REFERENCES researchers(id),
                FOREIGN KEY (researcher2_id) REFERENCES researchers(id)
            )
        """)

        # Grants table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS grants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                funding_agency TEXT,
                grant_type TEXT,
                amount REAL,
                currency TEXT DEFAULT 'USD',
                research_domain TEXT,
                keywords TEXT,
                eligibility_criteria TEXT,
                deadline DATE,
                duration_months INTEGER,
                success_rate REAL,
                status TEXT DEFAULT 'open',
                description TEXT,
                requirements TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Grant Applications table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS grant_applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                researcher_id INTEGER,
                grant_id INTEGER,
                application_date DATE,
                status TEXT DEFAULT 'pending',
                match_score REAL,
                decision_date DATE,
                awarded_amount REAL,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (researcher_id) REFERENCES researchers(id),
                FOREIGN KEY (grant_id) REFERENCES grants(id)
            )
        """)

        # Research Trends table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS research_trends (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trend_name TEXT NOT NULL,
                research_domain TEXT,
                keywords TEXT,
                popularity_score REAL,
                growth_rate REAL,
                publication_count INTEGER DEFAULT 0,
                citation_count INTEGER DEFAULT 0,
                year INTEGER,
                emerging BOOLEAN DEFAULT 0,
                declining BOOLEAN DEFAULT 0,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Conferences and Journals table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS venues (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                venue_type TEXT,
                research_domain TEXT,
                impact_factor REAL,
                acceptance_rate REAL,
                h5_index INTEGER,
                tier TEXT,
                issn TEXT,
                publisher TEXT,
                website_url TEXT,
                submission_deadline DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Research Metrics table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS research_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                researcher_id INTEGER,
                metric_name TEXT NOT NULL,
                metric_value REAL,
                metric_category TEXT,
                measurement_date DATE,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (researcher_id) REFERENCES researchers(id)
            )
        """)

        # Literature Reviews table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS literature_reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                researcher_id INTEGER,
                review_title TEXT NOT NULL,
                research_domain TEXT,
                keywords TEXT,
                publication_count INTEGER DEFAULT 0,
                date_range_start INTEGER,
                date_range_end INTEGER,
                key_findings TEXT,
                research_gaps TEXT,
                recommendations TEXT,
                status TEXT DEFAULT 'in_progress',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (researcher_id) REFERENCES researchers(id)
            )
        """)

        # Approvals table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS approvals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                request_type TEXT NOT NULL,
                request_data TEXT,
                status TEXT DEFAULT 'pending',
                priority TEXT DEFAULT 'normal',
                requested_by TEXT,
                requested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                reviewed_by TEXT,
                reviewed_at TIMESTAMP,
                comments TEXT
            )
        """)

        # Feedback table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                feedback_type TEXT NOT NULL,
                rating INTEGER,
                comments TEXT,
                submitted_by TEXT,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                metadata TEXT
            )
        """)

        # Collaboration Opportunities table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS collaboration_opportunities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                researcher_id INTEGER,
                potential_collaborator_id INTEGER,
                opportunity_score REAL,
                research_overlap TEXT,
                complementary_skills TEXT,
                shared_interests TEXT,
                geographic_proximity TEXT,
                recommendation_reason TEXT,
                status TEXT DEFAULT 'suggested',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (researcher_id) REFERENCES researchers(id),
                FOREIGN KEY (potential_collaborator_id) REFERENCES researchers(id)
            )
        """)

        conn.commit()
        conn.close()
        logger.info("Database schema initialized successfully")

    def execute_query(self, query: str, params: Tuple = ()) -> List[Dict[str, Any]]:
        """Execute SELECT query and return results as list of dicts"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(query, params)
            rows = cursor.fetchall()
            conn.close()

            # Convert rows to dicts
            result = [dict(row) for row in rows]
            if config.ENABLE_DATABASE_LOGGING:
                logger.debug(f"Query executed: {query[:100]}... | Results: {len(result)}")
            return result

        except Exception as e:
            logger.error(f"Query execution failed: {str(e)}")
            raise

    def execute_insert(self, query: str, params: Tuple = ()) -> int:
        """Execute INSERT query and return last inserted ID"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(query, params)
            last_id = cursor.lastrowid
            conn.commit()
            conn.close()

            if config.ENABLE_DATABASE_LOGGING:
                logger.debug(f"Insert executed: {query[:100]}... | ID: {last_id}")
            return last_id

        except Exception as e:
            logger.error(f"Insert execution failed: {str(e)}")
            raise

    def execute_update(self, query: str, params: Tuple = ()) -> int:
        """Execute UPDATE/DELETE query and return affected rows"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(query, params)
            affected = cursor.rowcount
            conn.commit()
            conn.close()

            if config.ENABLE_DATABASE_LOGGING:
                logger.debug(f"Update executed: {query[:100]}... | Affected: {affected}")
            return affected

        except Exception as e:
            logger.error(f"Update execution failed: {str(e)}")
            raise

    # Convenience methods for common operations

    def get_all_researchers(self) -> List[Dict[str, Any]]:
        """Get all researchers"""
        return self.execute_query("SELECT * FROM researchers ORDER BY h_index DESC")

    def get_researcher_by_id(self, researcher_id: int) -> Optional[Dict[str, Any]]:
        """Get researcher by ID"""
        results = self.execute_query("SELECT * FROM researchers WHERE id = ?", (researcher_id,))
        return results[0] if results else None

    def get_researcher_publications(self, researcher_id: int) -> List[Dict[str, Any]]:
        """Get all publications for a researcher"""
        return self.execute_query(
            "SELECT * FROM publications WHERE researcher_id = ? ORDER BY publication_year DESC",
            (researcher_id,)
        )

    def get_researcher_collaborations(self, researcher_id: int) -> List[Dict[str, Any]]:
        """Get all collaborations for a researcher"""
        return self.execute_query(
            """SELECT c.*, r1.name as researcher1_name, r2.name as researcher2_name
               FROM collaborations c
               JOIN researchers r1 ON c.researcher1_id = r1.id
               JOIN researchers r2 ON c.researcher2_id = r2.id
               WHERE c.researcher1_id = ? OR c.researcher2_id = ?
               ORDER BY c.collaboration_strength DESC""",
            (researcher_id, researcher_id)
        )

    def get_open_grants(self) -> List[Dict[str, Any]]:
        """Get all open grants"""
        return self.execute_query(
            "SELECT * FROM grants WHERE status = 'open' ORDER BY deadline ASC"
        )

    def get_grant_applications(self, researcher_id: int) -> List[Dict[str, Any]]:
        """Get grant applications for a researcher"""
        return self.execute_query(
            """SELECT ga.*, g.title as grant_title, g.funding_agency
               FROM grant_applications ga
               JOIN grants g ON ga.grant_id = g.id
               WHERE ga.researcher_id = ?
               ORDER BY ga.application_date DESC""",
            (researcher_id,)
        )

    def get_trending_research_areas(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get trending research areas"""
        return self.execute_query(
            "SELECT * FROM research_trends WHERE emerging = 1 ORDER BY popularity_score DESC LIMIT ?",
            (limit,)
        )

    def get_top_venues(self, venue_type: str = None, limit: int = 20) -> List[Dict[str, Any]]:
        """Get top publication venues"""
        if venue_type:
            return self.execute_query(
                "SELECT * FROM venues WHERE venue_type = ? ORDER BY impact_factor DESC LIMIT ?",
                (venue_type, limit)
            )
        return self.execute_query(
            "SELECT * FROM venues ORDER BY impact_factor DESC LIMIT ?",
            (limit,)
        )

    def get_collaboration_opportunities(self, researcher_id: int) -> List[Dict[str, Any]]:
        """Get collaboration opportunities for a researcher"""
        return self.execute_query(
            """SELECT co.*, r.name as collaborator_name, r.institution, r.research_domain
               FROM collaboration_opportunities co
               JOIN researchers r ON co.potential_collaborator_id = r.id
               WHERE co.researcher_id = ? AND co.status = 'suggested'
               ORDER BY co.opportunity_score DESC""",
            (researcher_id,)
        )

    def add_researcher(self, data: Dict[str, Any]) -> int:
        """Add a new researcher"""
        query = """
            INSERT INTO researchers (name, email, institution, department, research_domain,
                                    h_index, total_citations, total_publications, orcid, google_scholar_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.execute_insert(query, (
            data.get('name'),
            data.get('email'),
            data.get('institution'),
            data.get('department'),
            data.get('research_domain'),
            data.get('h_index', 0),
            data.get('total_citations', 0),
            data.get('total_publications', 0),
            data.get('orcid'),
            data.get('google_scholar_id')
        ))

    def add_publication(self, data: Dict[str, Any]) -> int:
        """Add a new publication"""
        query = """
            INSERT INTO publications (researcher_id, title, abstract, authors, publication_year,
                                     publication_type, venue, venue_type, doi, citation_count,
                                     impact_factor, keywords, research_domain, url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.execute_insert(query, (
            data.get('researcher_id'),
            data.get('title'),
            data.get('abstract'),
            data.get('authors'),
            data.get('publication_year'),
            data.get('publication_type'),
            data.get('venue'),
            data.get('venue_type'),
            data.get('doi'),
            data.get('citation_count', 0),
            data.get('impact_factor'),
            data.get('keywords'),
            data.get('research_domain'),
            data.get('url')
        ))

    def add_grant(self, data: Dict[str, Any]) -> int:
        """Add a new grant"""
        query = """
            INSERT INTO grants (title, funding_agency, grant_type, amount, currency,
                               research_domain, keywords, eligibility_criteria, deadline,
                               duration_months, success_rate, description, requirements)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        return self.execute_insert(query, (
            data.get('title'),
            data.get('funding_agency'),
            data.get('grant_type'),
            data.get('amount'),
            data.get('currency', 'USD'),
            data.get('research_domain'),
            data.get('keywords'),
            data.get('eligibility_criteria'),
            data.get('deadline'),
            data.get('duration_months'),
            data.get('success_rate'),
            data.get('description'),
            data.get('requirements')
        ))

    def get_database_stats(self) -> Dict[str, int]:
        """Get database statistics"""
        stats = {}
        tables = ['researchers', 'publications', 'citations', 'collaborations',
                  'grants', 'grant_applications', 'research_trends', 'venues',
                  'literature_reviews', 'approvals', 'feedback']

        for table in tables:
            result = self.execute_query(f"SELECT COUNT(*) as count FROM {table}")
            stats[table] = result[0]['count'] if result else 0

        return stats


# Global database instance
db = DatabaseManager()
