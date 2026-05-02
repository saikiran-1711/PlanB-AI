import openai

def enhance_plan(plan_data):
    openai.api_key = "YOUR_API_KEY"  # Replace with your key

    prompt = f"""
You are PlanB AI, a last-minute planner.

Improve this plan and make it more realistic, structured, and concise:

{plan_data}

Format properly.
"""

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response['choices'][0]['message']['content']
    except:
        return None