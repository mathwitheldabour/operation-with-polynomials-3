import streamlit as st
import random

# --- 1. إعدادات الصفحة (Page Config) ---
st.set_page_config(page_title="Math Quiz | Mr. Ibrahim", layout="centered")

# --- 2. تهيئة المتغيرات (Session State) ---
# يتم تشغيل هذا الجزء مرة واحدة لحفظ حالة الطالب
if 'attempt' not in st.session_state:
    st.session_state.attempt = 1  # رقم المحاولة
if 'current_q' not in st.session_state:
    st.session_state.current_q = 1  # السؤال الحالي
if 'model_idx' not in st.session_state:
    st.session_state.model_idx = random.randint(0, 2)  # اختيار نموذج عشوائي (0, 1, 2)
if 'answers' not in st.session_state:
    st.session_state.answers = {}  # لحفظ إجابات الطالب

# --- 3. قاعدة بيانات الأسئلة (30 نموذجاً) ---
# كل سؤال يحتوي على 3 نسخ (variants)
questions_db = {
    1: [ # Q1: Addition
        {"ar": "احسب $(f+g)(x)$ إذا كانت:", "en": "Find $(f+g)(x)$ if:", "eq": r"f(x)=3x^2-2x+1, \quad g(x)=x^2+4x-5", "opts": [r"$4x^2+2x-4$", r"$4x^2-2x-4$", r"$2x^2+2x+6$", r"$3x^2+4x-5$"]},
        {"ar": "احسب $(f+g)(x)$ إذا كانت:", "en": "Find $(f+g)(x)$ if:", "eq": r"f(x)=2x^2+x-3, \quad g(x)=x^2-5x+2", "opts": [r"$3x^2-4x-1$", r"$3x^2+6x-1$", r"$x^2-4x-5$", r"$3x^2-4x+5$"]},
        {"ar": "احسب $(f+g)(x)$ إذا كانت:", "en": "Find $(f+g)(x)$ if:", "eq": r"f(x)=5x^2-4, \quad g(x)=2x+7", "opts": [r"$5x^2+2x+3$", r"$7x^2+3$", r"$5x^2-2x-11$", r"$5x^2+2x+11$"]}
    ],
    2: [ # Q2: Subtraction
        {"ar": "احسب $(f-g)(x)$ إذا كانت:", "en": "Find $(f-g)(x)$ if:", "eq": r"f(x)=2x^2-3x+7, \quad g(x)=5x-4", "opts": [r"$2x^2-8x+11$", r"$2x^2+2x+3$", r"$2x^2-2x+3$", r"$2x^2-8x+3$"]},
        {"ar": "احسب $(f-g)(x)$ إذا كانت:", "en": "Find $(f-g)(x)$ if:", "eq": r"f(x)=x^2+10, \quad g(x)=x^2-4x", "opts": [r"$4x+10$", r"$-4x+10$", r"$2x^2-4x+10$", r"$14x$"]},
        {"ar": "احسب $(f-g)(x)$ إذا كانت:", "en": "Find $(f-g)(x)$ if:", "eq": r"f(x)=6x-2, \quad g(x)=8x+5", "opts": [r"$-2x-7$", r"$-2x+3$", r"$14x+3$", r"$2x+7$"]}
    ],
    3: [ # Q3: Multiplication
        {"ar": "احسب $(f \cdot g)(x)$ إذا كانت:", "en": "Find $(f \cdot g)(x)$ if:", "eq": r"f(x)=x+4, \quad g(x)=x-3", "opts": [r"$x^2+x-12$", r"$x^2-x-12$", r"$x^2+7x-12$", r"$x^2-12$"]},
        {"ar": "احسب $(f \cdot g)(x)$ إذا كانت:", "en": "Find $(f \cdot g)(x)$ if:", "eq": r"f(x)=x-5, \quad g(x)=x+2", "opts": [r"$x^2-3x-10$", r"$x^2+3x-10$", r"$x^2-7x-10$", r"$x^2-10$"]},
        {"ar": "احسب $(f \cdot g)(x)$ إذا كانت:", "en": "Find $(f \cdot g)(x)$ if:", "eq": r"f(x)=2x, \quad g(x)=x^2-4", "opts": [r"$2x^3-8x$", r"$2x^3-4$", r"$2x^2-8x$", r"$x^3-8x$"]}
    ],
    4: [ # Q4: Division
        {"ar": "أوجد ناتج القسمة:", "en": "Find the quotient:", "eq": r"\frac{2x^2-x-6}{x-2}", "opts": [r"$2x+3$", r"$2x-3$", r"$x+3$", r"$x-3$"]},
        {"ar": "أوجد ناتج القسمة:", "en": "Find the quotient:", "eq": r"\frac{x^2+7x+12}{x+3}", "opts": [r"$x+4$", r"$x-4$", r"$x+3$", r"$x+12$"]},
        {"ar": "أوجد ناتج القسمة:", "en": "Find the quotient:", "eq": r"\frac{3x^2-10x+3}{x-3}", "opts": [r"$3x-1$", r"$3x+1$", r"$x-1$", r"$3x-3$"]}
    ],
    5: [ # Q5: Composition (Expression)
        {"ar": "إذا كانت $f(x)=x^2+1$ و $g(x)=2x-3$ فما $(f \circ g)(x)$؟", "en": "If $f(x)=x^2+1$ and $g(x)=2x-3$, find $(f \circ g)(x)$:", "eq": "", "opts": [r"$4x^2-12x+10$", r"$4x^2-12x+9$", r"$2x^2-1$", r"$4x^2-6x+10$"]},
        {"ar": "إذا كانت $f(x)=2x$ و $g(x)=x^2+3$ فما $(f \circ g)(x)$؟", "en": "If $f(x)=2x$ and $g(x)=x^2+3$, find $(f \circ g)(x)$:", "eq": "", "opts": [r"$2x^2+6$", r"$2x^2+3$", r"$4x^2+3$", r"$x^2+6$"]},
        {"ar": "إذا كانت $f(x)=x^2$ و $g(x)=x-4$ فما $(f \circ g)(x)$؟", "en": "If $f(x)=x^2$ and $g(x)=x-4$, find $(f \circ g)(x)$:", "eq": "", "opts": [r"$x^2-8x+16$", r"$x^2-16$", r"$x^2-4$", r"$x^2+8x+16$"]}
    ],
    6: [ # Q6: Compose Value (with variable assignment)
        {"ar": "إذا كانت $a=3$، $f(x)=ax+1$، $g(x)=x-2$، احسب $(f \circ g)(4)$.", "en": "Given $a=3, f(x)=ax+1, g(x)=x-2$. Find $(f \circ g)(4)$.", "eq": "", "opts": ["$7$", "$10$", "$13$", "$4$"]},
        {"ar": "إذا كانت $a=2$، $f(x)=x^2$، $g(x)=ax-1$، احسب $(f \circ g)(3)$.", "en": "Given $a=2, f(x)=x^2, g(x)=ax-1$. Find $(f \circ g)(3)$.", "eq": "", "opts": ["$25$", "$5$", "$10$", "$20$"]},
        {"ar": "إذا كانت $a=5$، $f(x)=x+a$، $g(x)=2x$، احسب $(f \circ g)(2)$.", "en": "Given $a=5, f(x)=x+a, g(x)=2x$. Find $(f \circ g)(2)$.", "eq": "", "opts": ["$9$", "$14$", "$4$", "$7$"]}
    ],
    7: [ # Q7: Compose Value (Direct)
        {"ar": "احسب $(f \circ g)(2)$ إذا كانت:", "en": "Find $(f \circ g)(2)$ given:", "eq": r"f(x)=x^2-1, \quad g(x)=x+3", "opts": ["$24$", "$15$", "$10$", "$35$"]},
        {"ar": "احسب $(f \circ g)(3)$ إذا كانت:", "en": "Find $(f \circ g)(3)$ given:", "eq": r"f(x)=2x+1, \quad g(x)=x^2", "opts": ["$19$", "$13$", "$37$", "$25$"]},
        {"ar": "احسب $(f \circ g)(1)$ إذا كانت:", "en": "Find $(f \circ g)(1)$ given:", "eq": r"f(x)=x^3, \quad g(x)=x-4", "opts": ["$-27$", "$-9$", "$27$", "$-64$"]}
    ],
    8: [ # Q8: Inverse Point
        {"ar": "إذا كانت النقطة $(2,7)$ تنتمي للدالة $f$، فأي نقطة تقع على $f^{-1}$؟", "en": "If $(2,7)$ is on $f$, which point is on $f^{-1}$?", "eq": "", "opts": [r"$(7,2)$", r"$(2,7)$", r"$(7,-2)$", r"$(-2,7)$"]},
        {"ar": "إذا كانت النقطة $(-3,5)$ تنتمي للدالة $f$، فأي نقطة تقع على $f^{-1}$؟", "en": "If $(-3,5)$ is on $f$, which point is on $f^{-1}$?", "eq": "", "opts": [r"$(5,-3)$", r"$(-3,5)$", r"$(5,3)$", r"$(3,5)$"]},
        {"ar": "إذا كانت النقطة $(4,0)$ تنتمي للدالة $f$، فأي نقطة تقع على $f^{-1}$؟", "en": "If $(4,0)$ is on $f$, which point is on $f^{-1}$?", "eq": "", "opts": [r"$(0,4)$", r"$(4,0)$", r"$(0,-4)$", r"$(-4,0)$"]}
    ],
    9: [ # Q9: Inverse Domain (Range of f)
        {"ar": "نقاط $f$: $(-1,4), (2,-3), (5,1)$. ما هو مجال $f^{-1}$؟", "en": "Points on $f$: $(-1,4), (2,-3), (5,1)$. Domain of $f^{-1}$?", "eq": "", "opts": [r"$\{4, -3, 1\}$", r"$\{-1, 2, 5\}$", r"$\{-3, 1\}$", r"$\{4, -1, 5\}$"]},
        {"ar": "نقاط $f$: $(0,2), (3,5), (4,8)$. ما هو مجال $f^{-1}$؟", "en": "Points on $f$: $(0,2), (3,5), (4,8)$. Domain of $f^{-1}$?", "eq": "", "opts": [r"$\{2, 5, 8\}$", r"$\{0, 3, 4\}$", r"$\{0, 2, 8\}$", r"$\{2, 3, 5\}$"]},
        {"ar": "نقاط $f$: $(2,6), (-2,0)$. ما هو مجال $f^{-1}$؟", "en": "Points on $f$: $(2,6), (-2,0)$. Domain of $f^{-1}$?", "eq": "", "opts": [r"$\{6, 0\}$", r"$\{2, -2\}$", r"$\{2, 6\}$", r"$\{0, -2\}$"]}
    ],
    10: [ # Q10: Inverse Range (Domain of f)
        {"ar": "نقاط $f$: $(-2,6), (1,0), (3,-5)$. ما هو مدى $f^{-1}$؟", "en": "Points on $f$: $(-2,6), (1,0), (3,-5)$. Range of $f^{-1}$?", "eq": "", "opts": [r"$\{-2, 1, 3\}$", r"$\{6, 0, -5\}$", r"$\{-2, 6, 1\}$", r"$\{0, -5, 3\}$"]},
        {"ar": "نقاط $f$: $(4,1), (7,2), (9,3)$. ما هو مدى $f^{-1}$؟", "en": "Points on $f$: $(4,1), (7,2), (9,3)$. Range of $f^{-1}$?", "eq": "", "opts": [r"$\{4, 7, 9\}$", r"$\{1, 2, 3\}$", r"$\{4, 1, 9\}$", r"$\{7, 2, 9\}$"]},
        {"ar": "نقاط $f$: $(5,-5), (2,-2)$. ما هو مدى $f^{-1}$؟", "en": "Points on $f$: $(5,-5), (2,-2)$. Range of $f^{-1}$?", "eq": "", "opts": [r"$\{5, 2\}$", r"$\{-5, -2\}$", r"$\{5, -5\}$", r"$\{2, -2\}$"]}
    ]
}

