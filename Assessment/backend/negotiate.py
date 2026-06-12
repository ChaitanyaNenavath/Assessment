def negotiate(load_rate, carrier_offer):

    max_rate = load_rate * 1.10

    if carrier_offer <= max_rate:

        return {
            "accepted": True,
            "final_rate": carrier_offer,
            "message": "Offer accepted"
        }

    return {
        "accepted": False,
        "counter_offer": round(max_rate, 2),
        "message": f"Best we can do is {round(max_rate,2)}"
    }