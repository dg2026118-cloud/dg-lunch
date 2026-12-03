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
            <text x="-58" y="35" font-size="24" text-anchor="middle">🍚🥞
