"""
Approval Manager for Research Intelligence System
Handles approval workflows for critical research decisions
"""
import logging
import json
from typing import Dict, Any, List, Optional
from datetime import datetime

from utils.database import db
from utils.validators import Validators, ValidationError

logger = logging.getLogger(__name__)


class ApprovalManager:
    """Manages approval workflows for research decisions"""

    VALID_REQUEST_TYPES = [
        'grant_application',
        'collaboration_request',
        'publication_submission',
        'data_sharing',
        'budget_allocation',
        'ethics_approval'
    ]

    VALID_STATUSES = ['pending', 'approved', 'rejected', 'revision_requested']
    VALID_PRIORITIES = ['low', 'normal', 'high', 'critical']

    def __init__(self):
        """Initialize approval manager"""
        logger.info("Approval Manager initialized")

    def submit_approval_request(
        self,
        request_type: str,
        request_data: Dict[str, Any],
        requested_by: str,
        priority: str = 'normal',
        comments: str = None
    ) -> int:
        """
        Submit a new approval request

        Args:
            request_type: Type of request
            request_data: Request details
            requested_by: Username/ID of requester
            priority: Request priority
            comments: Optional comments

        Returns:
            Approval request ID
        """
        try:
            # Validate
            if request_type not in self.VALID_REQUEST_TYPES:
                raise ValidationError(f"Invalid request type: {request_type}")

            if priority not in self.VALID_PRIORITIES:
                raise ValidationError(f"Invalid priority: {priority}")

            # Insert approval request
            query = """
                INSERT INTO approvals (request_type, request_data, status, priority,
                                     requested_by, comments)
                VALUES (?, ?, 'pending', ?, ?, ?)
            """

            request_id = db.execute_insert(
                query,
                (request_type, json.dumps(request_data), priority, requested_by, comments)
            )

            logger.info(f"Approval request submitted: ID={request_id}, Type={request_type}, Priority={priority}")
            return request_id

        except Exception as e:
            logger.error(f"Failed to submit approval request: {str(e)}")
            raise

    def review_request(
        self,
        request_id: int,
        reviewer: str,
        status: str,
        comments: str = None
    ) -> bool:
        """
        Review an approval request

        Args:
            request_id: Approval request ID
            reviewer: Username/ID of reviewer
            status: New status (approved/rejected/revision_requested)
            comments: Review comments

        Returns:
            Success boolean
        """
        try:
            if status not in ['approved', 'rejected', 'revision_requested']:
                raise ValidationError(f"Invalid review status: {status}")

            query = """
                UPDATE approvals
                SET status = ?, reviewed_by = ?, reviewed_at = ?, comments = ?
                WHERE id = ?
            """

            affected = db.execute_update(
                query,
                (status, reviewer, datetime.now().isoformat(), comments, request_id)
            )

            if affected > 0:
                logger.info(f"Approval request {request_id} reviewed: {status} by {reviewer}")
                return True
            else:
                logger.warning(f"No approval request found with ID: {request_id}")
                return False

        except Exception as e:
            logger.error(f"Failed to review request: {str(e)}")
            raise

    def get_pending_requests(self, priority: str = None) -> List[Dict[str, Any]]:
        """
        Get all pending approval requests

        Args:
            priority: Optional priority filter

        Returns:
            List of pending requests
        """
        try:
            if priority:
                query = "SELECT * FROM approvals WHERE status = 'pending' AND priority = ? ORDER BY requested_at DESC"
                results = db.execute_query(query, (priority,))
            else:
                query = "SELECT * FROM approvals WHERE status = 'pending' ORDER BY priority DESC, requested_at DESC"
                results = db.execute_query(query)

            # Parse JSON data
            for result in results:
                if result.get('request_data'):
                    result['request_data'] = json.loads(result['request_data'])

            logger.info(f"Retrieved {len(results)} pending approval requests")
            return results

        except Exception as e:
            logger.error(f"Failed to get pending requests: {str(e)}")
            raise

    def get_request_by_id(self, request_id: int) -> Optional[Dict[str, Any]]:
        """Get approval request by ID"""
        try:
            query = "SELECT * FROM approvals WHERE id = ?"
            results = db.execute_query(query, (request_id,))

            if results:
                result = results[0]
                if result.get('request_data'):
                    result['request_data'] = json.loads(result['request_data'])
                return result

            return None

        except Exception as e:
            logger.error(f"Failed to get request: {str(e)}")
            raise

    def get_requests_by_user(self, username: str) -> List[Dict[str, Any]]:
        """Get all requests submitted by a user"""
        try:
            query = "SELECT * FROM approvals WHERE requested_by = ? ORDER BY requested_at DESC"
            results = db.execute_query(query, (username,))

            for result in results:
                if result.get('request_data'):
                    result['request_data'] = json.loads(result['request_data'])

            return results

        except Exception as e:
            logger.error(f"Failed to get user requests: {str(e)}")
            raise

    def get_approval_statistics(self) -> Dict[str, Any]:
        """Get approval workflow statistics"""
        try:
            stats = {}

            # Total requests
            result = db.execute_query("SELECT COUNT(*) as count FROM approvals")
            stats['total_requests'] = result[0]['count'] if result else 0

            # By status
            for status in self.VALID_STATUSES:
                result = db.execute_query(
                    "SELECT COUNT(*) as count FROM approvals WHERE status = ?",
                    (status,)
                )
                stats[f'{status}_count'] = result[0]['count'] if result else 0

            # By priority
            for priority in self.VALID_PRIORITIES:
                result = db.execute_query(
                    "SELECT COUNT(*) as count FROM approvals WHERE priority = ?",
                    (priority,)
                )
                stats[f'{priority}_priority_count'] = result[0]['count'] if result else 0

            # By type
            for req_type in self.VALID_REQUEST_TYPES:
                result = db.execute_query(
                    "SELECT COUNT(*) as count FROM approvals WHERE request_type = ?",
                    (req_type,)
                )
                stats[f'{req_type}_count'] = result[0]['count'] if result else 0

            # Approval rate
            if stats['total_requests'] > 0:
                stats['approval_rate'] = (
                    stats['approved_count'] / stats['total_requests']
                )
            else:
                stats['approval_rate'] = 0.0

            return stats

        except Exception as e:
            logger.error(f"Failed to get approval statistics: {str(e)}")
            raise


# Global approval manager instance
approval_manager = ApprovalManager()
