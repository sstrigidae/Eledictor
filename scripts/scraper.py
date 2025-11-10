import requests

def scrape(base_url:str, api_url:str, access_token=None):
    url = base_url + api_url
    if access_token != None:
        headers = {"Authorization": f"Bearer {access_token}"}
    else:
        headers={}
    payload = {}
    response = requests.get(url, data=payload, headers=headers)
    if response.text:
        return response.json()
    else:
        print(f"API response status: {response.status_code}")
