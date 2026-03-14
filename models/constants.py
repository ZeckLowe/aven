from __future__ import annotations

from datetime import datetime
from enum import Enum

class PropertyType(str, Enum):
    SINGLE_FAMILY = "single_family"
    CONDO = "condo"
    TOWNHOUSE = "townhouse"
    MULTI_FAMILY = "multi_family"
    LAND = "land"
    COMMERCIAL = "commercial"
    INDUSTRIAL = "industrial"
    
class ListingStatus(str, Enum):
    ACTIVE = "active"
    PENDING = "pending"
    SOLD = "sold"
    OFF_MARKET = "off_market"
    COMING_SOON = "coming_soon"
    EXPIRED = "expired"
    
class LeadStatus(str, Enum):
    NEW = "new"
    CONTACTED = "contacted"
    QUALIFIED = "qualified"
    NURTURING = "nurturing"
    HOT = "hot"
    CONVERTED = "converted"
    LOST = "lost"
    
class LeadType(str, Enum):
    BUYER = "buyer"
    SELLER = "seller"
    INVESTOR = "investor"
    RENTER = "renter"
    
class AgentRole(str, Enum):
    ORCHESTRATOR = "orchestrator"
    PROPERTY_SEARCH = "property_search"
    MARKET_ANALYST = "market_analyst"
    LEAD_QUALIFIER = "lead_qualifier"
    VALUATION = "valuation"
    NEGOTIATION = "negotiation"
    DOCUMENT = "document"
    SCHEDULER = "scheduler"
    NEIGHBORHOOD = "neighborhood"
    
class WorkflowStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    AWAITING_HUMAN = "awaiting_human"
    
class Intent(str, Enum):
    SEARCH_PROPERTIES = "search_properties"
    GET_VALUATION = "get_valuation"
    MARKET_ANALYSIS = "market_analysis"
    QUALIFY_LEAD = "qualify_lead"
    SCHEDULE_SHOWING = "schedule_showing"
    DRAFT_OFFER = "draft_offer"
    NEIGHBORHOOD_INFO = "neighborhood_info"
    INVESTMENT_ANALYSIS = "investment_analysis"
    GENERAL_INQUIRY = "general_inquiry"