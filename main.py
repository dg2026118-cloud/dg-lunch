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
            <path d="M-32,5 Q-35,45 0,50 Q35,45 32,5 Q15,18 0,12
