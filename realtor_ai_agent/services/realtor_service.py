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
            "status": "success",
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
            return self._handleError(e)
