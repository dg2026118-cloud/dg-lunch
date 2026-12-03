import streamlit as st

# 1. 웹 페이지 기본 설정 (브라우저 탭 제목, 아이콘, 레이아웃)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎅",
    layout="centered"
)

# 2. 상단 타이틀 및 날짜 안내
st.title("🎅 두근두근 급식실 🦌")
st.subheader("📅 12월 3일(목) 크리스마스 스페셜 점심 메뉴")

# 3. 코드 안에 직접 그린 산타할아버지와 루돌프 & 급식 일러스트 (별도 이미지 파일 필요 없음!)
christmas_banner_svg = """
<div style="text-align: center; margin-bottom: 15px;">
    <svg width="100%" height="230" viewBox="0 0 800 230" xmlns="http://www.w3.org/2000/svg" style="border-radius: 15px; background: linear-gradient(135deg, #1b4332 0%, #2d6a4f 100%); box-shadow: 0 4px 10px rgba(0,0,0,0.15);">
        <!-- 눈 내리는 배경 -->
        <circle cx="80" cy="40" r="4" fill="#ffffff" opacity="0.8"/>
        <circle cx="200" cy="30" r="5" fill="#ffffff" opacity="0.6"/>
        <circle cx="350" cy="25" r="4" fill="#ffffff" opacity="0.8"/>
        <circle cx="500" cy="35" r="6" fill="#ffffff" opacity="0.7"/>
        <circle cx="650" cy="25" r="4" fill="#ffffff" opacity="0.9"/>
        <circle cx="740" cy="50" r="5" fill="#ffffff" opacity="0.6"/>
        <circle cx="40" cy="120" r="4" fill="#ffffff" opacity="0.5"/>
        <circle cx="760" cy="140" r="5" fill="#ffffff" opacity="0.7"/>

        <!-- 상단 크리스마스 장식 문구 -->
        <text x="400" y="42" font-family="sans-serif" font-size="24" font-weight="bold" fill="#ffd166" text-anchor="middle">🎄 MERRY CHRISTMAS 급식실 🎄</text>

        <!-- [왼쪽] 산타 할아버지 -->
        <g transform="translate(130, 125)">
            <!-- 산타 모자 -->
            <path d="M-35,-25 Q0,-75 40,-20 Z" fill="#d62828"/>
            <circle cx="42" cy="-18" r="9" fill="#ffffff"/>
            <rect x="-38" y="-28" width="76" height="14" rx="7" fill="#ffffff"/>
            <!-- 얼굴 -->
            <circle cx="0" cy="0" r="32" fill="#ffcdb2"/>
            <!-- 눈 & 볼터치 -->
            <circle cx="-11" cy="-5" r="3.5" fill="#2b2d42"/>
            <circle cx="11" cy="-5" r="3.5" fill="#2b2d42"/>
            <circle cx="-18" cy="4" r="6" fill="#f28482" opacity="0.6"/>
            <circle cx="18" cy="4" r="6" fill="#f28482" opacity="0.6"/>
            <circle cx="0" cy="3" r="6" fill="#e63946"/>
            <!-- 풍성한 흰 수염 -->
            <path d="M-32,5 Q-35,45 0,50 Q35,45 32,5 Q15,18 0,12 Q-15,18 -32,5 Z" fill="#ffffff"/>
            <!-- 산타 옷 -->
            <path d="M-45,45 Q0,35 45,45 L55,95 L-55,95 Z" fill="#d62828"/>
            <rect x="-8" y="42" width="16" height="53" fill="#ffffff"/>
        </g>

        <!-- [가운데] 크리스마스 특식 식판 -->
        <g transform="translate(400, 145)">
            <rect x="-125" y="-55" width="250" height="125" rx="14" fill="#e9ecef" stroke="#adb5bd" stroke-width="4"/>
            <!-- 반찬 칸 (위쪽 4칸) -->
            <rect x="-112" y="-42" width="50" height="40" rx="6" fill="#ffffff"/>
            <rect x="-54" y="-42" width="50" height="40" rx="6" fill="#ffffff"/>
            <rect x="4" y="-42" width="50" height="40" rx="6" fill="#ffffff"/>
            <rect x="62" y="-42" width="50" height="40" rx="6" fill="#ffffff"/>
            <!-- 밥 & 국 칸 (아래쪽 2칸) -->
            <rect x="-112" y="8" width="108" height="50" rx="8" fill="#ffffff"/>
            <rect x="4" y="8" width="108" height="50" rx="8" fill="#ffffff"/>
            <!-- 음식 일러스트 표현 -->
            <text x="-87" y="-15" font-size="22" text-anchor="middle">🌶️</text>
            <text x="-29" y="-15" font-size="22" text-anchor="middle">🐟</text>
            <text x="29" y="-15" font-size="22" text-anchor="middle">🌿</text>
            <text x="87" y="-15" font-size="22" text-anchor="middle">🧆</text>
            <text x="-58" y="42" font-size="26" text-anchor="middle">🍚🥞</text>
            <text x="58" y="42" font-size="28" text-anchor="middle">🍲</text>
        </g>

        <!-- [오른쪽] 루돌프 -->
        <g transform="translate(670, 125)">
            <!-- 뿔 -->
            <path d="M-15,-25 L-28,-58 M-22,-42 L-35,-45 M-20,-50 L-12,-56" stroke="#7f4f24" stroke-width="5" stroke-linecap="round"/>
            <path d="M15,-25 L28,-58 M22,-42 L35,-45 M20,-50 L12,-56" stroke="#7f4f24" stroke-width="5" stroke-linecap="round"/>
            <!-- 귀 -->
            <ellipse cx="-32" cy="-15" rx="12" ry="7" transform="rotate(-25 -32 -15)" fill="#b08968"/>
            <ellipse cx="32" cy="-15" rx="12" ry="7" transform="rotate(25 32 -15)" fill="#b08968"/>
            <!-- 얼굴 -->
            <circle cx="0" cy="0" r="32" fill="#b08968"/>
            <ellipse cx="0" cy="10" rx="20" ry="15" fill="#ede0d4"/>
            <!-- 눈 & 빨간 코 -->
            <circle cx="-11" cy="-6" r="3.5" fill="#2b2d42"/>
            <circle cx="11" cy="-6" r="3.5" fill="#2b2d42"/>
            <circle cx="0" cy="6" r="8" fill="#e63946"/>
            <circle cx="-2" cy="4" r="2.5" fill="#ffffff" opacity="0.8"/>
            <!-- 입 & 목도리 -->
            <path d="M-8,16 Q0,23 8,16" stroke="#2b2d42" stroke-width="2.5" fill="none" stroke-linecap="round"/>
            <path d="M-40,45 Q0,35 40,45 L50,95 L-50,95 Z" fill="#9c6644"/>
            <rect x="-32" y="32" width="64" height="14" rx="7" fill="#d62828"/>
            <circle cx="0" cy="42" r="6" fill="#ffd166"/>
        </g>
    </svg>
</div>
"""

