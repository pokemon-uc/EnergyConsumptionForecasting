import joblib
import json

h = joblib.load('energy_model_house.pkl')
i = joblib.load('energy_model.pkl')

out = {
    "HOUSEHOLD": list(getattr(h, "feature_names_in_", [])),
    "INDUSTRY": list(getattr(i, "feature_names_in_", []))
}

with open("out.json", "w") as f:
    json.dump(out, f, indent=4)
