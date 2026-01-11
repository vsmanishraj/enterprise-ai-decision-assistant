
import os
import openai

def generate_explanation(features, prediction):
    """
    Generates a business explanation for the sales prediction using OpenAI's API.
    Falls back to a heuristic explanation if the API key is missing or fails.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    context = f"""
    Context:
    - Sector: {features.get('Sector')}
    - Region: {features.get('Region')}
    - Employee Count: {features.get('EmployeeCount')}
    - Ad Spend: ${features.get('AdSpend')}
    - Seasonality Index: {features.get('SeasonalityIndex')}
    - Previous Sales: ${features.get('PreviousSales')}
    
    Prediction:
    - Forecasted Sales Revenue: ${prediction}
    """
    
    if not api_key:
        return (
            "**Automated Insight (Offline Mode):**\n"
            f"Based on the historical data, a sales revenue of ${prediction} is forecasted. "
            f"Key drivers likely include the Ad Spend of ${features.get('AdSpend')} and "
            f"the seasonality index of {features.get('SeasonalityIndex')}. "
            "Note: Configure OPENAI_API_KEY for deeper AI-driven insights."
        )

    try:
        client = openai.OpenAI(api_key=api_key)
        prompt = f"""
        You are an expert Enterprise Sales Analyst. 
        Analyze the following data and the predicted sales revenue.
        Provide a concise, 3-sentence business explanation of WHY this revenue is predicted 
        and suggest ONE actionable strategy to improve it.
        
        {context}
        """
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful business intelligence assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"LLM Error: {e}")
        return (
            "**Automated Insight (Fallback):**\n"
            f"Prediction: ${prediction}. "
            "Unable to generate detailed AI explanation at this time. "
            "Please check API configuration."
        )
