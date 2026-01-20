"""
FastAPI backend for SATYA AI Fake News Validation Engine.
Provides REST API endpoints for the verification system.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from verifier import verify_headline
import sys
from io import StringIO
import os
from urllib.parse import urlparse

app = FastAPI(
    title="SATYA AI - Fake News Validation Engine API",
    description="API for verifying news headlines using AI-powered analysis",
    version="1.0.0"
)

def _parse_origins(value: str) -> List[str]:
    # Comma-separated list of origins, e.g.:
    # "http://localhost:8080,http://127.0.0.1:8080"
    origins = [o.strip() for o in (value or "").split(",") if o.strip()]
    return origins


# CORS: configure via env for production-safety
allowed_origins = _parse_origins(os.getenv("ALLOWED_ORIGINS", "http://localhost:8080"))
allow_credentials = os.getenv("CORS_ALLOW_CREDENTIALS", "false").lower() == "true"

# If wildcard is used, credentials must be false per CORS spec.
if "*" in allowed_origins:
    allow_credentials = False

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=allow_credentials,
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


class ValidateRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, description="News headline or article text to validate")
    mode: Literal["headline", "article"] = Field("headline", description="Validation mode")


class EvidenceSource(BaseModel):
    title: str = Field(..., description="Evidence title")
    source: str = Field(..., description="Evidence source/publisher")
    url: Optional[str] = Field(None, description="Evidence URL")
    relevance: Literal["supports", "contradicts", "neutral"] = Field(..., description="Relation to the claim")
    snippet: Optional[str] = Field(None, description="Short excerpt or summary")


class ValidateResponse(BaseModel):
    verdict: bool = Field(..., description="True if likely authentic; false if potentially fake")
    reasoning: str = Field(..., description="Human-readable explanation")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score (0..1)")
    evidence: List[EvidenceSource] = Field(default_factory=list, description="Supporting evidence sources")
    factors: Optional[List[str]] = Field(default=None, description="Key factors influencing the decision")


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


@app.post("/api/v1/validate", response_model=ValidateResponse)
async def validate_news(request: ValidateRequest):
    """
    Frontend-friendly validation endpoint used by the React UI in `satya-ai-frontend`.

    Returns a stable shape:
    - verdict: boolean
    - reasoning: string
    - confidence: 0..1
    - evidence: list
    - factors: list (optional)
    """
    try:
        old_stdout = sys.stdout
        sys.stdout = StringIO()

        try:
            # Backend core accepts a single string; for "article" we just pass the text as-is.
            raw = verify_headline(request.text.strip())
        finally:
            sys.stdout = old_stdout

        label = (raw.get("label") or "Unknown").strip()
        score = float(raw.get("score") or 0.0)
        explanation = raw.get("explanation") or ""
        article_links = (raw.get("article_links") or [])[:3]
        breakdown = raw.get("breakdown") or {}

        verdict = label in {"True", "Likely True"}
        relevance: Literal["supports", "contradicts", "neutral"] = "supports" if verdict else "contradicts"

        evidence: List[EvidenceSource] = []
        for url in article_links:
            try:
                host = urlparse(url).netloc or ""
                source = host.replace("www.", "") if host else "Source"
            except Exception:
                source = "Source"
            evidence.append(
                EvidenceSource(
                    title=f"Supporting coverage ({source})",
                    source=source,
                    url=url,
                    relevance=relevance,
                    snippet=None,
                )
            )

        factors: List[str] = []
        if isinstance(breakdown, dict) and breakdown:
            # Convert numeric breakdown into readable bullet points for the UI modal.
            for k, v in breakdown.items():
                try:
                    factors.append(f"{k.replace('_', ' ').title()}: {float(v):.2f}")
                except Exception:
                    factors.append(f"{k.replace('_', ' ').title()}: {v}")

        return ValidateResponse(
            verdict=verdict,
            reasoning=explanation or f"Model label: {label}",
            confidence=max(0.0, min(1.0, score)),
            evidence=evidence,
            factors=factors or None,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Validation failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