# --- 4. التنسيق (CSS & MathJax Injection) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700;900&display=swap');
    
    body { font-family: 'Tajawal', sans-serif; background-color: #f6f8fb; }
    
    .stButton button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
    }

    /* Card Style */
    .card {
        background: #ffffff; 
        border-radius: 18px; 
        padding: 30px; 
        margin: 20px 0; 
        border: 1px solid #e5e7eb;
        border-right: 8px solid #3b82f6; 
        box-shadow: 0 10px 25px rgba(0,0,0,0.05);
        direction: rtl; 
        text-align: right;
    }
    
    .qnum {
        background: #e0f2fe; color: #0369a1; 
        padding: 5px 15px; border-radius: 99px; 
        font-weight: 900; font-size: 0.85em;
        display: inline-block; margin-bottom: 10px;
    }
    
    .q-ar { font-size: 22px; font-weight: 900; color: #1f2a37; margin-bottom: 8px; }
    .q-en { font-size: 18px; font-weight: 600; color: #6b7280; direction: ltr; text-align: left; margin-bottom: 15px; }
    
    /* Math container */
    .mj-box { 
        background: #f9fafb; 
        padding: 15px; 
        border-radius: 12px; 
        text-align: center; 
        margin: 15px 0; 
        font-size: 1.4em;
        border: 1px dashed #d1d5db;
        direction: ltr; /* Force math to LTR */
    }
</style>
""", unsafe_allow_html=True)

# --- 5. منطق التنقل (Functions) ---
def next_q():
    if st.session_state.current_q < 10:
        st.session_state.current_q += 1

def prev_q():
    if st.session_state.current_q > 1:
        st.session_state.current_q -= 1

def go_to_q(n):
    st.session_state.current_q = n

def restart_quiz():
    if st.session_state.attempt < 3:
        st.session_state.attempt += 1
        st.session_state.current_q = 1
        # تغيير النموذج بشكل دوري: 0 -> 1 -> 2 -> 0
        st.session_state.model_idx = (st.session_state.model_idx + 1) % 3
        st.session_state.answers = {} # تصفير الإجابات
    else:
        st.toast("⚠️ لقد استنفدت جميع المحاولات!", icon="🚫")

# --- 6. واجهة التطبيق (UI) ---

# رأس الصفحة
col_h1, col_h2 = st.columns([3, 1])
with col_h1:
    st.title("Math Quiz | اختبار الرياضيات")
with col_h2:
    st.metric("المحاولة / Attempt", f"{st.session_state.attempt}/3")

# شريط التنقل العلوي (أرقام الأسئلة)
st.write("**انتقل إلى السؤال / Jump to:**")
cols = st.columns(10)
for i in range(1, 11):
    # تلوين الزر إذا كان هو السؤال الحالي
    is_current = (i == st.session_state.current_q)
    if cols[i-1].button(f"{i}", key=f"nav_{i}", type="primary" if is_current else "secondary"):
        go_to_q(i)

# عرض السؤال الحالي
curr = st.session_state.current_q
model = st.session_state.model_idx

if curr in questions_db:
    q_data = questions_db[curr][model]
    
    # فصلنا المتغيرات خارج الـ HTML لتجنب الخطأ السابق
    ar_text = q_data['ar']
    en_text = q_data['en']
    eq_text = q_data['eq']
    
    # عرض بطاقة السؤال
    st.markdown(f"""
    <div class="card">
        <span class="qnum">Q{curr} - Model {['A','B','C'][model]}</span>
        <div class="q-ar">{ar_text}</div>
        <div class="q-en">{en_text}</div>
        {f'<div class="mj-box">$${eq_text}$$</div>' if eq_text else ''}
    </div>
    """, unsafe_allow_html=True)
    
    # خيارات الإجابة
    ans_key = f"q_{curr}_attempt_{st.session_state.attempt}"
    selected = st.radio(
        "اختر الإجابة الصحيحة / Select Answer:", 
        q_data['opts'], 
        key=ans_key,
        index=None 
    )
    
    if selected:
        st.session_state.answers[curr] = selected

# أزرار التنقل السفلي (التالي / السابق)
st.markdown("---")
c1, c2, c3 = st.columns([1, 2, 1])
with c1:
    if curr > 1:
        st.button("⬅️ السابق / Prev", on_click=prev_q, use_container_width=True)
with c3:
    if curr < 10:
        st.button("التالي / Next ➡️", on_click=next_q, use_container_width=True)

# زر إنهاء المحاولة (يظهر فقط في السؤال الأخير)
if curr == 10:
    st.success("وصلت لنهاية الاختبار! | End of Quiz")
    if st.session_state.attempt < 3:
        if st.button("🔄 إنهاء وبدء نموذج جديد (Retry)", type="primary", use_container_width=True):
            restart_quiz()
            st.rerun()
    else:
        st.error("انتهت المحاولات المتاحة (3/3).")