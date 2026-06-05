import requests
import pandas as pd
import matplotlib.pyplot as plt

cities = {
    "Chennai": (13.08, 80.27),
    "Bangalore": (12.97, 77.59),
    "Delhi": (28.61, 77.20)
}

weather_data = []

for city, coord in cities.items():
    lat = coord[0]
    long = coord[1]

    url = f'https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current_weather=true'

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        temperature = data['current_weather']['temperature']
        wind = data['current_weather']['windspeed']

        weather_data.append({
            'City': city,
            'Temperature': temperature,
            'Wind Speed': wind
        })

    except Exception as e:
        print(f"Error fetching data for {city}: {e}")

df = pd.DataFrame(weather_data)

print(df)

df.to_csv('weather_data.csv', index=False)

plt.figure(figsize=(10, 5))

plt.bar(df['City'], df['Temperature'],color='blue',edgecolor='black')
plt.plot(df['City'], df['Temperature'],marker='o',color='red')
plt.xlabel('City')
plt.ylabel('Temperature')
plt.title('Temperature Comparison')

plt.savefig('temperature_comparison.png')
df.to_csv('weather_data.csv', index=False)
plt.show()