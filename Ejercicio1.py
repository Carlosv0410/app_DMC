import streamlit as st

numero = st.number_input("Ingrese un valor", value =1)

tab1, tab2, tab3 = st.tabs(["Elevar al cuadrado", "Tabla de multiplicar", "Millas a Km"])


def cuadrado(numero):
   return numero ** 2

with tab1:
    st.write(cuadrado(numero))

def tabla_multiplicar(numero):

    for i in range(1, 11):
        st.write(f"{numero} x {i} = {numero * i}")

with tab2:
    tabla_multiplicar(numero)

def millas_a_kilometros(millas=1):
    """
    Convierte millas a kilómetros. 1 milla = 1.60934 kilómetros.
    """

    return millas * 1.60934

with tab3:
    st.write("Millas a Kilómetros", millas_a_kilometros(numero))