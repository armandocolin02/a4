# webapi.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

from abc import ABC, abstractmethod
import urllib.request
import urllib.error
import json
class WebAPI(ABC):
  def __init__(self):
      self.apikey = ""


    
  def _download_url(self, url: str) -> dict:
    #TODO: Implement web api request code in a way that supports
    # all types of web APIs
    headers = {"User-Agent": "Mozilla/5.0"}
    request_object = urllib.request.Request(url, headers=headers)

    try:
        response = urllib.request.urlopen(request_object)
        json_results = response.read()
        parsed_data = json.loads(json_results)
        response.close()

        return parsed_data
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise Exception("API not available")
        elif e.code == 503:
            raise Exception("API not available")
        else:
            raise Exception("HTTP error")
    except urllib.error.URLError:
        raise Exception("Loss of local connection")
    except json.JSONDecodeError:
        raise Exception("data not accesible ")
    except Exception as e:
        raise Exception("something is wrong")

  def set_apikey(self, apikey:str) -> None:
    self.apikey = apikey

  @abstractmethod
  def load_data(self):
    pass

  @abstractmethod
  def transclude(self, message:str) -> str:
    pass
