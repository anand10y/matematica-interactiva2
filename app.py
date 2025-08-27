import streamlit as st
from sympy import symbols, integrate, S, exp

x = symbols('x')

st.set_page_config(page_title="Lecție: Integrale definite", page_icon="📚", layout="centered")

st.title("📚 Lecție: Integrale definite")

# ----------------- Partea teoretică -----------------
st.header("Formule uzuale pentru integrale definite")

st.subheader("1. Integrală putere")
st.latex(r"\int_a^b x^n \, dx = \frac{b^{n+1} - a^{n+1}}{n+1}, \quad n \neq -1")

st.subheader("2. Integrală inversă")
st.latex(r"\int_a^b \frac{1}{x} \, dx = \ln|b| - \ln|a| = \ln\left|\frac{b}{a}\right|")

st.subheader("3. Integrală exponențială")
st.latex(r"\int_a^b e^x \, dx = e^b - e^a")

st.write("Aceste formule pot fi combinate pentru a calcula integrale mai complexe.")

# ----------------- Exemple interactive -----------------
st.header("Exemple editabile")

# Exemplu 1
st.subheader("1. ∫₁² x² dx")
user_ex1 = st.text_input("Răspuns 1:", key="ex1", value="0")
if st.button("Verifică răspuns 1", key="btn1"):
    correct1 = (2**3 - 1**3)/3
    try:
        val1 = float(eval(user_ex1))
        if abs(val1 - correct1) < 1e-5:
            st.success("Corect!")
        else:
            st.error(f"Gresit. Răspuns corect: {correct1}")
    except:
        st.error("Format invalid. Scrie un număr sau o fracție (ex: 7/3).")

# Exemplu 2
st.subheader("2. ∫₁^e 1/x dx")
user_ex2 = st.text_input("Răspuns 2:", key="ex2", value="0")
if st.button("Verifică răspuns 2", key="btn2"):
    correct2 = 1
    try:
        val2 = float(eval(user_ex2))
        if abs(val2 - correct2) < 1e-5:
            st.success("Corect!")
        else:
            st.error(f"Gresit. Răspuns corect: {correct2}")
    except:
        st.error("Format invalid. Scrie un număr sau o fracție (ex: 1).")

# Exemplu 3
st.subheader("3. ∫₁² (x² + e^x) dx")
user_ex3 = st.text_input("Răspuns 3:", key="ex3", value="0")
if st.button("Verifică răspuns 3", key="btn3"):
    correct3 = (2**3 - 1**3)/3 + (float(exp(2)) - float(exp(1)))
    try:
        val3 = float(eval(user_ex3.replace("exp","**0+exp")))
        if abs(val3 - correct3) < 1e-5:
            st.success("Corect!")
        else:
            st.error(f"Gresit. Răspuns corect: {correct3:.5f}")
    except:
        st.error("Format invalid. Folosește 'exp(1)' pentru e^1, 'exp(2)' pentru e^2, sau număr/fracție.")
