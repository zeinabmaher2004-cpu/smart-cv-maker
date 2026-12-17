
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
    st.session_state.cv = None


def safe(value):
    return html.escape(str(value or "")).replace("\n", "<br>")


def navigate(page):
    st.session_state.page = page
    st.rerun()


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

/* الخلفية العامة */
.stApp {
    background: #0c0d20;
    color: white;
}

html, body {
    font-family: 'Cairo', sans-serif;
}

/* الشريط العلوي */
header[data-testid="stHeader"] {
    background: #11112a !important;
    border-bottom: 1px solid #49336f !important;
    height: 60px !important;
}

[data-testid="stToolbar"] {
    background: #11112a !important;
    color: white !important;
}

[data-testid="stHeader"] button,
[data-testid="stToolbar"] button {
    color: white !important;
    opacity: 1 !important;
}

[data-testid="stHeader"] svg,
[data-testid="stToolbar"] svg {
    color: white !important;
    fill: white !important;
    stroke: white !important;
    opacity: 1 !important;
}

/* زر القائمة */
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="stSidebarCollapseButton"] {
    background: linear-gradient(135deg,#6935d4,#a15cf5) !important;
    border: 2px solid #c49aff !important;
    border-radius: 10px !important;
    opacity: 1 !important;
    min-width: 42px !important;
    min-height: 42px !important;
}

[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="stSidebarCollapseButton"] svg {
    color: white !important;
    fill: white !important;
    stroke: white !important;
    opacity: 1 !important;
}

/* مساحة المحتوى */
.block-container {
    max-width: 850px !important;
    width: 100% !important;
    padding: 1.5rem 1rem 4rem !important;
}

.stApp, .stApp p, .stApp h1, .stApp h2,
.stApp h3, .stApp label, .stApp button,
.stApp input, .stApp textarea {
    font-family: 'Cairo', sans-serif !important;
}

/* الواجهة الرئيسية */
.hero {
    background: linear-gradient(135deg,#25134e,#15152d,#3a1970);
    border: 1px solid #6844a8;
    border-radius: 22px;
    padding: 30px 18px;
    text-align: center;
    margin-bottom: 25px;
    width: 100%;
}

.hero h1 {
    font-size: 32px;
    font-weight: 800;
    line-height: 1.7;
    color: white;
}

.hero p {
    font-size: 16px;
    line-height: 1.9;
    color: white;
}

.purple {
    color: #c49aff;
}

/* البطاقات */
.panel {
    background: #1b1b38;
    border: 1px solid #42356c;
    border-radius: 18px;
    padding: 18px;
    margin: 15px 0;
    width: 100%;
    overflow-wrap: anywhere;
}

.feature {
    background: #20203e;
    border: 1px solid #40336b;
    border-radius: 18px;
    padding: 18px;
    margin: 12px 0;
    width: 100%;
    text-align: center;
}

.feature .emoji {
    font-size: 30px;
    margin-bottom: 8px;
}

.feature h3 {
    font-size: 19px;
    color: white;
    margin: 5px 0;
}

.feature p {
    color: #d8c9f5;
    margin: 0;
}

/* معاينة السيرة */
.cv {
    background: white;
    color: #202039;
    border-radius: 12px;
    padding: 22px;
    direction: rtl;
    text-align: right;
    overflow-wrap: anywhere;
    word-break: break-word;
}

.cv h1, .cv h3, .cv p {
    color: #202039 !important;
}

.cv h1, .cv h3 {
    color: #6037b4 !important;
}

.cv h3 {
    border-bottom: 1px solid #ddd;
    padding-bottom: 6px;
    margin-top: 20px;
}

/* الأزرار */
.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg,#6935d4,#a15cf5);
    color: white !important;
    border: none;
    border-radius: 14px;
    min-height: 48px;
    font-weight: bold;
    width: 100%;
    white-space: normal;
}

/* حقول الإدخال */
.stTextInput input,
.stTextArea textarea {
    background: #17172f !important;
    color: white !important;
    border: 1px solid #59418b !important;
    border-radius: 12px;
}

div[data-testid="stForm"] {
    background: #1b1b38;
    border: 1px solid #40336b;
    padding: 16px;
    border-radius: 18px;
}

/* القائمة الجانبية */
section[data-testid="stSidebar"] {
    background: #17172f;
}

section[data-testid="stSidebar"] * {
    color: white;
}

section[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(90deg,#6935d4,#a15cf5);
    color: white !important;
    border-radius: 14px;
}

/* الهاتف */
@media (max-width: 640px) {
    .block-container {
        max-width: 100% !important;
        padding: 1rem 0.75rem 3rem !important;
    }

    .hero {
        padding: 22px 12px;
        border-radius: 17px;
    }

    .hero h1 {
        font-size: 25px;
    }

    .hero p {
        font-size: 14px;
    }

    .panel, .feature {
        padding: 15px;
    }

    .cv {
        padding: 15px;
    }
}
</style>
""", unsafe_allow_html=True)


# القائمة الجانبية
with st.sidebar:
    st.markdown("## 📄 Smart CV Maker")
    st.caption("منشئ السيرة الذاتية الذكي")
    st.divider()

    if st.button("🏠 الرئيسية", key="nav_home"):
        navigate("الرئيسية")

    if st.button("✍️ إنشاء سيرة ذاتية", key="nav_create"):
        navigate("إنشاء")

    if st.button("🎨 قوالب التصميم", key="nav_templates"):
        navigate("القوالب")

    if st.button("💡 نصائح مهنية", key="nav_tips"):
        navigate("النصائح")

    if st.button("ℹ️ حول التطبيق", key="nav_about"):
        navigate("حول")

    st.divider()
    st.caption("💜 خطوة ذكية نحو مستقبل أفضل")


# الرئيسية
if st.session_state.page == "الرئيسية":

    st.markdown("""
    <div class="hero">
        <h1>
            أنشئ سيرتك الذاتية<br>
            <span class="purple">بذكاء وسهولة</span>
        </h1>
        <p>أنشئ سيرة ذاتية احترافية تساعدك على بدء رحلتك المهنية.</p>
        <div style="font-size:38px;">💼 ✨ 📄</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## ✨ مميزات التطبيق")

    features = [
        ("🚀", "إنشاء سريع", "خطوات بسيطة وسهلة"),
        ("🎨", "تصاميم احترافية", "قوالب أنيقة ومنظمة"),
        ("🤖", "مساعدة ذكية", "أدوات تساعدك على تحسين المحتوى"),
        ("📄", "معاينة مباشرة", "شاهد شكل سيرتك الذاتية")
    ]

    for emoji, title, description in features:
        st.markdown(f"""
        <div class="feature">
            <div class="emoji">{emoji}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel">
        <h3>✨ ابدأ بإنشاء سيرتك الذاتية</h3>
        <p>أدخل معلوماتك الشخصية والمهنية واحصل على معاينة منظمة.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("✨ ابدأ الآن", key="start_button"):
        navigate("إنشاء")


# إنشاء السيرة الذاتية
elif st.session_state.page == "إنشاء":

    st.title("✍️ إنشاء سيرتك الذاتية")
    st.write("أدخل معلوماتك الأساسية.")

    with st.form("cv_form"):

        name = st.text_input("الاسم الكامل")
        job = st.text_input("المسمى الوظيفي أو المجال")
        email = st.text_input("البريد الإلكتروني")
        phone = st.text_input("رقم الهاتف")
        location = st.text_input("مكان الإقامة")

        about = st.text_area("نبذة شخصية")
        education = st.text_area("التعليم والمؤهلات")
        experience = st.text_area("الخبرات العملية")
        skills = st.text_area("المهارات")
        languages = st.text_input("اللغات")

        submitted = st.form_submit_button("✨ إنشاء السيرة الذاتية")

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

    cv = st.session_state.cv

    if cv:
        st.markdown("### 📄 معاينة السيرة الذاتية")

        st.markdown(f"""
        <div class="cv">
            <h1>{safe(cv['name']) or 'الاسم الكامل'}</h1>
            <h3>{safe(cv['job']) or 'المجال المهني'}</h3>
            <p>✉️ {safe(cv['email'])}</p>
            <p>☎️ {safe(cv['phone'])}</p>
            <p>📍 {safe(cv['location'])}</p>
            <hr>
            <h3>نبذة شخصية</h3>
            <p>{safe(cv['about'])}</p>
            <h3>التعليم</h3>
            <p>{safe(cv['education'])}</p>
            <h3>الخبرات العملية</h3>
            <p>{safe(cv['experience'])}</p>
            <h3>المهارات</h3>
            <p>{safe(cv['skills'])}</p>
            <h3>اللغات</h3>
            <p>{safe(cv['languages'])}</p>
        </div>
        """, unsafe_allow_html=True)

        text_data = "\n".join(
            f"{key}: {value}" for key, value in cv.items()
        )

        st.download_button(
            "📥 تنزيل السيرة الذاتية",
            data=text_data,
            file_name="my_cv.txt",
            mime="text/plain"
        )

    if st.button("⬅️ العودة للرئيسية"):
        navigate("الرئيسية")


# القوالب
elif st.session_state.page == "القوالب":

    st.title("🎨 قوالب التصميم")

    st.markdown("""
    <div class="panel">
        <h3>📄 قالب احترافي بسيط</h3>
        <p>تصميم واضح ومنظم مناسب للسير الذاتية.</p>
    </div>
    <div class="panel">
        <h3>✨ قالب عصري</h3>
        <p>تنسيق حديث بألوان هادئة.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info("يمكنك حالياً استخدام نموذج إنشاء السيرة الذاتية.")

    if st.button("⬅️ العودة للرئيسية"):
        navigate("الرئيسية")


# النصائح
elif st.session_state.page == "النصائح":

    st.title("💡 نصائح مهنية")

    tips = [
        "استخدم اسماً واضحاً ومعلومات اتصال صحيحة.",
        "اكتب نبذة شخصية مختصرة.",
        "اذكر المهارات المرتبطة بالمجال الذي تستهدفه.",
        "رتب المؤهلات والخبرات بشكل واضح.",
        "راجع السيرة الذاتية قبل إرسالها."
    ]

    for tip in tips:
        st.markdown(
            f'<div class="panel">💜 {tip}</div>',
            unsafe_allow_html=True
        )

    if st.button("⬅️ العودة للرئيسية"):
        navigate("الرئيسية")


# حول التطبيق
elif st.session_state.page == "حول":

    st.title("ℹ️ حول التطبيق")

    st.markdown("""
    <div class="panel">
        <h2>Smart CV Maker</h2>
        <p>
        تطبيق يساعد المستخدمين على إعداد سير ذاتية منظمة
        من خلال واجهة بسيطة وسهلة الاستخدام.
        </p>
        <p>
        يهدف المشروع إلى تسهيل إعداد السيرة الذاتية
        وتحسين تجربة المستخدم.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("⬅️ العودة للرئيسية"):
        navigate("الرئيسية")
