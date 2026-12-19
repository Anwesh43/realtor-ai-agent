from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 

load_dotenv()

class RealtorService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]

    def _handleError(self, message : str):
        print("Error", message)
        return {
            "status": "Error",
            "message": message
        }
    def searchProperties(self, region : str):
        try:
            qpParams = {
                "q": region,
                "api_key": self.apiKey,
                "engine": "realtor"
            }
            response = self.client.getCall(endpoint = "search", qpParams = qpParams)
            keys = ["property_id", "price", "title", "square_feet", "status", "beds", "baths"]
            mainKey = "organic_results"
            results = []
            if mainKey in response:
                organicResults = response[mainKey]
                for organicResult in organicResults:
                    obj = {}
                    for key in keys:
                        if key in organicResult:
                            obj[key] = organicResult[key]
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getPropertyDetails(self, propertyId : str):
        try:
            qpParams = {
                "property_id": propertyId,
                "api_key": self.apiKey, 
                "engine": "realtor_property"
            }
            response = self.client.getCall(endpoint = "search", qpParams = qpParams)
            results = {}
            if "property_results" in response:
                results = response["property_results"]
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getNearestPlaces(self, query : str, latitude : str, longitude: str):
        try:
            qpParams = {
                "q": query, 
                "ll": f"@{latitude},{longitude},14z",
                "engine": "google_maps",
                "api_key": self.apiKey 
            }
            response = self.client.getCall(endpoint = "search", qpParams = qpParams)
            results = []
            if "local_results" in response:
                localResults = response["local_results"]
                keys = ["data_id", "rating", "reviews", "title", "gps_coordinates"]
                for localResult in localResults:
                    obj = {}
                    for key in keys:
                        if key in localResult:
                            obj[key] = localResult[key]
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getPlaceDetails(self, dataId : str, latitude : str, longitude: str):
        try:
            qpParams = {
                "api_key": self.apiKey,
                "type": "place",
                "data": f"!4m5!3m4!1s{dataId}!8m2!3d{latitude}!4d{longitude}",
                "engine": "google_maps"
            }
            response = self.client.getCall("search", qpParams=qpParams)
            results = {}
            if "place_results" in response:
                results = response["place_results"]
            return results 
        except Exception as e:
            return self._handleError(str(e))