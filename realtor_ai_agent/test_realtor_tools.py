from tools.realtor_tools import getNearestPlaces, getPlaceDetails, searchProperties, getPropertyDetails
from typing import Dict 
import json 

def writeFile(fileName : str, data: Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")

if __name__ == "__main__":
    properties = searchProperties("New York")
    writeFile("test_search_properties.json", properties)
    if len(properties) > 0:
        propertyDetail = getPropertyDetails(propertyId=properties[0]["property_id"])
        writeFile("test_property_details.json", propertyDetail)
        if "gps_coordinates" in propertyDetail:
            gpsCoordinates = propertyDetail["gps_coordinates"]
            if "latitude" in gpsCoordinates and "longitude" in gpsCoordinates:
                nearestPlaces = getNearestPlaces(query = "coffee", latitude = gpsCoordinates["latitude"], longitude=gpsCoordinates["longitude"])
                # print(nearestPlaces)
                writeFile("test_nearest_places.json", nearestPlaces)
                if len(nearestPlaces) > 0:
                    nearestPlaceFirst = nearestPlaces[0]
                    gpsCoordinates = nearestPlaceFirst["gps_coordinates"]
                    writeFile("test_place_details.json", getPlaceDetails(dataId = nearestPlaceFirst["data_id"], latitude=gpsCoordinates["latitude"], longitude=gpsCoordinates["longitude"]))
        
