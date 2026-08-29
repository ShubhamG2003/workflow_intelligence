from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    Float,
    Table,
)
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


# -------------------------
# Many-to-many relationships
# -------------------------

activity_roles = Table(
    "activity_roles",
    Base.metadata,
    Column(
        "activity_id",
        ForeignKey("activities.id"),
        primary_key=True,
    ),
    Column(
        "role_id",
        ForeignKey("roles.id"),
        primary_key=True,
    ),
    Column(
        "exposure_level",
        String(50),
        nullable=False,
        default="MEDIUM",
    ),
    Column(
        "exposure_score",
        Float,
        nullable=False,
        default=0.5,
    ),
)


role_skills = Table(
    "role_skills",
    Base.metadata,
    Column("role_id", ForeignKey("roles.id"), primary_key=True),
    Column("skill_id", ForeignKey("skills.id"), primary_key=True),
)


# -------------------------
# Industry
# -------------------------

class Industry(Base):
    __tablename__ = "industries"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, unique=True)
    description = Column(Text)

    value_chains = relationship(
        "ValueChain",
        back_populates="industry",
        cascade="all, delete-orphan",
    )


# -------------------------
# Value Chain
# -------------------------

class ValueChain(Base):
    __tablename__ = "value_chains"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)

    industry_id = Column(
        Integer,
        ForeignKey("industries.id"),
        nullable=False,
    )

    industry = relationship(
        "Industry",
        back_populates="value_chains",
    )

    processes = relationship(
        "Process",
        back_populates="value_chain",
        cascade="all, delete-orphan",
    )


# -------------------------
# Process
# -------------------------

class Process(Base):
    __tablename__ = "processes"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)

    value_chain_id = Column(
        Integer,
        ForeignKey("value_chains.id"),
        nullable=False,
    )

    value_chain = relationship(
        "ValueChain",
        back_populates="processes",
    )

    activities = relationship(
        "Activity",
        back_populates="process",
        cascade="all, delete-orphan",
    )


# -------------------------
# Activity
# -------------------------

class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)

    process_id = Column(
        Integer,
        ForeignKey("processes.id"),
        nullable=False,
    )

    process = relationship(
        "Process",
        back_populates="activities",
    )

    roles = relationship(
        "Role",
        secondary=activity_roles,
        back_populates="activities",
    )

    ai_opportunities = relationship(
        "AIOpportunity",
        back_populates="activity",
        cascade="all, delete-orphan",
    )

    future_changes = relationship(
        "FutureChange",
        back_populates="activity",
        cascade="all, delete-orphan",
    )


# -------------------------
# Role
# -------------------------

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, unique=True)
    description = Column(Text)

    activities = relationship(
        "Activity",
        secondary=activity_roles,
        back_populates="roles",
    )

    skills = relationship(
        "Skill",
        secondary=role_skills,
        back_populates="roles",
    )


# -------------------------
# Skill
# -------------------------

class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False, unique=True)
    category = Column(String(100))
    description = Column(Text)

    roles = relationship(
        "Role",
        secondary=role_skills,
        back_populates="skills",
    )


# -------------------------
# AI Opportunity
# -------------------------

class AIOpportunity(Base):
    __tablename__ = "ai_opportunities"

    id = Column(Integer, primary_key=True)

    name = Column(String(200), nullable=False)
    description = Column(Text)

    automation_level = Column(String(50))

    automation_score = Column(Float)

    rationale = Column(Text)

    activity_id = Column(
        Integer,
        ForeignKey("activities.id"),
        nullable=False,
    )

    activity = relationship(
        "Activity",
        back_populates="ai_opportunities",
    )


# -------------------------
# Future Change
# -------------------------

class FutureChange(Base):
    __tablename__ = "future_changes"

    id = Column(Integer, primary_key=True)

    change_type = Column(String(100))
    description = Column(Text)
    timeframe = Column(String(100))

    activity_id = Column(
        Integer,
        ForeignKey("activities.id"),
        nullable=False,
    )

    activity = relationship(
        "Activity",
        back_populates="future_changes",
    )


# -------------------------
# Research Source
# -------------------------

class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True)

    title = Column(String(300), nullable=False)
    url = Column(String(1000))
    source_type = Column(String(100))

    description = Column(Text)
