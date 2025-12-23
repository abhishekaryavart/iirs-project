from flask import Flask, request, jsonify
import math

app = Flask(__name__)

# Hardcoded rescue resources data
resources = [
    {"id": 1, "name": "Ambulance A", "lat": 28.5400, "lon": 77.3900},
    {"id": 2, "name": "Fire Truck B", "lat": 28.5300, "lon": 77.4000},
    {"id": 3, "name": "Rescue Van C", "lat": 28.5250, "lon": 77.3850},
    {"id": 4, "name": "Ambulance D", "lat": 28.5500, "lon": 77.4200},
    {"id": 5, "name": "Fire Truck E", "lat": 28.5100, "lon": 77.3600},
    {"id": 6, "name": "Rescue Van F", "lat": 28.5350, "lon": 77.3950},
    {"id": 7, "name": "Ambulance G", "lat": 28.5600, "lon": 77.4500},
    {"id": 8, "name": "Fire Truck H", "lat": 28.5200, "lon": 77.3800},
    {"id": 9, "name": "Rescue Van I", "lat": 28.5000, "lon": 77.3500},
    {"id": 10, "name": "Ambulance J", "lat": 28.5450, "lon": 77.3920}
]

# Haversine formula function
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in kilometer

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))

    distance = R * c
    return distance


@app.route("/iirs project", methods=["POST"])
def proximity_search():
    data = request.get_json()

    user_lat = data.get("user_lat")
    user_lon = data.get("user_lon")
    radius_km = data.get("radius_km")

    result = []

    for res in resources:
        dist = haversine(user_lat, user_lon, res["lat"], res["lon"])

        if dist <= radius_km:
            result.append({
                "id": res["id"],
                "name": res["name"],
                "latitude": res["lat"],
                "longitude": res["lon"],
                "distance_km": round(dist, 2)
            })

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
