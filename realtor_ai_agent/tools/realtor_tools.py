from services.realtor_service import RealtorService 

rs = RealtorService()

def searchProperties(region : str):
    print(f"Calling searchProperties tool for {region}")
    return rs.searchProperties(region = region)

def getPropertyDetails(propertyId : str):
    print(f"Calling getPropertyDetails {propertyId}")
    return rs.getPropertyDetails(propertyId=propertyId)

def getNearestPlaces(query : str, latitude : str, longitude : str):
    print(f"Calling getNearestPlaces for {query} at {latitude}, {longitude}")
    return rs.getNearestPlaces(query=query, latitude=latitude, longitude = longitude)

def getPlaceDetails(dataId : str, latitude : str, longitude: str):
    print(f"Calling getPlaceDetails for {dataId} at {latitude}, {longitude}")
    return rs.getPlaceDetails(dataId=dataId, latitude=latitude, longitude = longitude)

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Written html to {fileName}"
    }
def getTools():
    tools = []
    tools.append(searchProperties)
    tools.append(getPropertyDetails)
    tools.append(getNearestPlaces)
    tools.append(getPlaceDetails)
    tools.append(writeHTML)
    return tools 
