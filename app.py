import streamlit as st
from sympy import symbols, integrate, S, latex

x = symbols('x')

st.set_page_config(page_title="Lecție: Integrale definite", page_icon="📚", layout="centered")

st.title("📚 Lecție: Integrale definite")

# ----------------- Partea teoretică -----------------
st.header("Formule uzuale pentru integrale definite")
st.markdown("""
1. **Integrală putere:**  
\[
\int_a^b x^n \, dx = \frac{b^{n+1} - a^{n+1}}{n+1}, \quad n \neq -1
\]

2. **Integrală inversă:**  
\[
\int_a^b \frac{1}{x} \, dx = \ln|b| - \ln|a| = \ln\left|\frac{b}{a}\right|
\]

3. **Integrală exponențială:**  
\[
\int_a^b e^x \, dx = e^b - e^a
\]
""")

st.write("Aceste formule pot fi combinate pentru a calcula integrale mai complexe.")

# ----------------- Exemple vizuale -----------------
st.header("Exemple")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Exemplu 1")
    st.latex(r"\int_1^2 x^2 \, dx = \frac{2^3 - 1^3}{3} = \frac{7}{3}")

with col2:
    st.subheader("Exemplu 2")
    st.latex(r"\int_1^e \frac{1}{x} \, dx = \ln(e) - \ln(1) = 1 - 0 = 1")

st.subheader("Exemplu combinat")
st.latex(r"\int_1^2 (x^2 + e^x) \, dx = \int_1^2 x^2 dx + \int_1^2 e^x dx = \frac{7}{3} + (e^2 - e^1)")

# ----------------- Exerciții interactive -----------------
st.header("Exerciții practice")
st.write("Completează răspunsul numeric pentru următoarele integrale definite:")

# Exemplu 1
st.subheader("1. ∫₀¹ x² dx")
answer1 = st.number_input("Răspuns 1:", key="ex1")
if st.button("Verifică răspuns 1"):
    correct1 = (1**3 - 0**3)/3
    if abs(answer1 - correct1) < 1e-5:
        st.success("Corect!")
    else:
        st.error(f"Gresit. Răspuns corect: {correct1}")

# Exemplu 2
st.subheader("2. ∫₁^e 1/x dx")
answer2 = st.number_input("Răspuns 2:", key="ex2")
if st.button("Verifică răspuns 2"):
    correct2 = 1  # ln(e)-ln(1)=1
    if abs(answer2 - correct2) < 1e-5:
        st.success("Corect!")
    else:
        st.error(f"Gresit. Răspuns corect: {correct2}")

# Exemplu 3
st.subheader("3. ∫₀¹ (x² + e^x) dx")
answer3 = st.number_input("Răspuns 3:", key="ex3")
if st.button("Verifică răspuns 3"):
    correct3 = (1**3 - 0**3)/3 + (float(exp(1)) - float(exp(0)))
    if abs(answer3 - correct3) < 1e-5:
        st.success("Corect!")
    else:
        st.error(f"Gresit. Răspuns corect: {correct3:.5f}")
