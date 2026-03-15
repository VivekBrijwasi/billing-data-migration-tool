import streamlit as st
import pandas as pd
import asyncio

from src.data_cleaner import clean_data
from src.validator import validate_data
from src.schema_mapper import map_schema
from src.api_sender import send_all

st.title("Billing Data Migration Tool")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:

    try:
        # safer CSV reading
        df = pd.read_csv(uploaded_file, engine="python", on_bad_lines="skip")

        st.subheader("Original Data")
        st.write(df)

        # clean data
        df = clean_data(df)

        # validate
        valid, invalid = validate_data(df)

        st.subheader("Valid Records")
        st.write(valid)

        st.subheader("Invalid Records")
        st.write(invalid)

        if st.button("Send Valid Data to API"):

            # ⚠ FIX: iterate rows correctly
            mapped_data = [map_schema(row) for _, row in valid.iterrows()]

            asyncio.run(send_all(mapped_data))

            st.success("Migration completed!")

    except Exception as e:
        st.error(f"Error reading CSV: {e}")