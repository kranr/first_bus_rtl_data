# We are going to implement this using GTFS Realtime which is a binary format using Protocol Buffers. 
import requests
from google.transit import gtfs_realtime_pb2
import time

# My own api key linked to BODS account
api_key = 'a47c1da2cba8d09f91fe3fb3a2282f02f2f09aa5'

# taken from: https://www.gov.uk/government/publications/technical-guidance-publishing-location-data-using-the-bus-open-data-service-siri-vm/technical-guidance-siri-vm
# interactive api: https://data.bus-data.dft.gov.uk/api/buslocation-api/openapi/#/GTFS%20RT%20Data%20feed/get_api_v1_gtfsrtdatafeed_
siri_msg_struct = {
    'producerRef': '',
    'originRef': '',
    'destinationRef': '',
    'operatorRef': '',
    'blockRef': '',
    'vehicleJourneyRef': '',
    'vehicleRef': '',
    'lineRef': '',
}

# Base URL for GTFS Realtime data feed
base_url = 'https://data.bus-data.dft.gov.uk/api/v1/gtfsrtdatafeed/'

# Set up headers with API key
headers = {
    #'X-Api-Key': api_key,
    #'Accept': 'application/x-protobuf'  # Request protobuf format
}

# Query parameters based on your example:
# boundingBox format: min_longitude,min_latitude,max_longitude,max_latitude
# For Bristol area (where First Bus Route 70 operates), adjust these coordinates
bounding_box = '-2.93,53.374,-3.085,53.453'  # Your example coordinates (Liverpool area)

# Route IDs - comma-separated (e.g., Route 70 for First Bus)
route_ids = '70'  # or '45,26' for multiple routes

# Time parameters (Unix timestamps)
# For current time, you can use:
current_time = int(time.time())
# Or specify a specific time like in your example:
# start_time = 1609518528

params = {
    'boundingBox': bounding_box,
    'routeId': route_ids,
    'startTimeAfter': current_time - 3600,  # 1 hour ago
    'startTimeBefore': current_time + 3600,  # 1 hour from now
    'apiKey': api_key,
}

# Make the API request
response = requests.get(base_url, headers=headers, params=params)
print(f"Full URL with params: {response.url}")
print(f"response: {response}")
if response.status_code == 200:
    # Parse the protobuf binary response
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(response.content)
    
    print(f"Feed header timestamp: {datetime.fromtimestamp(feed.header.timestamp)}")
    print(f"Number of entities: {len(feed.entity)}")