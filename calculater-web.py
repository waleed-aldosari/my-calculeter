import streamlit as st

# --- إعدادات الواجهة ---
st.set_page_config(page_title="حاسبة الويب الذكية", page_icon="🔢")

st.title("🔢 My Smart Calculator")
st.write("### welcome in my calculater")

# --- قائمة الخيارات ---
choose = st.radio(
    "اختار العملية الحسابية:",
    ("1. addition", "2. subtraction", "3. multiply", "4. divide")
)

# --- إدخال الأرقام ---
# استخدمنا columns لجعل المظهر أجمل
col1, col2 = st.columns(2)

with col1:
    a = st.number_input("First number (الرقم الأول):", value=0.0)

with col2:
    b = st.number_input("Second number (الرقم الثاني):", value=0.0)

# --- منطق الحساب والعرض ---
st.markdown("---")  # خط فاصل

if st.button("احسب النتيجة"):
    if "1" in choose:
        result = a + b
        st.success(f"النتيجة (result): {a} + {b} = {result}")

    elif "2" in choose:
        result = a - b
        st.success(f"النتيجة (result): {a} - {b} = {result}")

    elif "3" in choose:
        result = a * b
        st.success(f"النتيجة (result): {a} * {b} = {result}")

    elif "4" in choose:
        if b != 0:
            result = a / b
            st.success(f"النتيجة (result): {a} / {b} = {result}")
        else:
            st.error("خطأ: لا يمكن القسمة على صفر!")

# زر الخروج الجمالي
st.divider()
if st.button("خروج"):
    st.balloons()
    st.write("Bye! 👋")