import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, date, time
st.title("Welcome to streamlit deployment")
st.header("Deployed by Harika")
st.subheader("Hi my name is Harika Welcome to Streamlit")
st.text("If you gonna give it you gotta take it back")
st.markdown("This is my **linkedin Account** : www.linkedin.com/in/harika-gadde-387a0a374.. here you can *connect* with me")
st.caption("Thank you fro connecting")


st.header("The below code the basic python code")
st.code("""
def hello_world():
        print("Hello world")
        return "Welcome to Streamlit"
""",language = "python")

st.header("The below code the basic sql code")
st.code("Select * from users where age > 18",language="SQL")


st.header("The below code the basic json code")
st.code({"Name":"Virat", "Team":"RCB"})

data = pd.DataFrame({
'Column_A':[10, 20, 30],
'Column_B':[1.5, 2.5, 3.5],
'Column_C': ['Alpha', 'Beta','Gamma'],
'Column_D':[True, False, True]
})


st.header("Basic Data Frame")
df = st.dataframe(data)
print(df)

st.header("Edited Data Frame")
edited_df = st.data_editor(data)
print(edited_df)

st.header("Static Table")
static_table = st.table(data)
print(static_table)

st.header("Creating Visualizations")
data = pd.DataFrame(np.random.randn(20,3), columns = ["A", "B", "C"])
df1 = st.dataframe(data)
print(df1)

st.header("Area chart")
st.area_chart(data)

st.header("Bar Chart")
st.bar_chart(data)

st.header("Line chart")
st.line_chart(data)

df2 = pd.DataFrame({"X":np.random.randn(100),
                    "Y":np.random.randn(100)})
df2 = st.dataframe(data)
print(df2)

st.header("Scatter chart")

st.scatter_chart(data)



# widgets
st.header("Button")
if st.button("Click ME"):
    st.write("Thank YOu")


st.header("Check BOx")
agree = st.checkbox("I agree to the terms and conditions")

if agree:
    st.write("THank you for agreeing")
else:
    st.write("Click on agree to move on")

st.header("radio")
genre = st.radio("what is your fav movie genre",
                 ["Horror", "Comedy","Action","THriller"])
st.write(f"My fav movie genre is {genre}")

st.header("Select Box")
Cricketer = st.multiselect("Who is fav Cricketer",["Virat","Shreyas","Hardik","KLRahul"])
st.write(f"My fav cricketer is {Cricketer}")

st.header("Select Slider")
review = st.select_slider("Movie RAting",["Worst","Good","BAd","Average"])
st.write(f"Movie Rating:{review}")

st.header("Slider")
height = st.slider("my height in cms",min_value = 0, max_value = 500)
st.write(f"height:{height}")

st.header("Text input")
name = st.text_input("What is your name")
st.write(f"My name is :{name}")

st.header("Text Area")
feedback = st.text_area("Write your feedback here : ")
st.write(f"My feedback is :{feedback}")

st.header("Number input")
age = st.number_input("What is your age",min_value = 0, max_value = 200)
st.write(f"My age is :{age}")

st.header("Date")
DOB = st.date_input("What is your Date of Birth", min_value = datetime(1990,1,1), max_value = datetime(2026,1,31))
st.write(f"my date of birth is : {DOB}")


