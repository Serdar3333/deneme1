# Borsa Tahmin Uygulaması

Bu proje, kapanış fiyatlarını kullanarak basit bir doğrusal regresyon tahmini yapan
Streamlit tabanlı bir demo uygulamasıdır.

## Kurulum

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Çalıştırma

```bash
streamlit run app.py
```

## Notlar

- Veri kaynağı: Yahoo Finance (yfinance)
- Çıktılar yalnızca eğitim amaçlıdır; finansal tavsiye değildir.
