%%writefile detector.py
import os
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Define structured output schema
class PhishingAnalysis(BaseModel):
    risk_score: int = Field(description="A score from 0 to 100 indicating phishing probability.")
    risk_level: str = Field(description="Must be exactly one of: CRITICAL, HIGH, MEDIUM, LOW.")
    header_analysis: str = Field(description="Explanation of spoofing or urgency in headers.")
    body_analysis: str = Field(description="Explanation of suspicious links, grammar, or manipulation.")
    recommendation: str = Field(description="Suggested user action based on risk level.")

def analyze_email(email_text: str, api_key: str) -> PhishingAnalysis:
    # Initialize Gemini LLM with the provided key
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash", 
        google_api_key=api_key, 
        temperature=0.0
    )
    
    # Enforce Pydantic schema output
    structured_llm = llm.with_structured_output(PhishingAnalysis)
    
    # Prompt template for Cybersecurity agent
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an elite cybersecurity AI agent specializing in phishing detection. 
        Analyze the given email. Evaluate:
        - Header information for spoofed domains or impersonation.
        - Body content for urgency, financial demands, or suspicious URLs.
        
        Classify the risk:
        CRITICAL (70-100), HIGH (50-69), MEDIUM (30-49), LOW (0-29)."""),
        ("human", "Analyze this email:\n\n{email}")
    ])
    
    chain = prompt | structured_llm
    return chain.invoke({"email": email_text})
