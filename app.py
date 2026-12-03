import streamlit as st
st.title("divídelo")
st.write("divide los gastos que tengais del viaje")

st.header("Gastos da saída")
alojamiento = st.number_input("alojamiento(€)", min_value=0.0)
comida = st.number_input("Comida (€)", min_value=0.0)
transporte = st.number_input("Transporte (€)", min_value=0.0)
outros = st.number_input("Outros gastos (€)", min_value=0.0)
persoas = st.slider("Número de persoas", 2, 30, 4)
nombres = st.text_input("Nombres de las personas (separados por comas)")

total = comida + transporte + outros + alojamiento
importe = total / persoas

st.divider()
st.header("Resultados")
st.metric("Gasto total", f"{total:.2f} €")
st.metric("Por persoa", f"{importe:.2f} €")

st.subheader("Distribución dos gastos")
gastos = {
    "Categoría": ["Comida", "Transporte", "Outros", "alojamiento"],
    "Importe": [comida, transporte, outros, alojamiento]
}
st.bar_chart(gastos, x="Categoría", y="Importe",
             color="Categoría")
