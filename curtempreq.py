import requests
import logging
import json

logging.basicConfig(level=logging.DEBUG)


def getWeatherFile():
  with open('weatherdata.json', 'r', encoding='utf-8') as f:
    content = f.read()
    print(content)




def getCurrentTemp():

  try:
  
    # 200
    #url = 'https://api.open-meteo.com/v1/forecast?latitude=41.8501&longitude=-71.4662&current=temperature_2m&timezone=America%2FNew_York&forecast_days=1&wind_speed_unit=mph&temperature_unit=fahrenheit&precipitation_unit=inch'
    
    # 404
    url="https://example.com/this-page-does-not-exist"
    
    logging.info("getting request")
    response = requests.get(url, timeout=5)
    logging.info(f"Status Code: {response.status_code}")
    
    response.raise_for_status()
    
    if response.status_code == 200 and 'application/json' in response.headers.get('content-type', ''):
        data = response.json()
        with open("weatherdata.json", "w", encoding="utf-8") as f:
          json.dump(data, f, indent=4)
        logging.info("file saved")
        logging.info("---- getCurrentTemp Returning ---\n")
    
    return data
  

  except requests.exceptions.HTTPError as e:
      if e.response.status_code == 404:
          print(f"Error: The requested page was not found (404 Error) at {url}.")
      else:
          print(f"An HTTP error occurred: {e}")
      getWeatherFile()
      return None

  except requests.exceptions.RequestException as e:
      print(f"A general request error occurred: {e}")
      getWeatherFile()
      return None
