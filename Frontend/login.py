import streamlit as st
import requests 
user_name = st.text_input(label="User name of the User",placeholder="Enter the Username")
password = st.text_input(label="Password", placeholder="Enter your Password")
URL = "http://127.0.0.1:8000/get_data"
def login():
    try:
        response = requests.post(url=URL,json={"user_name":user_name,"password":password})
        response.raise_for_status()
        result = response.json()
        st.session_state["token"] = result["token"] 
        st.session_state["user"] = result["user"]
        
        
        
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} - {e.response.text}")
        st.error(f"Unable to Log in: {e.response.text}")
        
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        st.error("Could not connect to the server.")
  
            
    except Exception as e:
        print(f"An Error occured {e}")
    
st.button("Button",on_click=login)
        
        