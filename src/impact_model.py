import pandas as pd


def load_financial_data(path):

    data = pd.read_excel(
        path,
        sheet_name="ethiopia_fi_unified_data"
    )

    impact = pd.read_excel(
        path,
        sheet_name="Impact_sheet"
    )

    return data, impact

def calculate_event_effect(
    event_date,
    forecast_date,
    magnitude,
    lag_months
):

    months = (
        forecast_date.year-event_date.year
    )*12 + (
        forecast_date.month-event_date.month
    )

    if months < lag_months:
        return 0

    decay = 1 / (1 + months/12)

    return magnitude * decay