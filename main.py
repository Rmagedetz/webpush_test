import streamlit as st
from streamlit_push_notifications import send_push

st.title("Push-уведомления в браузере")

# Запрос разрешения у пользователя при первом посещении
if st.button("Включить уведомления"):
    st.write("Пожалуйста, разрешите уведомления в вашем браузере.")

if st.button("Отправить тестовый push"):
    send_push(
        title="Новое сообщение!",
        body="Это push-уведомление прямо из вашего приложения Streamlit."
    )
