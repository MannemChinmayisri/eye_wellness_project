import requests

API_KEY = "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"

def get_wellness_advice(status):
    url = "https://api.openai.com/v1/responses"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-4.1-mini",
        "input": f"Give short eye wellness advice for: {status}"
    }

    response = requests.post(url, headers=headers, json=payload)

    print("Status:", response.status_code)
    print("Response:", response.text)

    data = response.json()

    if "output" in data:
        return data["output"][0]["content"][0]["text"]
    else:
        return f"Error: {data}"