# 화면에 크리스마스 급식실 배너 출력
st.markdown(christmas_banner_svg, unsafe_allow_html=True)

st.write("✨ 산타 할아버지와 루돌프가 준비한 오늘 점심! 마음에 드는 메뉴에 하트를 눌러주세요!")
st.divider()

# 4. 오늘의 급식 메뉴 목록 (메뉴 이름과 어울리는 이모지)
menu_data = [
    {"name": "친환경잡곡밥", "emoji": "🍚"},
    {"name": "꿀호떡", "emoji": "🥞"},
    {"name": "설렁탕", "emoji": "🍲"},
    {"name": "고등어무조림", "emoji": "🐟"},
    {"name": "시금치나물", "emoji": "🌿"},
    {"name": "미트볼데리야끼볶음", "emoji": "🧆"},
    {"name": "배추김치", "emoji": "🌶️"}
]

# 5. 버튼 클릭 횟수(하트 수)와 클릭 여부(핑크색 전환)를 저장하는 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {item["name"]: 0 for item in menu_data}

if "clicked" not in st.session_state:
    st.session_state.clicked = {item["name"]: False for item in menu_data}

# 6. 메뉴를 한 줄씩 보여주고 하트 버튼 달기
for item in menu_data:
    menu_name = item["name"]
    emoji = item["emoji"]
    
    # 왼쪽(메뉴 이름)과 오른쪽(하트 버튼) 비율 3:1로 나누기
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # 메뉴 이름을 한 줄씩 크게 표시
        st.markdown(f"#### {emoji} {menu_name}")
        
    with col2:
        # 현재 메뉴의 하트 개수와 클릭 여부 확인
        count = st.session_state.likes[menu_name]
        is_clicked = st.session_state.clicked[menu_name]
        
        # 한 번이라도 눌렸으면 핑크색 하트(🩷), 안 눌렸으면 하얀색 하트(🤍) 표시
        heart_icon = "🩷" if is_clicked else "🤍"
        button_label = f"{heart_icon} {count}"
        
        # 하트 버튼 생성 및 클릭 시 동작
        if st.button(button_label, key=f"btn_{menu_name}", use_container_width=True):
            st.session_state.likes[menu_name] += 1      # 하트 수 1 증가
            st.session_state.clicked[menu_name] = True  # 핑크색 하트로 상태 변경
            st.rerun()  # 변경된 숫자와 색상을 즉시 화면에 반영

st.divider()

# 7. 현재 가장 인기 있는 메뉴 표시
total_likes = sum(st.session_state.likes.values())
if total_likes > 0:
    best_menu = max(st.session_state.likes, key=st.session_state.likes.get)
    best_count = st.session_state.likes[best_menu]
    st.success(f"🎄 현재 인기 1위 메뉴는 **{best_menu}** ({best_count}개의 하트 🩷) 입니다!")
else:
    st.info("💡 아직 투표된 메뉴가 없어요. 첫 번째 하트를 눌러 응원해 주세요!")
