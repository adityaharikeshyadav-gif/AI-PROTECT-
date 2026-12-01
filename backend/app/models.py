from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class SecurityStatus(str, Enum):
    SAFE = "SAFE"
    SUSPICIOUS = "SUSPICIOUS"
    MALICIOUS = "MALICIOUS"


class AgentStatus(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    PASSED = "PASSED"
    WARNED = "WARNED"
    BLOCKED = "BLOCKED"
    RETRIED = "RETRIED"


class AgentStepLog(BaseModel):
    agent_name: str
    role: str
    status: AgentStatus
    duration_ms: int
    summary: str
    details: dict = Field(default_factory=dict)


class ProcessPromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="The user prompt to analyze and optimize")
    max_retries: int = Field(default=2, ge=0, le=5)
    target_compression_ratio: float = Field(default=0.5, ge=0.2, le=0.9)
    enable_pii_sanitization: bool = Field(default=True)
    api_key: Optional[str] = Field(default=None, description="Optional Gemini API key override")


class ProcessPromptResponse(BaseModel):
    request_id: str
    status: str  # "APPROVED" | "BLOCKED" | "APPROVED_WITH_WARNINGS"
    original_prompt: str
    final_prompt: Optional[str] = None
    security_status: SecurityStatus
    risk_score: int = Field(..., ge=0, le=100)
    threats_detected: List[str] = Field(default_factory=list)
    pii_masked_count: int = 0
    pii_entities: List[str] = Field(default_factory=list)
    original_tokens: int
    final_tokens: int
    tokens_saved: int
    compression_percentage: float
    semantic_fidelity_score: int = Field(..., ge=0, le=100)
    retries_used: int = 0
    total_duration_ms: int
    supervisor_notes: str
    agent_logs: List[AgentStepLog] = Field(default_factory=list)
