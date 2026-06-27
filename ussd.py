from model import predict_risk

def handle_ussd(text):
    # =====================================
    # FIRST MENU
    # =====================================
    if text == "":
        return (
            "CON karibu upate utabiri wa hali ya hewa kwenye ziwa\n"
            "1. Mwanza\n"
            "2. Bukoba\n"
            "3. Musoma"
        )

    # =====================================
    # SECOND MENU
    # =====================================
    elif text in ["1", "2", "3"]:
        return (
            "CON chagua muda wa kutabiri\n"
            "1. 3 masaa\n"
            "2. 6 masaa\n"
            "3. 12 masaa"
        )

    # =====================================
    # FINAL PREDICTION
    # =====================================
    else:
        try:
            region_choice, time_choice = text.split("*")

            region_map = {
                "1": "mwanza",
                "2": "bukoba",
                "3": "musoma"
            }

            time_map = {
                "1": 3,
                "2": 6,
                "3": 12
            }

            region = region_map[region_choice]
            hours = time_map[time_choice]

            risk = predict_risk(region, hours)

            if risk is None:
                return "END Forecast unavailable."

            messages = {
                "LOW": "hali ya hewa ni njema kwa uvuvi wa samaki.",
                "MEDIUM": "Tafadhali kuwa na tahadhari.",
                "HIGH": "hatari kubwa. Epuka uvuvi.",
                "UNKNOWN": "Viungo vya hatari havijui."
            }

            return (
                f"END Lake Victoria Alert\n"
                f"Region: {region.title()}\n"
                f"Forecast: {hours} Hours\n"
                f"Risk: {risk}\n"
                f"{messages.get(risk)}"
            )

        except Exception as e:
            return f"END Error: {str(e)}"