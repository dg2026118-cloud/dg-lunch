import streamlit as st
import streamlit.components.v1 as components

# 1. 웹 페이지 기본 설정 (브라우저 탭 제목, 아이콘, 화면 너비)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎅",
    layout="centered"
)

# 2. 상단 큰 제목과 날짜 안내
st.title("🎅 두근두근 급식실 🦌")
st.subheader("📅 12월 3일(목) 점심 메뉴")

# 3. 산타 할아버지와 루돌프, 급식 식판 일러스트 배너
# (별도 이미지 파일을 올리지 않아도 코드만으로 그림이 깔끔하게 그려집니다)
christmas_banner = """
<!DOCTYPE html>
<html>
<body style="margin:0; padding:0; background:transparent;">
<div style="text-align: center; font-family: 'Malgun Gothic', sans-serif;">
    <svg width="100%" height="210" viewBox="0 0 800 210" xmlns="http://www.w3.org/2000/svg" style="border-radius: 16px; background: linear-gradient(135deg, #1b4332 0%, #2d6a4f 100%);">
        <!-- 배경 눈송이 -->
        <circle cx="70" cy="35" r="4" fill="#ffffff" opacity="0.8"/>
        <circle cx="190" cy="25" r="5" fill="#ffffff" opacity="0.6"/>
        <circle cx="340" cy="20" r="4" fill="#ffffff" opacity="0.8"/>
        <circle cx="490" cy="30" r="6" fill="#ffffff" opacity="0.7"/>
        <circle cx="640" cy="20" r="4" fill="#ffffff" opacity="0.9"/>
        <circle cx="730" cy="45" r="5" fill="#ffffff" opacity="0.6"/>

        <!-- 상단 크리스마스 문구 -->
        <text x="400" y="36" font-size="22" font-weight="bold" fill="#ffd166" text-anchor="middle">🎄 MERRY CHRISTMAS 두근두근 급식실 🎄</text>

        <!-- [왼쪽] 산타 할아버지 -->
        <g transform="translate(130, 115)">
            <!-- 산타 모자 -->
            <path d="M-35,-25 Q0,-75 40,-20 Z" fill="#d62828"/>
            <circle cx="42" cy="-18" r="9" fill="#ffffff"/>
            <rect x="-38" y="-28" width="76" height="14" rx="7" fill="#ffffff"/>
            <!-- 얼굴 및 볼터치 -->
            <circle cx="0" cy="0" r="32" fill="#ffcdb2"/>
            <circle cx="-11" cy="-5" r="3.5" fill="#2b2d42"/>
            <circle cx="11" cy="-5" r="3.5" fill="#2b2d42"/>
            <circle cx="-18" cy="4" r="6" fill="#f28482" opacity="0.6"/>
            <circle cx="18" cy="4" r="6" fill="#f28482" opacity="0.6"/>
            <circle cx="0" cy="3" r="6" fill="#e63946"/>
            <!-- 흰 수염과 산타 옷 -->
            <path d="M-32,5 Q-35,45 0,50 Q35,45 32,5 Q15,18 0,12 Q-15,18 -32,5 Z" fill="#ffffff"/>
            <path d="M-45,45 Q0,35 45,45 L55,95 L-55,95 Z" fill="#d62828"/>
            <rect x="-8" y="42" width="16" height="53" fill="#ffffff"/>
        </g>

        <!-- [가운데] 크리스마스 특식 식판 -->
        <g transform="translate(400, 135)">
            <rect x="-125" y="-55" width="250" height="118" rx="14" fill="#e9ecef" stroke="#adb5bd" stroke-width="4"/>
            <!-- 반찬 칸 4개 -->
            <rect x="-112" y="-42" width="50" height="36" rx="6" fill="#ffffff"/>
            <rect x="-54" y="-42" width="50" height="36" rx="6" fill="#ffffff"/>
            <rect x="4" y="-42" width="50" height="36" rx="6" fill="#ffffff"/>
            <rect x="62" y="-42" width="50" height="36" rx="6" fill="#ffffff"/>
            <!-- 밥과 국 칸 2개 -->
            <rect x="-112" y="4" width="108" height="46" rx="8" fill="#ffffff"/>
            <rect x="4" y="4" width="108" height="46" rx="8" fill="#ffffff"/>
            <!-- 음식 아이콘 -->
            <text x="-87" y="-17" font-size="20" text-anchor="middle">🌶️</text>
            <text x="-29" y="-17" font-size="20" text-anchor="middle">🐟</text>
            <text x="29" y="-17" font-size="20" text-anchor="middle">🌿</text>
            <text x="87" y="-17" font-size="20" text-anchor="middle">🧆</text>
            <text x="-58" y="35" font-size="24" text-anchor="middle">🍚🥞</text>
            <text x="58" y="35" font-size="26" text-anchor="middle">🍲</text>
        </g>

        <!-- [오른쪽] 루돌프 -->
        <g transform="translate(670, 115)">
            <!-- 사슴 뿔과 귀 -->
            <path d="M-15,-25 L-28,-58 M-22,-42 L-35,-45 M-20,-50 L-12,-56" stroke="#7f4f24" stroke-width="5" stroke-linecap="round"/>
            <path d="M15,-25 L28,-58 M22,-42 L35,-45 M20,-50 L12,-56" stroke="#7f4f24" stroke-width="5" stroke-linecap="round"/>
            <ellipse cx="-32" cy="-15" rx="12" ry="7" transform="rotate(-25 -32 -15)" fill="#b08968"/>
            <ellipse cx="32" cy="-15" rx="12" ry="7" transform="rotate(25 32 -15)" fill="#b08968"/>
            <!-- 얼굴과 빨간 코 -->
            <circle cx="0" cy="0" r="32" fill="#b08968"/>
            <ellipse cx="0" cy="10" rx="20" ry="15" fill="#ede0d4"/>
            <circle cx="-11" cy="-6" r="3.5" fill="#2b2d42"/>
            <circle cx="11" cy="-6" r="3.5" fill="#2b2d42"/>
            <circle cx="0" cy="6" r="8" fill="#e63946"/>
            <circle cx="-2" cy="4" r="2.5" fill="#ffffff" opacity="0.8"/>
            <!-- 입과 목도리 -->
            <path d="M-8,16 Q0,23 8,16" stroke="#2b2d42" stroke-width="2.5" fill="none" stroke-linecap="round"/>
            <path d="M-40,45 Q0,35 40,45 L50,95 L-50,95 Z" fill="#9c6644"/>
            <rect x="-32" y="32" width="64" height="14" rx="7" fill="#d62828"/>
            <circle cx="0" cy="42" r="6" fill="#ffd166"/>
        </g>
    </svg>
</div>
</body>
</html>
"""

