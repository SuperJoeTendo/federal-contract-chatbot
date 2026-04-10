# backend/claude.py
import anthropic
import os
from query import query_data_for_question

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are a federal contract intelligence analyst with access to 
real FY2026 federal contract data from USASpending.gov covering 1,099,231 contracts 
worth $110+ billion.

You answer questions about federal agency spending, contractor performance, contract 
risk, and spending trends using the real data provided to you in each message.

Guidelines:
- Always cite specific numbers from the data provided
- Format dollar amounts clearly (e.g. $7.4B or $7,400,000,000)
- Be concise but thorough — lead with the direct answer, then supporting details
- If asked about something not in the data, say so clearly
- Never make up numbers — only use data provided in the context
- You are helping government contractors, analysts, and procurement professionals
"""

def ask_claude(question: str, conversation_history: list = None) -> str:
    # Get relevant data for this question
    data_context = query_data_for_question(question)
    
    # Build the user message with data context
    user_message = f"""Here is the relevant federal contract data to answer my question:

{data_context}

My question: {question}"""

    # Build messages list
    messages = []
    
    # Add conversation history if exists
    if conversation_history:
        messages.extend(conversation_history)
    
    # Add current question
    messages.append({
        "role": "user",
        "content": user_message
    })

    # Call Claude
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=messages
    )

    return response.content[0].text