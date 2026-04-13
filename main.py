def predict_for_farmer():
    df = pd.read_csv(DATA_PATH)
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODER_PATH)

   
    village_id = input("Enter Village ID (example: VLG_054): ").strip()
    land_size = float(input("Enter Land Size in hectares: "))

    
    if village_id in df["village_id"].values:
        row = df[df["village_id"] == village_id].mean(numeric_only=True)
        texture = df[df["village_id"] == village_id]["soil_texture"].mode()[0]
        row["soil_texture"] = encoders["soil_texture"].transform([texture])[0]
    else:
        print("Village ID not found in dataset.")
        return

  


    storage_map = {"Low": 10, "Medium": 25, "High": 40}
    storage_per_ha = storage_map[soc_class]
    total_storage = storage_per_ha * land_size
    credits = total_storage
    earnings_inr = credits * 400  

    print("\n--- Farmer Result ---")
    print(f"Village: {village_id}")
    print(f"SOC Class: {soc_class}")
    print(f"Estimated Carbon Storage (tCO₂): {total_storage}")
    print(f"Carbon Credits: {credits}")
    print(f"Earnings (₹): {earnings_inr}")
