
import streamlit as st
import html

st.set_page_config(
    page_title="Smart CV Maker",
    page_icon="📄",
    layout="centered",
    initial_sidebar_state="collapsed"
)

if "page" not in st.session_state:
    st.session_state.page = "الرئيسية"

if "cv" not in st.session_state:
    st.session_state.cv = {}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Cairo', sans-serif;
}

html, body, [data-testid="stAppViewContainer"] {
    background: #0c0d20 !important;
    color: #ffffff !important;
}

[data-testid="stHeader"] {
    background: #11132b !important;
    border-bottom: 1px solid #00d8c2 !important;
    height: 68px !important;
}

[data-testid="stToolbar"] {
    background: #11132b !important;
}

/* زر القائمة التركواز */
[data-testid="stHeader"] button,
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="stSidebarCollapseButton"] {
    background: linear-gradient(135deg, #00a995, #00e5cc) !important;
    border: 2px solid #a6fff2 !important;
    border-radius: 12px !important;
    min-width: 56px !important;
    min-height: 52px !important;
    opacity: 1 !important;
    box-shadow: 0 0 16px rgba(0,229,204,.7) !important;
    position: relative !important;
}

/* إخفاء الأيقونة القديمة */
[data-testid="stHeader"] button svg,
[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="stSidebarCollapseButton"] svg {
    display: none !important;
}

/* إظهار ثلاث شحطات */
[data-testid="stHeader"] button::after,
[data-testid="stSidebarCollapsedControl"] button::after,
[data-testid="stSidebarCollapseButton"]::after {
    content: "☰" !important;
    color: #ffffff !important;
    font-size: 29px !important;
    font-weight: 900 !important;
    line-height: 1 !important;
    position: absolute !important;
    inset: 0 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    pointer-events: none !important;
}

.block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: white !important;
    text-align: right;
}

