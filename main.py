import streamlit as st

# 1. 웹 페이지의 기본 설정을 합니다. (브라우저 탭 제목 및 아이콘)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered"
)

# 2. 화면 맨 위에 큰 제목과 날짜 안내를 보여줍니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 화면을 깔끔하게 나누는 구분선입니다.

# 3. 오늘의 급식 메뉴 목록을 리스트로 만듭니다.
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 4. 버튼 클릭 횟수(하트 수)와 클릭 여부를 기억하는 저장공간(session_state)을 만듭니다.
# 스트림릿은 버튼을 누를 때마다 코드를 위에서부터 다시 실행하므로, 점수가 초기화되지 않게 저장해야 합니다.
if "likes" not in st.session_state:
    # 각 메뉴의 하트 수를 0으로 초기화합니다. (예: {"친환경잡곡밥": 0, ...})
    st.session_state.likes = {menu: 0 for menu in menu_list}

if "clicked" not in st.session_state:
    # 각 메뉴의 버튼이 한 번이라도 눌렸는지(핑크색으로 바꿀지) 저장합니다.
    st.session_state.clicked = {menu: False for menu in menu_list}

# 5. 메뉴를 한 줄씩 화면에 표시하고 하트 버튼을 만듭니다.
for menu in menu_list:
    # 한 줄을 왼쪽(메뉴 이름)과 오른쪽(하트 버튼) 두 칸으로 나눕니다. (비율 3:1)
    col1, col2 = st.columns([3, 1])

    with col1:
        # 왼쪽 칸에 메뉴 이름을 적당한 크기의 글자로 보여줍니다.
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 메뉴의 하트 개수와 눌림 상태를 가져옵니다.
        count = st.session_state.likes[menu]
        is_clicked = st.session_state.clicked[menu]

        # 한 번이라도 눌렸다면 핑크색 하트(🩷), 아직 안 눌렸다면 하얀색 하트(🤍)를 사용합니다.
        heart_icon = "🩷" if is_clicked else "🤍"

        # 버튼 안에 들어갈 글자를 만듭니다. (예: 🤍 0 또는 🩷 3)
        button_label = f"{heart_icon} {count}"

        # 버튼을 화면에 그리고, 사용자가 버튼을 클릭했을 때 실행할 동작을 적습니다.
        # key는 각 버튼을 구분하기 위한 고유한 이름표입니다.
        if st.button(button_label, key=f"btn_{menu}", use_container_width=True):
            st.session_state.likes[menu] += 1      # 하트 수를 1 올립니다.
            st.session_state.clicked[menu] = True  # 상태를 '눌림(핑크색)'으로 바꿉니다.
            st.rerun()  # 바뀐 숫자와 핑크색 하트가 즉시 보이도록 화면을 새로고침합니다.

st.divider()

# 6. (보너스 기능) 현재 가장 인기가 많은 메뉴를 아래에 보여줍니다.
total_likes = sum(st.session_state.likes.values())
if total_likes > 0:
    # 하트 수가 가장 많은 메뉴를 찾습니다.
    best_menu = max(st.session_state.likes, key=st.session_state.likes.get)
    best_count = st.session_state.likes[best_menu]
    st.success(f"🏆 현재 인기 1위 메뉴는 **{best_menu}** ({best_count}표) 입니다!")
else:
    st.info("💡 아직 투표된 메뉴가 없어요. 첫 번째 하트를 눌러보세요!")
