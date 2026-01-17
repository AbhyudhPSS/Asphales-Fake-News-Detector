"""
FastAPI backend for SATYA AI Fake News Validation Engine.
Provides REST API endpoints for the verification system.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
from verifier import verify_headline
import sys
from io import StringIO

app = FastAPI(
    title="SATYA AI - Fake News Validation Engine API",
    description="API for verifying news headlines using AI-powered analysis",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class VerificationRequest(BaseModel):
    headline: str = Field(..., min_length=1, max_length=2000, description="News headline or article to verify")


class VerificationResponse(BaseModel):
    label: str = Field(..., description="Verification label: True, Likely True, Likely False, or False")
    score: float = Field(..., ge=0.0, le=1.0, description="Final weighted verification score")
    explanation: str = Field(..., description="One-line explanation of the verification result")
    article_links: List[str] = Field(default_factory=list, description="List of supporting article URLs")
    breakdown: Optional[dict] = Field(None, description="Detailed score breakdown")


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "SATYA AI - Fake News Validation Engine API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/verify", response_model=VerificationResponse)
async def verify_news(request: VerificationRequest):
    """
    Verify a news headline or article.
    
    Args:
        request: VerificationRequest containing the headline to verify
    
    Returns:
        VerificationResponse with label, score, explanation, and article links
    
    Raises:
        HTTPException: If verification fails
    """
    try:
        # Suppress print statements during verification
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        try:
            # Verify the headline
            result = verify_headline(request.headline.strip())
            
            # Restore stdout
            sys.stdout = old_stdout
            
            # Convert to response model
            return VerificationResponse(
                label=result.get('label', 'Unknown'),
                score=result.get('score', 0.0),
                explanation=result.get('explanation', ''),
                article_links=result.get('article_links', [])[:3],  # Limit to 3 links
                breakdown=result.get('breakdown', {})
            )
        except Exception as e:
            sys.stdout = old_stdout
            raise HTTPException(status_code=500, detail=f"Verification failed: {str(e)}")
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
