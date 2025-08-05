# main1.py (Final Combined Code for IBM Cloud Functions)
import requests

def get_todays_rainfall(api_key, lat, lon):
    """
    OpenWeatherMap API se live baarish ka data laata hai.
    """
    api_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        weather_data = response.json()
        rainfall_last_hour = weather_data.get('rain', {}).get('1h', 0)
        return rainfall_last_hour
    except Exception as e:
        # Error hone par 0 return karein
        print(f"Error fetching weather: {e}")
        return 0

def main(params):
    """
    Yeh function LIVE weather data ke saath mitti ki nami ka hisaab lagata hai.
    """
    # Credentials aur settings ko 'params' se lein ya default use karein
    API_KEY = params.get("API_KEY", "d13713a06f84363d739b8bd612455a0b") # Replace with your key
    LATITUDE = params.get("LATITUDE", "28.6139")
    LONGITUDE = params.get("LONGITUDE", "77.2090")

    # Step 1: Live baarish ka data praapt karein
    aaj_ki_baarish = get_todays_rainfall(API_KEY, LATITUDE, LONGITUDE)

    # Step 2: Baaki values set karein
    kal_ki_nami = params.get('kal_ki_nami', 60)
    fasal_paani_usage = params.get('fasal_paani_usage', 10)

    # Step 3: Water Balance Equation ka istemaal karein
    aaj_ki_nami = (kal_ki_nami + aaj_ki_baarish) - (fasal_paani_usage)

    # Step 4: Nami ke aadhaar par salah dein
    if aaj_ki_nami < 40:
        salah = f"Haan, pump chalaane ki zaroorat hai. Mitti mein nami ab {aaj_ki_nami:.2f}% hai."
    else:
        salah = f"Nahi, abhi pump chalaane ki zaroorat nahi hai. Mitti mein paryaapt nami ({aaj_ki_nami:.2f}%) hai."

    # Result return karein (yehi format Watsonx ko chahiye hoga)
    return {
        "salah": salah
    }