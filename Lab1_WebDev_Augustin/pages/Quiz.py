import streamlit as st
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "..", "Images")


st.title("How Well Do You Know Roda?")
st.write("Answer these questions about me and find out how well you really know me!")

if "score" not in st.session_state:
    st.session_state.score = 0

score = 0

# Question 1 
st.image(os.path.join(IMAGES_DIR, "School.jpg"), width=300) # add a GT photo
q1 = st.radio("Where do I go to school?", 
              ["Havard", "Georgia Tech", "UGA", "Princeton"])
if q1 == "Georgia Tech":
    score += 1

# Question 2 
q2 = st.radio("What's my major?", 
              ["Computer Science", "Business Administration", "Mechanical Engineering","Physics"])
if q2 == "Business Administration":
    score += 1

# Question 3 
q3 = st.selectbox("What do I love?", 
                   ["The good things in life", "Dancing", "Money", "All the Above"])
if q3 == "All the Above":
    score += 1

# Question 4 
st.image(os.path.join(IMAGES_DIR, "BestFriend.jpg"), width=300) 
q4 = st.multiselect("Who is my best friend? (select all that could be true)", 
                     ["Roda", "Beyonce", "SZA", "Rod"])
if q4 == ["Beyonce"]:
    score += 1

# Question 5 
q5 = st.number_input("What year did I start at Georgia Tech?", min_value=2020, max_value=2030, step=1)
if q5 == 2025:  # change to your actual year
    score += 1

st.session_state.score = score


st.write("---")
st.subheader("Your Results")

st.progress(score / 5)  # NEW 
st.metric("Your Score", f"{score}/5")  # NEW 

st.image(os.path.join(IMAGES_DIR, "Reveal.jpg"), width=250)  

if score >= 4:
    st.success("You really know me! 🎉")
    st.balloons()  # NEW 
elif score >= 2:
    st.info("You know some things about me, but there's more to learn!")
else:
    st.warning("We need to hang out more — you barely know me! 😂") 
