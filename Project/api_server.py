"""
FastAPI REST API Server for Research Intelligence System
"""
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import logging
import uvicorn

from config import config
from agents.orchestrator import orchestrator
from human_intervention.approval_manager import approval_manager
from human_intervention.feedback_handler import feedback_handler
from utils.database import db
from utils.logger import setup_logger

# Setup logging
logger = setup_logger('api_server')

# Initialize FastAPI app
app = FastAPI(
    title=config.APP_NAME,
    version=config.APP_VERSION,
    description="AI-powered Research Intelligence System API"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class LiteratureReviewRequest(BaseModel):
    researcher_id: int
    keywords: Optional[List[str]] = []
    date_range: Optional[Dict[str, int]] = {}

class CollaborationRequest(BaseModel):
    researcher_id: int
    research_goals: Optional[str] = None

class GrantMatchingRequest(BaseModel):
    researcher_id: int
    research_goals: Optional[str] = None
    constraints: Optional[Dict[str, Any]] = {}

class TrendAnalysisRequest(BaseModel):
    research_domain: str
    time_period: Optional[Dict[str, int]] = {}
    keywords: Optional[List[str]] = []

class ImpactPredictionRequest(BaseModel):
    title: str
    abstract: str
    research_domain: str
    keywords: List[str]
    authors: List[Dict[str, Any]]
    manuscript_context: Optional[str] = None

class VenueRecommendationRequest(BaseModel):
    title: str
    abstract: str
    research_domain: str
    keywords: List[str]
    author_profile: Dict[str, Any]
    preferences: Optional[Dict[str, Any]] = {}

class ApprovalRequest(BaseModel):
    request_type: str
    request_data: Dict[str, Any]
    requested_by: str
    priority: str = 'normal'
    comments: Optional[str] = None

class ApprovalReview(BaseModel):
    reviewer: str
    status: str
    comments: Optional[str] = None

class FeedbackSubmission(BaseModel):
    feedback_type: str
    rating: Optional[int] = None
    comments: Optional[str] = None
    submitted_by: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": config.APP_NAME,
        "version": config.APP_VERSION,
        "status": "operational"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": "2025-01-01T00:00:00Z"}

@app.get("/stats")
async def get_statistics():
    """Get system statistics"""
    try:
        db_stats = db.get_database_stats()
        return {"database_stats": db_stats}
    except Exception as e:
        logger.error(f"Failed to get statistics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Literature Review Endpoints
@app.post("/analyze/literature-review")
async def analyze_literature_review(request: LiteratureReviewRequest):
    """Conduct literature review analysis"""
    try:
        result = orchestrator.analyze_literature_review(
            request.researcher_id,
            keywords=request.keywords,
            date_range=request.date_range
        )
        return {"analysis": result}
    except Exception as e:
        logger.error(f"Literature review failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Collaboration Endpoints
@app.post("/analyze/collaborations")
async def discover_collaborations(request: CollaborationRequest):
    """Discover collaboration opportunities"""
    try:
        result = orchestrator.discover_collaborations(
            request.researcher_id,
            research_goals=request.research_goals
        )
        return {"analysis": result}
    except Exception as e:
        logger.error(f"Collaboration discovery failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Grant Matching Endpoints
@app.post("/analyze/grants")
async def match_grants(request: GrantMatchingRequest):
    """Match grants with researcher"""
    try:
        result = orchestrator.match_grants(
            request.researcher_id,
            research_goals=request.research_goals,
            constraints=request.constraints
        )
        return {"analysis": result}
    except Exception as e:
        logger.error(f"Grant matching failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Trend Analysis Endpoints
@app.post("/analyze/trends")
async def analyze_trends(request: TrendAnalysisRequest):
    """Analyze research trends"""
    try:
        result = orchestrator.analyze_research_trends(
            request.research_domain,
            time_period=request.time_period,
            keywords=request.keywords
        )
        return {"analysis": result}
    except Exception as e:
        logger.error(f"Trend analysis failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Publication Impact Endpoints
@app.post("/analyze/publication-impact")
async def predict_publication_impact(request: ImpactPredictionRequest):
    """Predict publication impact"""
    try:
        manuscript_data = request.dict()
        result = orchestrator.predict_publication_impact(manuscript_data)
        return {"analysis": result}
    except Exception as e:
        logger.error(f"Impact prediction failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze/publication-venues")
async def recommend_venues(request: VenueRecommendationRequest):
    """Recommend publication venues"""
    try:
        manuscript_data = request.dict()
        result = orchestrator.recommend_publication_venues(manuscript_data)
        return {"analysis": result}
    except Exception as e:
        logger.error(f"Venue recommendation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Comprehensive Analysis
@app.get("/analyze/comprehensive/{researcher_id}")
async def comprehensive_analysis(researcher_id: int):
    """Perform comprehensive analysis across all dimensions"""
    try:
        results = orchestrator.comprehensive_researcher_analysis(researcher_id)
        return results
    except Exception as e:
        logger.error(f"Comprehensive analysis failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Researcher Endpoints
@app.get("/researchers")
async def get_researchers():
    """Get all researchers"""
    try:
        researchers = db.get_all_researchers()
        return {"researchers": researchers}
    except Exception as e:
        logger.error(f"Failed to get researchers: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/researchers/{researcher_id}")
async def get_researcher(researcher_id: int):
    """Get researcher by ID"""
    try:
        researcher = db.get_researcher_by_id(researcher_id)
        if not researcher:
            raise HTTPException(status_code=404, detail="Researcher not found")
        return researcher
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get researcher: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/researchers/{researcher_id}/summary")
async def get_researcher_summary(researcher_id: int):
    """Get researcher summary"""
    try:
        summary = orchestrator.get_analysis_summary(researcher_id)
        return summary
    except Exception as e:
        logger.error(f"Failed to get summary: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Approval Endpoints
@app.post("/approvals")
async def submit_approval(request: ApprovalRequest):
    """Submit approval request"""
    try:
        request_id = approval_manager.submit_approval_request(
            request.request_type,
            request.request_data,
            request.requested_by,
            request.priority,
            request.comments
        )
        return {"request_id": request_id, "status": "submitted"}
    except Exception as e:
        logger.error(f"Failed to submit approval: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/approvals/pending")
async def get_pending_approvals(priority: Optional[str] = None):
    """Get pending approvals"""
    try:
        requests = approval_manager.get_pending_requests(priority)
        return {"requests": requests}
    except Exception as e:
        logger.error(f"Failed to get approvals: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/approvals/{request_id}")
async def review_approval(request_id: int, review: ApprovalReview):
    """Review approval request"""
    try:
        success = approval_manager.review_request(
            request_id,
            review.reviewer,
            review.status,
            review.comments
        )
        if success:
            return {"status": "reviewed", "request_id": request_id}
        else:
            raise HTTPException(status_code=404, detail="Request not found")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to review approval: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/approvals/stats")
async def get_approval_stats():
    """Get approval statistics"""
    try:
        stats = approval_manager.get_approval_statistics()
        return stats
    except Exception as e:
        logger.error(f"Failed to get approval stats: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Feedback Endpoints
@app.post("/feedback")
async def submit_feedback(feedback: FeedbackSubmission):
    """Submit feedback"""
    try:
        feedback_id = feedback_handler.submit_feedback(
            feedback.feedback_type,
            feedback.rating,
            feedback.comments,
            feedback.submitted_by,
            feedback.metadata
        )
        return {"feedback_id": feedback_id, "status": "submitted"}
    except Exception as e:
        logger.error(f"Failed to submit feedback: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/feedback/stats")
async def get_feedback_stats():
    """Get feedback statistics"""
    try:
        stats = feedback_handler.get_feedback_statistics()
        return stats
    except Exception as e:
        logger.error(f"Failed to get feedback stats: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/feedback/recent")
async def get_recent_feedback(limit: int = 50):
    """Get recent feedback"""
    try:
        feedback = feedback_handler.get_recent_feedback(limit)
        return {"feedback": feedback}
    except Exception as e:
        logger.error(f"Failed to get feedback: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


def run_server():
    """Run the API server"""
    logger.info(f"Starting API server on port {config.API_PORT}")
    uvicorn.run(app, host="0.0.0.0", port=config.API_PORT)


if __name__ == "__main__":
    run_server()
