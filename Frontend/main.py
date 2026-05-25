import streamlit as st

if "token" not in st.session_state:
    st.session_state["token"] = None
login_page = st.Page(page="login.py",title="Login",icon="🔓")
create_account_page = st.Page(page="create_account.py",title="Create Account",icon="📝") 
app_page = st.Page(page="app.py",title="Welcome to Homepage",icon="😊")

if st.session_state["token"] is None:
    pg =st.navigation([login_page])
else:
    pg = st.navigation([app_page])

pg.run()