
import re
from bs4 import BeautifulSoup
from langdetect import detect, DetectorFactory

import pandas as pd

DetectorFactory.seed = 0

def detect_language(text: str) -> str:
    if not text or not str(text).strip():
        return "unknown"

    try:
        return detect(str(text))
    except Exception:
        return "unknown"

def clean_date(value):
    if pd.isna(value):
        return None

    value = str(value).strip()
    if not value or value.lower() == "nan":
        return None

    dt = pd.to_datetime(value, errors="coerce")
    if pd.isna(dt):
        return None

    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")

def clean_html(text):
    if text is None:
        return ""

    text = str(text).strip()

    if not text:
        return ""

    if "<" in text and ">" in text:
        text = BeautifulSoup(text, "html.parser").get_text(" ", strip=True)

    return re.sub(r"\s+", " ", text).strip()


def clean_text(value):
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def to_float(value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return float(str(value).replace(",", ""))
    except ValueError:
        return None


def build_title(row):
    parts = [
        clean_text(row.get("make")),
        clean_text(row.get("model")),
        clean_text(row.get("model_version"))
    ]
    return " ".join([p for p in parts if p])


def build_equipment(row):
    fields = [
        clean_text(row.get("equipment_comfort")),
        clean_text(row.get("equipment_entertainment")),
        clean_text(row.get("equipment_extra")),
        clean_text(row.get("equipment_safety"))
    ]
    return " ".join([f for f in fields if f])


def build_search_text(row):
    parts = [
        build_title(row),
        clean_text(row.get("make")),
        clean_text(row.get("model")),
        clean_text(row.get("model_version")),
        clean_text(row.get("body_type")),
        clean_text(row.get("transmission")),
        clean_text(row.get("drive_train")),
        clean_text(row.get("fuel_category")),
        clean_text(row.get("primary_fuel")),
        clean_text(row.get("upholstery")),
        clean_text(row.get("nr_seats")),
        clean_text(row.get("nr_doors")),
        build_equipment(row),
        clean_html(row.get("description")),
    ]

    return " ".join([p for p in parts if p])


def transform_row(row: dict) -> dict:
    return {
        "id": clean_text(row.get("id")),
        "title": build_title(row),
        "description": clean_html(row.get("description")),
        "equipment": build_equipment(row),
        "language":detect_language(f"{clean_html(row.get('description'))} {build_equipment(row)}")#"unknown"
         ,
"search_text": build_search_text(row),

        "make": clean_text(row.get("make")),
        "model": clean_text(row.get("model")),
        "body_type": clean_text(row.get("body_type")),
        "transmission": clean_text(row.get("transmission")),
        "drive_train": clean_text(row.get("drive_train")),
        "fuel": clean_text(row.get("fuel_category") or row.get("primary_fuel")),
        "upholstery": clean_text(row.get("upholstery")),

        "price": to_float(row.get("price")),
        "price_currency": clean_text(row.get("price_currency")),
        "mileage": to_float(row.get("mileage_km_raw")),

        "registration_date": clean_date(row.get("registration_date")),
        "production_year": to_float(row.get("production_year")),
        "nr_seats": to_float(row.get("nr_seats")),
        "nr_doors": to_float(row.get("nr_doors")),
        "power_kw": to_float(row.get("power_kw")),

        "city": clean_text(row.get("city")),
        "country_code": clean_text(row.get("country_code")),
        "seller_type": clean_text(row.get("seller_type") or row.get("offer_type"))
    }