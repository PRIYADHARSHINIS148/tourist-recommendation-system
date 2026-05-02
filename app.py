import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="TravelGo", layout="wide")

# Session database
if "users" not in st.session_state:
    st.session_state.users = {"admin":"123"}

if "page" not in st.session_state:
    st.session_state.page="login"

# UI STYLE
st.markdown("""
<style>

.stApp{
background: linear-gradient(to right,#ff7e5f,#feb47b);
}

.title{
text-align:center;
font-size:40px;
color:white;
font-weight:bold;
}

.card{
background:white;
padding:15px;
border-radius:15px;
box-shadow:0px 5px 15px rgba(0,0,0,0.3);
margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# LOGIN
def login():

    st.markdown('<p class="title">🌍 TravelGo Login</p>', unsafe_allow_html=True)

    user=st.text_input("Username")
    pwd=st.text_input("Password", type="password")

    if st.button("Login"):

        if user in st.session_state.users and st.session_state.users[user]==pwd:

            st.session_state.page="home"
            st.rerun()

        else:
            st.error("Invalid Login")

    if st.button("Signup"):
        st.session_state.page="signup"
        st.rerun()


# SIGNUP
def signup():

    st.markdown('<p class="title">📝 Create Account</p>', unsafe_allow_html=True)

    new_user=st.text_input("New Username")
    new_pwd=st.text_input("New Password", type="password")

    if st.button("Create Account"):

        st.session_state.users[new_user]=new_pwd
        st.success("Account Created")

    if st.button("Back to Login"):
        st.session_state.page="login"
        st.rerun()


# HOME PAGE
def home():

    st.markdown('<p class="title">✈ Tourist Place Recommendation</p>', unsafe_allow_html=True)

    data={
    "Place":["Ooty","Goa","Jaipur","Madurai","Manali","Munnar","Darjeeling","Andaman"],
    "Location":["Tamil Nadu","Goa","Rajasthan","Tamil Nadu","Himachal","Kerala","West Bengal","Andaman"],
    "Type":["Hill","Beach","Historical","Temple","Hill","Hill","Hill","Beach"],
    "Budget":["Medium","High","Medium","Low","Medium","Medium","Medium","High"],
    "Rating":[4.5,4.7,4.6,4.4,4.7,4.6,4.6,4.8],
    "latitude":[11.41,15.29,26.91,9.92,32.23,10.08,27.03,11.74],
    "longitude":[76.69,74.12,75.78,78.11,77.18,77.05,88.26,92.65],
    "Image":[
    "https://upload.wikimedia.org/wikipedia/commons/3/3a/Ooty_Town.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/9/95/Goa_Beach.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/9/9f/Hawa_Mahal.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/1/10/Meenakshi_Temple.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/e/e0/Manali_view.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/0/0c/Munnar_hill_station.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/2/2d/Darjeeling.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/f/fc/Havelock_island.jpg"
    ]
    }

    df=pd.DataFrame(data)

    st.sidebar.header("Travel Preferences")

    place_type=st.sidebar.selectbox(
    "Place Type",
    ["Hill","Beach","Temple","Historical"]
    )

    budget=st.sidebar.selectbox(
    "Budget",
    ["Low","Medium","High"]
    )

    if st.sidebar.button("Recommend"):

        result=df[(df["Type"]==place_type) & (df["Budget"]==budget)]

        st.subheader("Recommended Places")

        if len(result)==0:
            st.warning("No places found")

        for i,row in result.iterrows():

            st.markdown('<div class="card">', unsafe_allow_html=True)

            col1,col2=st.columns([1,2])

            with col1:
                st.image(row["Image"], width=250)

            with col2:
                st.write("###",row["Place"])
                st.write("📍 Location:",row["Location"])
                st.write("⭐ Rating:",row["Rating"])

            st.markdown('</div>', unsafe_allow_html=True)

    st.subheader("🗺 Tourist Map")

    st.map(df[["latitude","longitude"]])

    # Popularity chart
    st.subheader("📊 Tourist Rating Chart")

    fig,ax=plt.subplots()

    ax.bar(df["Place"],df["Rating"])

    ax.set_ylabel("Rating")
    ax.set_title("Tourist Place Popularity")

    st.pyplot(fig)

    if st.button("Logout"):
        st.session_state.page="login"
        st.rerun()


# PAGE CONTROL
if st.session_state.page=="login":
    login()

elif st.session_state.page=="signup":
    signup()

elif st.session_state.page=="home":
    home()