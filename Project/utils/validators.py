"""
Validation utilities for Research Intelligence System
"""
import re
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class ValidationError(Exception):
    """Custom validation error"""
    pass


class Validators:
    """Collection of validation methods"""

    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email address format"""
        if not email:
            return False
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    @staticmethod
    def validate_url(url: str) -> bool:
        """Validate URL format"""
        if not url:
            return False
        pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$'
        return bool(re.match(pattern, url))

    @staticmethod
    def validate_doi(doi: str) -> bool:
        """Validate DOI format"""
        if not doi:
            return True  # DOI is optional
        pattern = r'^10\.\d{4,}/[\S]+$'
        return bool(re.match(pattern, doi))

    @staticmethod
    def validate_orcid(orcid: str) -> bool:
        """Validate ORCID identifier"""
        if not orcid:
            return True  # ORCID is optional
        pattern = r'^\d{4}-\d{4}-\d{4}-\d{3}[0-9X]$'
        return bool(re.match(pattern, orcid))

    @staticmethod
    def validate_year(year: int) -> bool:
        """Validate publication year"""
        current_year = datetime.now().year
        return 1900 <= year <= current_year + 1

    @staticmethod
    def validate_score(score: float, min_val: float = 0.0, max_val: float = 1.0) -> bool:
        """Validate score is within range"""
        return min_val <= score <= max_val

    @staticmethod
    def validate_positive_number(value: float) -> bool:
        """Validate positive number"""
        return value >= 0

    @staticmethod
    def validate_researcher_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate researcher data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Required fields
        if not data.get('name'):
            errors.append("Researcher name is required")

        # Email validation
        if data.get('email') and not Validators.validate_email(data['email']):
            errors.append(f"Invalid email format: {data.get('email')}")

        # ORCID validation
        if data.get('orcid') and not Validators.validate_orcid(data['orcid']):
            errors.append(f"Invalid ORCID format: {data.get('orcid')}")

        # H-index validation
        if data.get('h_index') is not None:
            if not isinstance(data['h_index'], int) or data['h_index'] < 0:
                errors.append("H-index must be a non-negative integer")

        # Citations validation
        if data.get('total_citations') is not None:
            if not isinstance(data['total_citations'], int) or data['total_citations'] < 0:
                errors.append("Total citations must be a non-negative integer")

        # Publications validation
        if data.get('total_publications') is not None:
            if not isinstance(data['total_publications'], int) or data['total_publications'] < 0:
                errors.append("Total publications must be a non-negative integer")

        return errors

    @staticmethod
    def validate_publication_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate publication data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Required fields
        if not data.get('title'):
            errors.append("Publication title is required")

        if not data.get('researcher_id'):
            errors.append("Researcher ID is required")

        # Year validation
        if data.get('publication_year'):
            if not Validators.validate_year(data['publication_year']):
                errors.append(f"Invalid publication year: {data.get('publication_year')}")

        # DOI validation
        if data.get('doi') and not Validators.validate_doi(data['doi']):
            errors.append(f"Invalid DOI format: {data.get('doi')}")

        # URL validation
        if data.get('url') and not Validators.validate_url(data['url']):
            errors.append(f"Invalid URL format: {data.get('url')}")

        # Citation count validation
        if data.get('citation_count') is not None:
            if not Validators.validate_positive_number(data['citation_count']):
                errors.append("Citation count must be non-negative")

        # Impact factor validation
        if data.get('impact_factor') is not None:
            if not Validators.validate_positive_number(data['impact_factor']):
                errors.append("Impact factor must be non-negative")

        # Publication type validation
        valid_types = ['journal', 'conference', 'workshop', 'preprint', 'book', 'thesis', 'patent', 'other']
        if data.get('publication_type') and data['publication_type'].lower() not in valid_types:
            errors.append(f"Invalid publication type. Must be one of: {', '.join(valid_types)}")

        return errors

    @staticmethod
    def validate_grant_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate grant data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Required fields
        if not data.get('title'):
            errors.append("Grant title is required")

        if not data.get('funding_agency'):
            errors.append("Funding agency is required")

        # Amount validation
        if data.get('amount') is not None:
            if not Validators.validate_positive_number(data['amount']):
                errors.append("Grant amount must be non-negative")

        # Duration validation
        if data.get('duration_months') is not None:
            if not isinstance(data['duration_months'], int) or data['duration_months'] <= 0:
                errors.append("Duration must be a positive integer")

        # Success rate validation
        if data.get('success_rate') is not None:
            if not Validators.validate_score(data['success_rate']):
                errors.append("Success rate must be between 0 and 1")

        # Deadline validation
        if data.get('deadline'):
            try:
                deadline = datetime.fromisoformat(str(data['deadline']))
                if deadline < datetime.now():
                    errors.append("Grant deadline has passed")
            except (ValueError, TypeError):
                errors.append(f"Invalid deadline format: {data.get('deadline')}")

        # Status validation
        valid_statuses = ['open', 'closed', 'awarded', 'rejected']
        if data.get('status') and data['status'].lower() not in valid_statuses:
            errors.append(f"Invalid status. Must be one of: {', '.join(valid_statuses)}")

        return errors

    @staticmethod
    def validate_collaboration_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate collaboration data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Required fields
        if not data.get('researcher1_id'):
            errors.append("Researcher 1 ID is required")

        if not data.get('researcher2_id'):
            errors.append("Researcher 2 ID is required")

        # Check if collaborating with self
        if data.get('researcher1_id') == data.get('researcher2_id'):
            errors.append("Researchers cannot collaborate with themselves")

        # Collaboration strength validation
        if data.get('collaboration_strength') is not None:
            if not Validators.validate_score(data['collaboration_strength']):
                errors.append("Collaboration strength must be between 0 and 1")

        # Shared publications validation
        if data.get('shared_publications') is not None:
            if not isinstance(data['shared_publications'], int) or data['shared_publications'] < 0:
                errors.append("Shared publications must be a non-negative integer")

        # Research overlap score validation
        if data.get('research_overlap_score') is not None:
            if not Validators.validate_score(data['research_overlap_score']):
                errors.append("Research overlap score must be between 0 and 1")

        return errors

    @staticmethod
    def validate_venue_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate venue (journal/conference) data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Required fields
        if not data.get('name'):
            errors.append("Venue name is required")

        # Venue type validation
        valid_types = ['journal', 'conference', 'workshop', 'symposium']
        if data.get('venue_type') and data['venue_type'].lower() not in valid_types:
            errors.append(f"Invalid venue type. Must be one of: {', '.join(valid_types)}")

        # Impact factor validation
        if data.get('impact_factor') is not None:
            if not Validators.validate_positive_number(data['impact_factor']):
                errors.append("Impact factor must be non-negative")

        # Acceptance rate validation
        if data.get('acceptance_rate') is not None:
            if not Validators.validate_score(data['acceptance_rate']):
                errors.append("Acceptance rate must be between 0 and 1")

        # H5 index validation
        if data.get('h5_index') is not None:
            if not isinstance(data['h5_index'], int) or data['h5_index'] < 0:
                errors.append("H5 index must be a non-negative integer")

        # Tier validation
        valid_tiers = ['A*', 'A', 'B', 'C', 'top', 'mid', 'low']
        if data.get('tier') and data['tier'] not in valid_tiers:
            errors.append(f"Invalid tier. Must be one of: {', '.join(valid_tiers)}")

        # Website URL validation
        if data.get('website_url') and not Validators.validate_url(data['website_url']):
            errors.append(f"Invalid website URL: {data.get('website_url')}")

        return errors

    @staticmethod
    def validate_approval_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate approval request data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Request type validation
        valid_types = [
            'grant_application',
            'collaboration_request',
            'publication_submission',
            'data_sharing',
            'budget_allocation',
            'ethics_approval'
        ]
        if not data.get('request_type'):
            errors.append("Request type is required")
        elif data['request_type'] not in valid_types:
            errors.append(f"Invalid request type. Must be one of: {', '.join(valid_types)}")

        # Priority validation
        valid_priorities = ['low', 'normal', 'high', 'critical']
        if data.get('priority') and data['priority'].lower() not in valid_priorities:
            errors.append(f"Invalid priority. Must be one of: {', '.join(valid_priorities)}")

        # Status validation
        valid_statuses = ['pending', 'approved', 'rejected', 'revision_requested']
        if data.get('status') and data['status'].lower() not in valid_statuses:
            errors.append(f"Invalid status. Must be one of: {', '.join(valid_statuses)}")

        return errors

    @staticmethod
    def validate_feedback_data(data: Dict[str, Any]) -> List[str]:
        """
        Validate feedback data

        Returns:
            List of validation error messages (empty if valid)
        """
        errors = []

        # Feedback type validation
        valid_types = [
            'literature_review_quality',
            'collaboration_recommendation_quality',
            'grant_matching_accuracy',
            'trend_prediction_accuracy',
            'system_performance',
            'feature_request',
            'bug_report',
            'general_feedback'
        ]
        if not data.get('feedback_type'):
            errors.append("Feedback type is required")
        elif data['feedback_type'] not in valid_types:
            errors.append(f"Invalid feedback type. Must be one of: {', '.join(valid_types)}")

        # Rating validation
        if data.get('rating') is not None:
            if not isinstance(data['rating'], int) or not (1 <= data['rating'] <= 5):
                errors.append("Rating must be an integer between 1 and 5")

        return errors


def validate_and_raise(data: Dict[str, Any], validation_func) -> None:
    """
    Validate data and raise exception if invalid

    Args:
        data: Data to validate
        validation_func: Validation function to use

    Raises:
        ValidationError: If validation fails
    """
    errors = validation_func(data)
    if errors:
        error_msg = "; ".join(errors)
        logger.error(f"Validation failed: {error_msg}")
        raise ValidationError(error_msg)
