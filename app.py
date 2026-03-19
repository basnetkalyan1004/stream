import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


user_file = st.file_uploader("Upload your csv file", type="csv")

if user_file:
    df = pd.read_csv(user_file)
    data_columns = df.columns
    col_1, col_2 = st.columns(2)
    user_x_axis = col_1.selectbox("Choose Field for x-axis", data_columns, key="x_axis")
    user_y_axis = col_2.selectbox("Choose Field for x-axis", data_columns, key="y_axis")

    fig, ax = plt.subplots()
    sns.scatterplot(data=df, x=user_x_axis, y=user_y_axis, ax=ax)
    ax.set_title("Age vs Annual Income")
    st.pyplot(fig)