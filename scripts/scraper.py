import requests

def scrape(base_url:str, api_url:str, payload:dict={}, access_token=None):
    url = base_url + api_url
    if access_token != None:
        headers = {"Authorization": f"Bearer {access_token}"}
    else:
        headers={}
    
    response = requests.get(url, json=payload, headers=headers)
    print(f"API response status: {response.status_code}")
    print(response.text)
    if response.text:
        return response.json()
