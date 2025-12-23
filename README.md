Project Name: IIRS Project – Proximity Search Service
1. Setup Instructions
Software Required

Python (version 3.9 or above)

Flask library

Postman or any API testing tool (optional)

Steps to Run Project

Download or clone this project from GitHub.

Open Command Prompt / Terminal inside the project folder.

Install required library using below command:

pip install -r requirements.txt


Run the python file:

python app.py


Flask server will start on:

http://127.0.0.1:5000

2. Theory / Research Section
Haversine Formula

Haversine Formula is used to calculate distance between two locations on Earth using latitude and longitude values.

We cannot use normal distance formula because Earth is not flat. Latitude and longitude points are on curved surface of Earth, so straight line distance gives wrong output.

Haversine Formula consider the round shape of Earth and gives correct distance in kilometer. Because of this reason it is widely used in GPS, Google Maps and other location based services.

JSON and REST API

JSON stands for JavaScript Object Notation. It is a light weight and easy to understand data format.

JSON is commonly used in REST APIs because:

Data is easy to read

It supports almost all programming languages

Data transfer is fast and simple

In this project, request data and response data both are handled in JSON format.

3. How the Solution Works

API receives user latitude, longitude and search radius.

Project already contains list of rescue resources like ambulance and fire truck.

Distance between user and each resource is calculated using Haversine Formula.

If distance is within given radius, that resource is selected.

Finally all nearby resources are returned in JSON response.

4. API Details
API Endpoint
POST /proximity-search

Input Example
{
  "user_lat": 28.5355,
  "user_lon": 77.3910,
  "radius_km": 5
}

Output Example
[
  {
    "id": 1,
    "name": "Ambulance A",
    "latitude": 28.54,
    "longitude": 77.39,
    "distance_km": 0.53
  }
]

5. Technical Requirements Followed

Backend developed using Python and Flask

Haversine Formula implemented manually

No GUI tools are used

REST API with JSON input and output

Hardcoded dataset with more than 10 resources

6. Conclusion

This project explains how proximity search can be implemented using real GPS coordinates. It is useful in disaster management systems where finding nearest help quickly is very important to save human life.