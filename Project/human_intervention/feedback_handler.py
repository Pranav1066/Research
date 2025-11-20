"""
Feedback Handler for Research Intelligence System
Collects and manages user feedback for continuous improvement
"""
import logging
import json
from typing import Dict, Any, List, Optional
from datetime import datetime

from utils.database import db
from utils.validators import Validators, ValidationError

logger = logging.getLogger(__name__)


class FeedbackHandler:
    """Handles user feedback collection and analysis"""

    VALID_FEEDBACK_TYPES = [
        'literature_review_quality',
        'collaboration_recommendation_quality',
        'grant_matching_accuracy',
        'trend_prediction_accuracy',
        'system_performance',
        'feature_request',
        'bug_report',
        'general_feedback'
    ]

    def __init__(self):
        """Initialize feedback handler"""
        logger.info("Feedback Handler initialized")

    def submit_feedback(
        self,
        feedback_type: str,
        rating: int = None,
        comments: str = None,
        submitted_by: str = None,
        metadata: Dict[str, Any] = None
    ) -> int:
        """
        Submit user feedback

        Args:
            feedback_type: Type of feedback
            rating: Rating (1-5 stars)
            comments: Feedback comments
            submitted_by: Username/ID of submitter
            metadata: Additional metadata (JSON)

        Returns:
            Feedback ID
        """
        try:
            # Validate
            if feedback_type not in self.VALID_FEEDBACK_TYPES:
                raise ValidationError(f"Invalid feedback type: {feedback_type}")

            if rating is not None and not (1 <= rating <= 5):
                raise ValidationError("Rating must be between 1 and 5")

            # Insert feedback
            query = """
                INSERT INTO feedback (feedback_type, rating, comments, submitted_by, metadata)
                VALUES (?, ?, ?, ?, ?)
            """

            feedback_id = db.execute_insert(
                query,
                (
                    feedback_type,
                    rating,
                    comments,
                    submitted_by,
                    json.dumps(metadata) if metadata else None
                )
            )

            logger.info(f"Feedback submitted: ID={feedback_id}, Type={feedback_type}, Rating={rating}")
            return feedback_id

        except Exception as e:
            logger.error(f"Failed to submit feedback: {str(e)}")
            raise

    def get_feedback_by_type(self, feedback_type: str) -> List[Dict[str, Any]]:
        """Get all feedback of a specific type"""
        try:
            query = "SELECT * FROM feedback WHERE feedback_type = ? ORDER BY submitted_at DESC"
            results = db.execute_query(query, (feedback_type,))

            for result in results:
                if result.get('metadata'):
                    result['metadata'] = json.loads(result['metadata'])

            logger.info(f"Retrieved {len(results)} feedback items for type: {feedback_type}")
            return results

        except Exception as e:
            logger.error(f"Failed to get feedback by type: {str(e)}")
            raise

    def get_recent_feedback(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get recent feedback"""
        try:
            query = "SELECT * FROM feedback ORDER BY submitted_at DESC LIMIT ?"
            results = db.execute_query(query, (limit,))

            for result in results:
                if result.get('metadata'):
                    result['metadata'] = json.loads(result['metadata'])

            return results

        except Exception as e:
            logger.error(f"Failed to get recent feedback: {str(e)}")
            raise

    def get_feedback_by_user(self, username: str) -> List[Dict[str, Any]]:
        """Get all feedback from a specific user"""
        try:
            query = "SELECT * FROM feedback WHERE submitted_by = ? ORDER BY submitted_at DESC"
            results = db.execute_query(query, (username,))

            for result in results:
                if result.get('metadata'):
                    result['metadata'] = json.loads(result['metadata'])

            return results

        except Exception as e:
            logger.error(f"Failed to get user feedback: {str(e)}")
            raise

    def get_feedback_statistics(self) -> Dict[str, Any]:
        """Get feedback statistics"""
        try:
            stats = {}

            # Total feedback
            result = db.execute_query("SELECT COUNT(*) as count FROM feedback")
            stats['total_feedback'] = result[0]['count'] if result else 0

            # By type
            for fb_type in self.VALID_FEEDBACK_TYPES:
                result = db.execute_query(
                    "SELECT COUNT(*) as count FROM feedback WHERE feedback_type = ?",
                    (fb_type,)
                )
                stats[f'{fb_type}_count'] = result[0]['count'] if result else 0

            # Average ratings by type
            for fb_type in self.VALID_FEEDBACK_TYPES:
                result = db.execute_query(
                    "SELECT AVG(rating) as avg_rating FROM feedback WHERE feedback_type = ? AND rating IS NOT NULL",
                    (fb_type,)
                )
                avg_rating = result[0]['avg_rating'] if result and result[0]['avg_rating'] else 0
                stats[f'{fb_type}_avg_rating'] = round(avg_rating, 2)

            # Overall average rating
            result = db.execute_query(
                "SELECT AVG(rating) as avg_rating FROM feedback WHERE rating IS NOT NULL"
            )
            stats['overall_avg_rating'] = (
                round(result[0]['avg_rating'], 2)
                if result and result[0]['avg_rating'] else 0
            )

            # Rating distribution
            for rating in range(1, 6):
                result = db.execute_query(
                    "SELECT COUNT(*) as count FROM feedback WHERE rating = ?",
                    (rating,)
                )
                stats[f'{rating}_star_count'] = result[0]['count'] if result else 0

            return stats

        except Exception as e:
            logger.error(f"Failed to get feedback statistics: {str(e)}")
            raise

    def get_low_ratings(self, threshold: int = 3) -> List[Dict[str, Any]]:
        """Get feedback with low ratings for investigation"""
        try:
            query = """
                SELECT * FROM feedback
                WHERE rating IS NOT NULL AND rating <= ?
                ORDER BY submitted_at DESC
            """
            results = db.execute_query(query, (threshold,))

            for result in results:
                if result.get('metadata'):
                    result['metadata'] = json.loads(result['metadata'])

            logger.info(f"Retrieved {len(results)} low-rating feedback items")
            return results

        except Exception as e:
            logger.error(f"Failed to get low ratings: {str(e)}")
            raise

    def get_feature_requests(self) -> List[Dict[str, Any]]:
        """Get all feature requests"""
        return self.get_feedback_by_type('feature_request')

    def get_bug_reports(self) -> List[Dict[str, Any]]:
        """Get all bug reports"""
        return self.get_feedback_by_type('bug_report')


# Global feedback handler instance
feedback_handler = FeedbackHandler()
