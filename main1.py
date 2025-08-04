# main1.py (Updated)
import weather_fetcher # Hamari weather script ko import kiya

def main(params):
    """
    Yeh function LIVE weather data ke saath mitti ki nami ka hisaab lagata hai.
    """
    print("Fetching live weather data...")
    # Step 1: Live baarish ka data Weather Fetcher se praapt karein
    aaj_ki_baarish = weather_fetcher.get_todays_rainfall()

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

    # Result return karein
    return {
        'final_nami': round(aaj_ki_nami, 2),
        'salah': salah,
        'fetched_rainfall_mm': aaj_ki_baarish
    }

# Local testing ke liye
if __name__ == '__main__':
    print("--- Starting Full System Test ---")
    result = main({})
    print("\n--- Final Result ---")
    print(result)