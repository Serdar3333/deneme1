import datetime as dt

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import yfinance as yf
from sklearn.linear_model import LinearRegression


st.set_page_config(page_title="Borsa Tahmin", page_icon="📈", layout="wide")

st.title("📈 Borsa Tahmin Uygulaması")
st.markdown(
    "Basit bir örnek: kapanış fiyatlarından doğrusal regresyon ile tahmin üretir."
)

with st.sidebar:
    st.header("Ayarlar")
    ticker = st.text_input("Hisse Kodu (örn: THYAO.IS, GARAN.IS)", "THYAO.IS")
    days = st.slider("Tahmin Gün Sayısı", min_value=7, max_value=90, value=30)
    lookback_days = st.slider(
        "Eğitim İçin Geriye Dönük Gün", min_value=90, max_value=1000, value=365
    )

end_date = dt.date.today()
start_date = end_date - dt.timedelta(days=lookback_days)

@st.cache_data(show_spinner=False)
def load_data(symbol: str, start: dt.date, end: dt.date) -> pd.DataFrame:
    data = yf.download(symbol, start=start, end=end, progress=False)
    return data


data = load_data(ticker, start_date, end_date)

if data.empty:
    st.error("Seçilen sembol için veri bulunamadı. Lütfen başka bir kod deneyin.")
    st.stop()

data = data.reset_index()
data = data[["Date", "Close"]].dropna()
data["DayIndex"] = np.arange(len(data))

X = data[["DayIndex"]]
y = data["Close"]

model = LinearRegression()
model.fit(X, y)

future_indexes = np.arange(len(data), len(data) + days)
future_dates = [data["Date"].iloc[-1] + dt.timedelta(days=i + 1) for i in range(days)]
future_prices = model.predict(future_indexes.reshape(-1, 1))

forecast = pd.DataFrame(
    {
        "Date": future_dates,
        "Forecast": future_prices,
    }
)

col1, col2 = st.columns([2, 1])

with col1:
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=data["Date"],
            y=data["Close"],
            mode="lines",
            name="Kapanış",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=forecast["Date"],
            y=forecast["Forecast"],
            mode="lines",
            name="Tahmin",
        )
    )
    fig.update_layout(
        title=f"{ticker} Kapanış ve Tahmin",
        xaxis_title="Tarih",
        yaxis_title="Fiyat",
        height=500,
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Son 10 Gün")
    st.dataframe(data.tail(10), use_container_width=True)
    st.subheader("Tahmin Özeti")
    st.metric(
        label="Son Kapanış",
        value=f"{data['Close'].iloc[-1]:.2f}",
    )
    st.metric(
        label=f"{days} Gün Sonrası Tahmin",
        value=f"{forecast['Forecast'].iloc[-1]:.2f}",
    )

st.caption(
    "Bu uygulama yalnızca demo amaçlıdır; finansal tavsiye değildir."
)
