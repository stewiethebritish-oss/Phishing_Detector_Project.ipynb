import os
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Define multi-channel structured output schema
class ThreatAnalysis(BaseModel):
    threat_type: str = Field(description="The category of input analyzed: Email, SMS, or URL.")
    risk_score: int = Field(description="A score from 0 to 100 indicating phishing or malicious probability.")
    risk_level: str = Field(description="Must be exactly one of: CRITICAL, HIGH, MEDIUM, LOW.")
    indicator_analysis: str = Field(description="Detailed breakdown of malicious phrasing, spoofed senders, or suspicious domains.")
    payload_risk: str = Field(description="Evaluation of attached links, phone numbers, or call-to-actions.")
    recommendation: str = Field(description="Suggested user action based on risk level.")

def analyze_threat(input_text: str, input_category: str, api_key: str) -> ThreatAnalysis:
    # Initialize Gemini LLM with the provided key (using 3.5-flash)
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash", 
        google_api_key=api_key, 
        temperature=0.0
    )
    
    # Enforce Pydantic schema output
    structured_llm = llm.with_structured_output(ThreatAnalysis)
    
    # Prompt template for Multi-Channel Cybersecurity agent
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an elite cybersecurity AI agent specializing in multi-channel threat detection (Emails, SMS text messages, and standalone URLs). 
        Analyze the given input based on its category ({category}). Evaluate:
        - Sender authenticity / source redirection.
        - Psychological manipulation (urgency, fear, fake rewards, banking alerts).
        - Malicious or shortened web links / phone number traps.
        
        Classify the risk:
        CRITICAL (70-100), HIGH (50-69), MEDIUM (30-49), LOW (0-29)."""),
        ("human", "Analyze this {category} input:\n\n{content}")
    ])
    
    chain = prompt | structured_llm
    return chain.invoke({"category": input_category, "content": input_text})
