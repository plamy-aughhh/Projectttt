import streamlit as st
import pandas as pd
st.title("📊 Любими неща – класна анкета")
if "colors" not in st.session_state:
st.session_state.colors = {

  "Червен": 0,

  "Син": 0,

  "Зелен": 0,

  "Жълт": 0

}
color = st.selectbox("Любим цвят:", list(st.session_state.colors.keys()))
list(...keys()) взима всички имена от речника
if st.button("Запази избора"):
  st.session_state.colors[color] += 1
  colors_df = pd.DataFrame.from_dict(

  st.session_state.colors,

  orient="index",

  columns=["Брой"]

)
  st.bar_chart(colors_df)
