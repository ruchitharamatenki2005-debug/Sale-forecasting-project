import streamlit as st
import pandas as pd
import requests
import plotly.express as pl

st.set_page_config(page_title="sales forecast",layout="wide")
st.title("Sales forecasting")

tab1,tab2,tab3=st.tabs(["Forecasting","Inventory","Sentiment_Analysis"])

with tab1:
    st.header("Future Forecastings")
    
    prdid=st.text_input("Enter the product ID: ",key="forecast_input")
    
    submit=st.button("Get the Forecasting")
    
    if submit:
        try:
            res=requests.get(f"http://127.0.0.1:8000/forecast/{prdid}")
            if res.status_code==200:
                df=pd.DataFrame(res.json())
                st.success("Data Loaded successfully and waiting for forecasting")
            
                grp=pl.line(df,x="ds",y="yhat",title="Next_30 Days Forecasting")
                st.plotly_chart(grp)
                st.dataframe(df)
            else:
                st.error(f"Error fetching forecast.Status code: {res.status_code}")
                st.text(res.text)
        except Exception as e:
            st.error(f"Error: {e}")
with tab2:
    st.header("Inventory Details ")

    prdid=st.text_input("Enter the product id",key="inventory_input")
    if(st.button("Give inventory Details")):
        try:
            res=requests.get(f"http://127.0.0.1:8000/inventory/{prdid}")
            if res.status_code==200:
                try:
                    response=res.json()
                    st.write(f"Product ID: {prdid}")  
                    st.write(f"Current Quantity :{response['current_quantity']}")
                    st.write(f"Daily Average:{response['daily_avg']}")
                    st.write(f"Reorder Requirement :{response['reorder_quantity']}")
                except Exception as e:
                    st.error("Error parsing response as JSON.")
                    st.text(f"Raw response:\n{res.text}")
            else:
                st.error(f"Inventory fetch failed. Status code: {res.status_code}")
                st.text(f"Raw response:\n{res.text}")
        except Exception as e:
            st.error(f"Request error: {e}")



with tab3:
    st.subheader("Sentiment Analysis")
    user_input = st.text_area("Enter stock-related feedback or news:")

    if st.button("Analyze", key="analyze_button"):
        if not user_input.strip():
            st.warning("Please enter some text to analyze.")
        else:
            try:
                
                res = requests.post("http://localhost:8000/analysis", json={"text": user_input})

                
                
                st.write("Status Code:", res.status_code)
                st.write("Raw Response:", res.text)

                res.raise_for_status()
                result = res.json()

                st.success(f"Sentiment: {result['sentiment']}")
                st.info(f"Feedback: {result['feedback']}")

            except requests.exceptions.HTTPError as http_err:
                st.error(f"HTTP error: {http_err}")
            except requests.exceptions.JSONDecodeError:
                st.error("Could not decode response as JSON.")
                st.text(f"Raw server response: {res.text}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")


