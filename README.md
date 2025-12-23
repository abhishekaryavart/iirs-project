Introduction

In disaster management system, finding nearest rescue resource is very important. During emergency situation like fire, flood or accident, delay of few minutes can cause big loss.

Normal database search works on text, but it cannot search based on distance. So in this project, a Proximity Search API is developed which finds nearby rescue resources using GPS location.

Theory Section
1. Haversine Formula

Haversine Formula is used to calculate distance between two locations on Earth using latitude and longitude.

We cannot use simple Euclidean distance because Earth is round, not flat. Latitude and longitude points are present on curved surface of Earth. Because of this, straight line distance gives incorrect result.

Haversine Formula consider Earth curvature and calculate accurate distance in kilometer. This formula is mostly used in GPS, maps and location based services.

2. JSON and REST API

JSON stands for JavaScript Object Notation. It is a light weight and human readable data format.

JSON is standard format for REST API because:

It is easy to read and write

It works with almost all programming language

Data transfer is fast

In this project, API input and output both are in JSON format.

Technical Requirement

Backend Language: Python

Framework: Flask

Database: Hardcoded resource list

Distance Logic: Haversine Formula

Each resource has following details:

ID

Name

Latitude

Longitude

Logic Explanation

API receive user latitude, longitude and search radius.

Each resource location is checked one by one.

Distance is calculated using Haversine Formula.

If distance is inside given radius, resource is selected.

Final output is returned in JSON format.

API Example
Input Payload
{
  "user_lat": 28.5355,
  "user_lon": 77.3910,
  "radius_km": 5
}

Output
[
  {
    "id": 1,
    "name": "Ambulance A",
    "latitude": 28.54,
    "longitude": 77.39,
    "distance_km": 0.53
  },
  {
    "id": 6,
    "name": "Rescue Van F",
    "latitude": 28.535,
    "longitude": 77.395,
    "distance_km": 0.37
  }
]

Conclusion

This project shows how distance based searching can be implemented using real GPS coordinate. It is very helpful in disaster management system where nearest rescue help must be found quickly to save human life.