.hero {
    background: linear-gradient(135deg, #171632, #30205c, #164d63);
    border: 1px solid #7655b7;
    border-radius: 24px;
    padding: 35px 22px;
    text-align: center;
    margin-bottom: 22px;
    box-shadow: 0 10px 35px rgba(85,55,160,.22);
}

.hero h1 {
    text-align: center;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    text-align: center;
    color: #e1dafa !important;
    font-size: 16px;
}

.card {
    background: linear-gradient(145deg, #191a35, #222044);
    border: 1px solid #514078;
    border-radius: 18px;
    padding: 22px;
    margin: 12px 0;
}

.small-title {
    color: #61e6d5 !important;
    font-size: 19px;
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(135deg, #6935d4, #a15cf5) !important;
    color: white !important;
    border: 1px solid #c49aff !important;
    border-radius: 13px !important;
    min-height: 48px !important;
    font-weight: 700 !important;
    width: 100%;
}

.stDownloadButton > button {
    background: linear-gradient(135deg, #008f83, #00cbb4) !important;
    color: white !important;
    border: 1px solid #9afff2 !important;
    border-radius: 13px !important;
    min-height: 48px !important;
    width: 100%;
}

.stTextInput input,
.stTextArea textarea {
    background: #17182f !important;
    color: white !important;
    border: 1px solid #62518b !important;
    border-radius: 10px !important;
    text-align: right !important;
}

[data-testid="stSidebar"] {
    background: #14152c !important;
    border-left: 1px solid #49336f;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.cv-paper {
    background: #ffffff;
    color: #222222;
    border-radius: 14px;
    padding: 25px;
    margin-top: 15px;
    direction: rtl;
    text-align: right;
    overflow-wrap: anywhere;
}

.cv-paper h2 {
    color: #30205c !important;
    text-align: right;
    border-bottom: 2px solid #7655b7;
    padding-bottom: 10px;
}

.cv-paper h3 {
    color: #49336f !important;
    text-align: right;
    margin-top: 20px;
}

.cv-paper p {
    color: #333333 !important;
    text-align: right;
    line-height: 1.8;
}

@media (max-width: 600px) {
    .block-container {
        padding-left: 14px;
        padding-right: 14px;
        padding-top: 1.2rem;
    }

    .hero {
        padding: 25px 15px;
    }

    .hero h1 {
        font-size: 23px;
    }

    .hero p {
        font-size: 14px;
    }

    .card {
        padding: 17px;
    }

    [data-testid="stHeader"] button {
        min-width: 56px !important;
        min-height: 52px !important;
    }
}
</style>
""", unsafe_allow_html=True)


# القائمة الجانبية
with st.sidebar:
    st.markdown("## 📄 Smart CV Maker")
    st.markdown("---")

    pages = ["الرئيسية", "إنشاء السيرة الذاتية", "القوالب", "نصائح مهنية", "حول التطبيق"]

    selected = st.radio(
        "القائمة الرئيسية",
        pages,
        index=pages.index(st.session_state.page)
        if st.session_state.page in pages else 0
    )

    st.session_state.page = selected


# الصفحة الرئيسية
if st.session_state.page == "الرئيسية":

    st.markdown("""
    <div class="hero">
        <h1>📄 Smart CV Maker</h1>
        <p>أنشئ سيرتك الذاتية بطريقة سهلة ومنظمة</p>
        <p>ابدأ رحلتك المهنية وقدم خبراتك ومهاراتك بشكل احترافي</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div class="small-title">✨ اصنع سيرتك الذاتية الآن</div>
        <p>أدخل معلوماتك الشخصية والتعليمية وخبراتك ومهاراتك،
        وشاهد معاينة منظمة لسيرتك الذاتية.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("ابدأ الآن ←", use_container_width=True):
        st.session_state.page = "إنشاء السيرة الذاتية"
        st.rerun()

    st.markdown("""
    <div class="card">
        <div class="small-title">⭐ ماذا يقدم التطبيق؟</div>
        <p>📌 إدخال البيانات الشخصية والمهنية</p>
        <p>📌 تنظيم التعليم والخبرات والمهارات</p>
        <p>📌 معاينة السيرة الذاتية</p>
        <p>📌 تنزيل البيانات في ملف نصي</p>
    </div>
    """, unsafe_allow_html=True)


# إنشاء السيرة الذاتية
elif st.session_state.page == "إنشاء السيرة الذاتية":

    st.title("📝 إنشاء السيرة الذاتية")
    st.write("أدخل بياناتك في الحقول التالية:")

    with st.form("cv_form"):

        name = st.text_input("الاسم الكامل")
        job = st.text_input("المسمى الوظيفي")
        email = st.text_input("البريد الإلكتروني")
        phone = st.text_input("رقم الهاتف")
        location = st.text_input("مكان الإقامة")
        about = st.text_area("نبذة شخصية")
        education = st.text_area("المؤهل العلمي والتعليم")
        experience = st.text_area("الخبرات العملية")
        skills = st.text_area("المهارات")
        languages = st.text_input("اللغات")

        submitted = st.form_submit_button(
            "حفظ وإنشاء السيرة الذاتية",
            use_container_width=True
        )

    if submitted:
        st.session_state.cv = {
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

        st.success("تم حفظ البيانات بنجاح!")

    cv = st.session_state.cv

    if cv:
        st.markdown("---")
        st.subheader("👀 معاينة السيرة الذاتية")

        safe = {key: html.escape(str(value)) for key, value in cv.items()}

        st.markdown(f"""
        <div class="cv-paper">
            <h2>{safe.get("name", "")}</h2>
            <h3>{safe.get("job", "")}</h3>
            <p>البريد الإلكتروني: {safe.get("email", "")}</p>
            <p>الهاتف: {safe.get("phone", "")}</p>
            <p>مكان الإقامة: {safe.get("location", "")}</p>
            <h3>نبذة شخصية</h3>
            <p>{safe.get("about", "").replace(chr(10), "<br>")}</p>
            <h3>التعليم</h3>
            <p>{safe.get("education", "").replace(chr(10), "<br>")}</p>
            <h3>الخبرات العملية</h3>
            <p>{safe.get("experience", "").replace(chr(10), "<br>")}</p>
            <h3>المهارات</h3>
            <p>{safe.get("skills", "").replace(chr(10), "<br>")}</p>
            <h3>اللغات</h3>
            <p>{safe.get("languages", "")}</p>
        </div>
        """, unsafe_allow_html=True)

        cv_text = f"""
السيرة الذاتية

الاسم: {cv.get('name', '')}
المسمى الوظيفي: {cv.get('job', '')}
البريد الإلكتروني: {cv.get('email', '')}
الهاتف: {cv.get('phone', '')}
مكان الإقامة: {cv.get('location', '')}

نبذة شخصية:
{cv.get('about', '')}

التعليم:
{cv.get('education', '')}

الخبرات العملية:
{cv.get('experience', '')}

المهارات:
{cv.get('skills', '')}

اللغات:
{cv.get('languages', '')}
"""

        st.download_button(
            "⬇️ تنزيل السيرة الذاتية",
            data=cv_text,
            file_name="my_cv.txt",
            mime="text/plain",
            use_container_width=True
        )


# القوالب
elif st.session_state.page == "القوالب":

    st.title("🎨 قوالب السيرة الذاتية")

    st.markdown("""
    <div class="card">
        <div class="small-title">القالب الاحترافي</div>
        <p>تنسيق منظم مناسب للوظائف الإدارية والمهنية.</p>
    </div>

    <div class="card">
        <div class="small-title">القالب البسيط</div>
        <p>تصميم واضح يركز على المعلومات الأساسية.</p>
    </div>

    <div class="card">
        <div class="small-title">قالب حديث</div>
        <p>تنظيم عصري للمعلومات والمهارات والخبرات.</p>
    </div>
    """, unsafe_allow_html=True)


# النصائح المهنية
elif st.session_state.page == "نصائح مهنية":

    st.title("💡 نصائح مهنية")

    tips = [
        "استخدم بريداً إلكترونياً مناسباً للتواصل المهني.",
        "اكتب نبذة شخصية قصيرة وواضحة.",
        "اذكر مهاراتك المرتبطة بالوظيفة التي تتقدم إليها.",
        "رتب مؤهلاتك وخبراتك بطريقة منظمة.",
        "راجع السيرة الذاتية قبل إرسالها.",
        "احرص على أن تكون معلومات التواصل صحيحة."
    ]

    for i, tip in enumerate(tips, 1):
        st.markdown(f"""
        <div class="card">
            <div class="small-title">النصيحة {i}</div>
            <p>{tip}</p>
        </div>
        """, unsafe_allow_html=True)


# حول التطبيق
elif st.session_state.page == "حول التطبيق":

    st.title("ℹ️ حول التطبيق")

    st.markdown("""
    <div class="hero">
        <h1>Smart CV Maker</h1>
        <p>منصة تساعد المستخدم على إعداد وتنظيم سيرته الذاتية بسهولة.</p>
    </div>

    <div class="card">
        <div class="small-title">هدف التطبيق</div>
        <p>تسهيل عملية إعداد السيرة الذاتية من خلال واجهة بسيطة
        تتيح إدخال المعلومات ومعاينتها وتنزيلها.</p>
    </div>

    <div class="card">
        <div class="small-title">الفئة المستهدفة</div>
        <p>الطلاب والخريجون والباحثون عن فرص عمل.</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Smart CV Maker")
