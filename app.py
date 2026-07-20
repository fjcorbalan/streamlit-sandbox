import streamlit as st
import pandas as pd
import plotly.express as px

ingresos_df = pd.read_csv(
    "data/P0_dataset.csv",
    sep=";"
)

ingresos_df["fecha"] = pd.to_datetime(
    ingresos_df["fecha"],
    format="%d/%m/%Y"
)

fig = px.line(
    ingresos_df,
    x="fecha",
    y=[
        "ingresos_hoteles_eur",
        "ingresos_restaurantes_eur"
    ],
    title="Ingresos Hoteles vs Restaurantes"
)

st.plotly_chart(fig)