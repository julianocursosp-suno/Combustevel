import streamlit as st
st.title('Calculadora YelloMello Pro max de combustível')
st.subheader('Gasosa Vs Etanol')
gasolina = st.number_input ('Digite o valor da Gasolina',min_value= 0.0)
etanol = st.number_input ('Digite o valor da Etanol',min_value= 0.0)


if gasolina >0:
    resultado = etanol/gasolina
    if resultado <0.70:
        msg = 'Bota etanol nesse carro véi'
    else:
        msg = 'Bota gasosa nesse carro véi'
else:
    st.warning("Digite um valor acima de 0")

if st.button('Calcular de maneira YelloMello Pro Max'):
    st.info(msg)