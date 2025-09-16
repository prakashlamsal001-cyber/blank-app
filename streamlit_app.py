import streamlit as st
import datetime

flatmates = ["Prakash", "Biraj", "Shreyak", "Sandarva", "Aaditya"]

def get_schedule():
    today = datetime.date.today()
    weekday = today.weekday()
    month = today.month
    day = today.day
    year = today.year
    weekdays = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

    cook_schedule = {0:"Aaditya",1:"Shreyak",2:"Aaditya",3:"Shreyak",4:"Prakash",5:"Prakash",6:"Biraj"}
    clean_schedule = {1:"Sandarva",2:"Biraj",3:"Sandarva",4:"Sandarva",5:"Biraj",6:"Sandarva"}
    monday_cleaners = ["Prakash","Shreyak","Aaditya","Sandarva"]
    monday_cleaner = monday_cleaners[(month - 1) % 4]

    cook = cook_schedule[weekday]
    cleaner = monday_cleaner if weekday == 0 else clean_schedule[weekday]
    return weekdays[weekday], f"{month}/{day}/{year}", cook, cleaner

day_name, date_str, cook, cleaner = get_schedule()
st.title(" Cooking & Cleaning Schedule")
st.write(f"**Today is {day_name}, {date_str}**")
st.success(f"Cook: {cook}")
st.info(f"Dishes: {cleaner}")
