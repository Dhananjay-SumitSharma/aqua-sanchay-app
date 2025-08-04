# weather_fetcher.py
import requests

# Apni credentials.txt file se OpenWeatherMap ki API Key yahan paste karein
API_KEY = "d13713a06f84363d739b8bd612455a0b"

# Aapke khet ka Latitude aur Longitude (example ke liye Delhi ka hai)
# Aap apne sheher ka lat/long Google se nikaal kar yahan daal sakte hain
LATITUDE = "28.6139"
LONGITUDE = "77.2090"

# OpenWeatherMap API ka URL
API_URL = f"https://api.openweathermap.org/data/2.5/weather?lat={LATITUDE}&lon={LONGITUDE}&appid={API_KEY}&units=metric"

def get_todays_rainfall():
    """
    OpenWeatherMap API se live baarish ka data laata hai.
    """
    try:
        response = requests.get(API_URL)
        response.raise_for_status() # Agar koi error ho (jaise 401, 404) to ruk jaaye

        weather_data = response.json()

        # API response se baarish ki maatra nikalein (mm mein)
        # 'rain' object aur '1h' key ho sakti hai, agar nahi hai to 0 maan lein
        rainfall_last_hour = weather_data.get('rain', {}).get('1h', 0)

        print(f"API Call Successful. Rainfall in last 1 hour: {rainfall_last_hour} mm")
        return rainfall_last_hour

    except requests.exceptions.RequestException as e:
        print(f"API Connection Error: {e}")
        return 0 # Error hone par 0 return karein

# Is file ko seedhe chala kar test karne ke liye
if __name__ == '__main__':
    get_todays_rainfall()