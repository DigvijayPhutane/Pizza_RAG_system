import json 
import re

def extract_json(response):
    # Use regex to find the JSON part in the response
    match = re.search(r'\{.*\}', response, re.DOTALL)
    if not match:
        return None
    
    return json.loads(match.group())
        