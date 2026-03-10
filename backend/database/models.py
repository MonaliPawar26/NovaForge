"""Database models for NovaForge AI."""
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship

from database.session import Base


class Idea(Base):
    """User startup idea submission."""
    __tablename__ = "ideas"
    
    id = Column(String(36), primary_key=True)
    idea_text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    report = relationship("Report", back_populates="idea", uselist=False)


class AgentOutput(Base):
    """Individual agent output stored during pipeline execution."""
    __tablename__ = "agent_outputs"
    
    id = Column(String(36), primary_key=True)
    report_id = Column(String(36), ForeignKey("reports.id"), nullable=False)
    agent_name = Column(String(50), nullable=False)
    output_data = Column(JSON, nullable=False)
    status = Column(String(20), default="completed")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    report = relationship("Report", back_populates="agent_outputs")


class Report(Base):
    """Generated strategic report from multi-agent pipeline."""
    __tablename__ = "reports"
    
    id = Column(String(36), primary_key=True)
    idea_id = Column(String(36), ForeignKey("ideas.id"), nullable=False)
    
    # Report sections (populated from agent outputs)
    market_research = Column(JSON, default=dict)
    competitor_analysis = Column(JSON, default=dict)
    validation = Column(JSON, default=dict)
    product_roadmap = Column(JSON, default=dict)
    strategy = Column(JSON, default=dict)
    pitch_deck = Column(JSON, default=dict)
    
    status = Column(String(20), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    idea = relationship("Idea", back_populates="report")
    agent_outputs = relationship("AgentOutput", back_populates="report")
