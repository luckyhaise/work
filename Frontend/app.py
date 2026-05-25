
import streamlit as st
import requests

# 1. Ensure this URL matches your actual backend route (e.g., "/input" or "/transcribe")
URL_transcribe = "http://127.0.0.1:8000/transcribe"

# 2. FIX: Removed invalid 'max_upload_size' parameter
file = st.file_uploader(label="Upload your audio recording")

# 3. Retrieve the token from global state
auth_token = st.session_state.get("token")

# 4. FIX: Use a standard conditional block instead of 'on_click'
if file and st.button(label="Submit"):
    if not auth_token:
        st.error("Authentication token missing! Please log in again.")
    else:
        try:
            # 5. FIX: Convert the uploaded file into a valid multipart payload tuple
            files = {
                "audio": (file.name, file.getvalue(), file.type)
            }
            
            headers = {
                "Authorization": f"Bearer {auth_token}"
            }
            
            # Show a clean loading spinner while the backend processes the audio
            with st.spinner("Uploading and processing your audio..."):
                response = requests.post(url=URL_transcribe, headers=headers, files=files)
                response.raise_for_status()
                
                st.success("File processed successfully!")
                
                # Display the response text cleanly
                st.text_area("Transcription & Summary Result", value=response.text, height=300)
                
        except requests.exceptions.HTTPError as e:
            # Safely capture status codes even if e.response is None
            status_code = e.response.status_code if e.response else "Unknown"
            error_text = e.response.text if e.response else str(e)
            st.error(f"Backend Error ({status_code}): {error_text}")
            
        except requests.exceptions.RequestException:
            st.error("Network Error: Could not connect to the backend server.")
                
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")
