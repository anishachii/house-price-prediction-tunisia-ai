def predict_price(features):

    # -----------------------------
    # BASE MARKET PRICE (Tunisia realistic range)
    # -----------------------------
    base_price_m2 = 2400  # slightly updated realistic average (TND/m²)

    # -----------------------------
    # GOVERNORATE MARKET MULTIPLIERS (REALISTIC TUNISIA HOUSING MARKET)
    # -----------------------------
    governorates = {
        "Tunis": 1.95,
        "Ariana": 1.35,
        "Ben Arous": 1.40,
        "Manouba": 1.20,

        "Nabeul": 1.70,
        "Zaghouan": 1.10,

        "Bizerte": 1.25,
        "Béja": 0.85,
        "Jendouba": 0.80,
        "Kef": 0.75,
        "Siliana": 0.78,

        "Sousse": 1.80,
        "Monastir": 1.65,
        "Mahdia": 1.20,

        "Sfax": 1.10,

        "Kairouan": 0.70,
        "Kasserine": 0.60,
        "Sidi Bouzid": 0.58,

        "Gafsa": 0.65,
        "Gabès": 0.90,
        "Medenine": 0.95,
        "Tataouine": 0.60,

        "Tozeur": 0.70,
        "Kebili": 0.68
    }

    # -----------------------------
    # LOCATION FACTOR (PRIMARY DRIVER)
    # -----------------------------
    gov_factor = governorates.get(features.governorate, 1.0)

    # coastal boost (extra realism)
    coastal_boost = 1.10 if features.beach_view == 1 else 1.0

    # -----------------------------
    # CORE PRICE
    # -----------------------------
    price = features.Area * base_price_m2 * gov_factor * coastal_boost

    # -----------------------------
    # ROOM VALUE (diminishing returns)
    # -----------------------------
    price += (features.room ** 1.2) * 9000
    price += features.bathroom * 7500
    price += features.pieces * 3500

    # -----------------------------
    # AGE DEPRECIATION (REALISTIC CURVE)
    # -----------------------------
    price *= max(0.55, 1 - (features.age * 0.015))

    # -----------------------------
    # FEATURES (REAL MARKET IMPACT)
    # -----------------------------
    price += features.garage * 20000
    price += features.garden * 18000
    price += features.concierge * 12000
    price += features.pool * 55000
    price += features.elevator * 15000
    price += features.furnished * 18000
    price += features.equipped_kitchen * 14000
    price += features.central_heating * 12000
    price += features.air_conditioning * 18000

    # views (high impact in Tunisia coastal market)
    price += features.beach_view * 80000
    price += features.mountain_view * 25000

    # luxury scaling (non-linear)
    price *= (1 + (features.luxury_score * 0.06))

    return round(price, 0)