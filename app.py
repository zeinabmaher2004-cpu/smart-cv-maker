
import streamlit as st

st.set_page_config(
    page_title="Smart CV Maker",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
    direction: rtl;
}

.stApp {
    background: #0c0d20;
    color: white;
}

section[data-testid="stSidebar"] {
    background: #17172f;
    border-left: 1px solid #39305e;
}

h1, h2, h3, p, label {
    color: white !important;
}

.hero {
    background: linear-gradient(120deg, #21134b, #17172f, #32156d);
    border: 1px solid #6040a5;
    border-radius: 24px;
    padding: 35px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
}

.hero span {
    color: #b58aff;
}

.panel {
    background: #1b1b38;
    border: 1px solid #40336b;
    border-radius: 20px;
    padding: 22px;
    margin-bottom: 18px;
}

.feature {
    background: #20203e;
    border: 1px solid #40336b;
    border-radius: 17px;
    padding: 18px;
    text-align: center;
    min-height: 125px;
}

.cv {
    background: #ffffff;
    color: #202039;
    border-radius: 12px;
    padding: 28px;
    min-height: 550px;
    direction: rtl;
}

.cv h2, .cv h3, .cv p, .cv li {
    color: #202039 !important;
}

.cv h2 {
    color: #6037b4 !important;
    border-bottom: 2px solid #8d65d8;
    padding-bottom: 10px;
}

.cv h3 {
    color: #6037b4 !important;
    font-size: 18px;
    margin-top: 22px;
}

.stButton > button {
    background: linear-gradient(90deg, #6935d4, #a15cf5);
    color: white;
    border: none;
    border-radius: 30px;
    font-weight: bold;
    padding: 12px 25px;
    width: 100%;
}

.stTextInput input, .stTextArea textarea {
    background: #17172f;
    color: white;
    border: 1px solid #59418b;
    border-radius: 12px;
}

.stSelectbox div[data-baseweb="select"] {
    background: #20203e;
    border-radius: 10px;
}

div[data-testid="stForm"] {
    background: #1b1b38;
    border: 1px solid #40336b;
    padding: 20px;
    border-radius: 18px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 📄 Smart CV Maker")
    st.caption("منشئ السيرة الذاتية الذكي")
    st.divider()
    page = st.radio(
        "القائمة الرئيسية",
        ["🏠 الرئيسية", "✍️ إنشاء سيرة ذاتية", "🎨 قوالب التصميم", "💡 نصائح مهنية", "ℹ️ حول التطبيق"]
    )
    st.divider()
    st.markdown("💜 خطوة ذكية نحو مستقبل أفضل")

st.markdown("""
<div class="hero">
    <h1>أنشئ سيرتك الذاتية <span>بذكاء وسهولة</span></h1>
    <p>أنشئ سيرة ذاتية احترافية ومنظمة تساعدك على عرض مهاراتك وخبراتك.</p>
</div>
""", unsafe_allow_html=True)

if page == "🏠 الرئيسية":
    st.markdown("### ✨ اكتشف تجربة إنشاء السيرة الذاتية")
    a, b, c, d = st.columns(4)
    features = [
        ("🚀", "إنشاء سريع", "خطوات بسيطة"),
        ("🎨", "تصاميم احترافية", "قوالب أنيقة"),
        ("🤖", "مساعدة ذكية", "تحسين المحتوى"),
        ("📄", "معاينة مباشرة", "شاهد سيرتك")
    ]
    for col, item in zip([a, b, c, d], features):
        with col:
            st.markdown(
                f'<div class="feature"><h2>{item[0]}</h2><b>{item[1]}</b><p>{item[2]}</p></div>',
                unsafe_allow_html=True
            )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="panel">
        <h2>✨ ابدأ بإنشاء سيرتك الذاتية</h2>
        <p>أدخل معلوماتك الأساسية، ثم انتقل إلى نموذج إنشاء السيرة الذاتية.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("✨ ابدأ الآن"):
        st.session_state["page"] = "✍️ إنشاء سيرة ذاتية"
        st.rerun()

elif page == "✍️ إنشاء سيرة ذاتية" or st.session_state.get("page") == "✍️ إنشاء سيرة ذاتية":
    st.markdown("## ✨ إنشاء سيرة ذاتية جديدة")
    st.write("أدخل معلوماتك حتى تظهر في معاينة سيرتك الذاتية.")

    with st.form("cv_form"):
        name = st.text_input("الاسم الكامل")
        job = st.text_input("المسمى الوظيفي أو المجال المهني")
        email = st.text_input("البريد الإلكتروني")
        phone = st.text_input("رقم الهاتف")
        location = st.text_input("مكان الإقامة")
        about = st.text_area("نبذة شخصية", height=100)
        education = st.text_area("المؤهل العلمي والتعليم", height=100)
        experience = st.text_area("الخبرات العملية", height=100)
        skills = st.text_area("المهارات (افصل بينها بفواصل)")
        languages = st.text_input("اللغات")
        submitted = st.form_submit_button("✨ إنشاء معاينة السيرة الذاتية")

    if submitted:
        st.session_state["cv"] = {
            "name": name,
            "job": job,
            "email": email,
            "phone": phone,
            "location": location,
            "about": about,
            "education": education,
            "experience": experience,
            "skills": skills,
            "languages": languages
        }

    cv = st.session_state.get("cv")

    if cv:
        st.markdown("### 📄 معاينة سيرتك الذاتية")
        st.markdown(f"""
        <div class="cv">
            <h1 style="color:#6037b4">{cv['name'] or 'اسمك الكامل'}</h1>
            <h3>{cv['job'] or 'المجال المهني'}</h3>
            <p>✉️ {cv['email']} &nbsp; | &nbsp; ☎️ {cv['phone']}</p>
            <p>📍 {cv['location']}</p>
            <hr>
            <h3>نبذة شخصية</h3>
            <p>{cv['about'] or 'أضف نبذة تعريفية عن نفسك.'}</p>
            <h3>التعليم</h3>
            <p>{cv['education'] or 'المؤهل العلمي'}</p>
            <h3>الخبرات العملية</h3>
            <p>{cv['experience'] or 'الخبرات العملية'}</p>
            <h3>المهارات</h3>
            <p>{cv['skills'] or 'المهارات الشخصية والمهنية'}</p>
            <h3>اللغات</h3>
            <p>{cv['languages'] or 'اللغات'}</p>
        </div>
        """, unsafe_allow_html=True)

        st.download_button(
            "📥 تنزيل بيانات السيرة الذاتية",
            data="\n".join([f"{k}: {v}" for k, v in cv.items()]),
            file_name="my_cv.txt",
            mime="text/plain"
        )

elif page == "🎨 قوالب التصميم":
    st.markdown("## 🎨 قوالب السيرة الذاتية")
    st.info("سيتم إضافة مجموعة من القوالب الاحترافية في هذه الصفحة.")

elif page == "💡 نصائح مهنية":
    st.markdown("## 💡 نصائح لإنشاء سيرة ذاتية قوية")
    tips = [
        "استخدم معلومات واضحة وصحيحة.",
        "اكتب مهاراتك المرتبطة بالوظيفة.",
        "اجعل النبذة الشخصية مختصرة ومباشرة.",
        "رتب المؤهلات والخبرات بطريقة منظمة.",
        "راجع السيرة الذاتية قبل إرسالها."
    ]
    for tip in tips:
        st.markdown(f"💜 {tip}")

elif page == "ℹ️ حول التطبيق":
    st.markdown("""
    <div class="panel">
        <h2>Smart CV Maker</h2>
        <p>تطبيق يهدف إلى مساعدة المستخدمين في إنشاء سير ذاتية منظمة واحترافية بسهولة.</p>
        <p>يعتمد المشروع على توظيف التقنيات الحديثة لتسهيل إعداد السيرة الذاتية وتحسين تجربة المستخدم.</p>
    </div>
    """, unsafe_allow_html=True)
