import streamlit as st
import requests
user_name = st.text_input(label="User name of the user")
name = st.text_input(label="Name of the user")
email = st.text_input("Email of the User")
password = st.text_input("Password of the User")
password2 = st.text_input(label="Re-enter your password") 
URL = "http://127.0.0.1:8000/add_user"

def create_account():
    if password != password2:
        raise st.error("Passwords do not match")
    
    try:
        response = requests.post(url=URL,json={
            "user_name" :user_name,
            "name": name,
            "email": email,
            "password": password
            
        })
        response.raise_for_status()
        
        st.success("Sucessfully Made your account")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} - {e.response.text}")
        st.error(f"Account creation failed: {e.response.text}")
        
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        st.error("Could not connect to the server.")
  
            
    except Exception as e:
        print(f"An Error occured {e}")
    
          












sumbit = st.button("Submit",on_click=create_account)

