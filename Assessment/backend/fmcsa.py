import requests
import os
from dotenv import load_dotenv

load_dotenv()

FMCSA_API_KEY = os.getenv("FMCSA_API_KEY")

def verify_carrier(mc_number):

    try:

        url = (
            f"https://mobile.fmcsa.dot.gov/qc/services/carriers/"
            f"{mc_number}?webKey={FMCSA_API_KEY}"
        )

        response = requests.get(url)

        if response.status_code != 200:
            return {
                "approved": False,
                "reason": "FMCSA lookup failed"
            }

        return {
            "approved": True,
            "mc_number": mc_number
        }

    except Exception as e:

        return {
            "approved": False,
            "reason": str(e)
        }