import streamlit as st

st.title("はじめてのStreamlitアプリ")
st.write("こんにちは！これはStreamlit Community Cloudにデプロイされたアプリです。")

name = st.text_input("あなたの名前を入力してください")
if name:
    st.write(f"ようこそ、{name} さん！")