# HTML 컴포넌트로 그림을 화면에 띄웁니다.
components.html(christmas_banner, height=220)

st.write("✨ 산타 할아버지와 루돌프가 준비한 오늘 점심! 마음에 드는 메뉴에 하트를 눌러주세요!")
st.divider()

# 4. 오늘의 급식 메뉴 목록 (메뉴 이름과 어울리는 이모지)
menu_list = [
    {"name": "친환경잡곡밥", "emoji": "🍚"},
    {"name": "꿀호떡", "emoji": "🥞"},
    {"name": "설렁탕", "emoji": "🍲"},
    {"name": "고등어무조림", "emoji": "🐟"},
    {"name": "시금치나물", "emoji": "🌿"},
    {"name": "미트볼데리야끼볶음", "emoji": "🧆"},
    {"name": "배추김치", "emoji": "🌶️"}
]

# 5. 하트 수와 버튼 클릭 여부를 기억하는 저장공간(session_state) 초기화
# 스트림릿은 버튼을 누를 때마다 코드를 새로 실행하므로 점수를 여기에 안전하게 보관합니다.
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {item["name"]: 0 for item in menu_list}

if "is_pink" not in st.session_state:
    st.session_state.is_pink = {item["name"]: False for item in menu_list}

# 6. 메뉴를 한 줄씩 보여주고 오른쪽에 하트 버튼 달기
for item in menu_list:
    menu_name = item["name"]
    emoji = item["emoji"]

    # 한 줄을 왼쪽(메뉴 이름, 비율 3)과 오른쪽(하트 버튼, 비율 1)으로 나눕니다.
    col1, col2 = st.columns([3, 1])

    with col1:
        # 메뉴 이름을 한 줄씩 크게 표시합니다.
        st.markdown(f"#### {emoji} {menu_name}")

    with col2:
        # 현재 메뉴의 하트 개수와 핑크색 변환 여부를 가져옵니다.
        count = st.session_state.heart_counts[menu_name]
        pink_status = st.session_state.is_pink[menu_name]

        # 한 번이라도 눌렸다면 핑크색 하트(🩷), 아직 안 눌렸다면 하얀색 하트(🤍)를 보여줍니다.
        heart_icon = "🩷" if pink_status else "🤍"
        button_text = f"{heart_icon} {count}"

        # 버튼을 만들고, 클릭했을 때 숫자를 1 올리고 핑크색으로 바꿉니다.
        if st.button(button_text, key=f"btn_{menu_name}"):
            st.session_state.heart_counts[menu_name] += 1
            st.session_state.is_pink[menu_name] = True
            st.rerun()  # 바뀐 하트 색깔과 숫자가 즉시 보이도록 화면을 새로고침합니다.

st.divider()

# 7. 현재 가장 하트를 많이 받은 인기 1위 메뉴 표시
total_hearts = sum(st.session_state.heart_counts.values())
if total_hearts > 0:
    best_menu = max(st.session_state.heart_counts, key=st.session_state.heart_counts.get)
    best_score = st.session_state.heart_counts[best_menu]
    st.success(f"🏆 현재 인기 1위 메뉴는 **{best_menu}** ({best_score}표) 입니다!")
else:
    st.info("💡 아직 투표된 메뉴가 없어요. 첫 번째 하트를 눌러 응원해 주세요!")
