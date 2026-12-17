import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def create_sample_data():

    data = {
        "month": [
            1, 2, 3, 4, 5, 6,
            7, 8, 9, 10, 11, 12,
            1, 2, 3, 4, 5, 6,
            7, 8, 9, 10, 11, 12
        ],

        "blood_group": [
            "O+", "O+", "O+", "O+", "O+", "O+",
            "O+", "O+", "O+", "O+", "O+", "O+",
            "B+", "B+", "B+", "B+", "B+", "B+",
            "B+", "B+", "B+", "B+", "B+", "B+"
        ],

        "demand": [
            15, 17, 16, 18, 20, 22,
            21, 23, 25, 24, 26, 28,
            10, 12, 11, 13, 14, 15,
            16, 17, 18, 19, 20, 22
        ]
    }

    return pd.DataFrame(data)


def predict_demand(blood_group, month):

    df = create_sample_data()

    # Convert blood groups into numbers
    blood_group_mapping = {
        "A+": 0,
        "A-": 1,
        "B+": 2,
        "B-": 3,
        "AB+": 4,
        "AB-": 5,
        "O+": 6,
        "O-": 7
    }

    df["blood_group_code"] = df["blood_group"].map(
        blood_group_mapping
    )

    X = df[["month", "blood_group_code"]]
    y = df["demand"]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    blood_group_code = blood_group_mapping[blood_group]

    prediction = model.predict([
        [month, blood_group_code]
    ])

    return round(prediction[0])


if __name__ == "__main__":

    prediction = predict_demand("O+", 7)

    print(
        f"Predicted O+ demand: {prediction} units"
    )