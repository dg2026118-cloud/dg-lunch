import streamlit as st
import streamlit.components.v1 as components

# 1. 웹 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎅",
    layout="centered"
)

# 2. 상단 제목과 날짜
st.title("🎅 두근두근 급식실 🦌")
st.subheader("📅 12월 3일(목) 크리스마스 점심 메뉴")

# 3. 산타할아버지와 루돌프 & 급식 일러스트 (오류 없는 전용 HTML 컴포넌트 방식)
christmas_html = """
<div style="text-align: center; font-family: sans-serif;">
    <svg width="100%" height="220" viewBox="0 0 800 220" xmlns="http://www.w3.org/2000/svg" style="border-radius: 15px; background: linear-gradient(135deg, #1b4332 0%, #2d6a4f 100%);">
        <!-- 눈 내리는 효과 -->
        <circle cx="80" cy="40" r="4" fill="#ffffff" opacity="0.8"/>
        <circle cx="200" cy="30" r="5" fill="#ffffff" opacity="0.6"/>
        <circle cx="350" cy="25" r="4" fill="#ffffff" opacity="0.8"/>
        <circle cx="500" cy="35" r="6" fill="#ffffff" opacity="0.7"/>
        <circle cx="650" cy="25" r="4" fill="#ffffff" opacity="0.9"/>
        <circle cx="740" cy="50" r="5" fill="#ffffff" opacity="0.6"/>

        <!-- 상단 문구 -->
        <text x="400" y="38" font-size="22" font-weight="bold" fill="#ffd166" text-anchor="middle">🎄 MERRY CHRISTMAS 급식실 🎄</text>

        <!-- [왼쪽] 산타 할아버지 -->
        <g transform="translate(130, 120)">
            <path d="M-35,-25 Q0,-75 40,-20 Z" fill="#d62828"/>
            <circle cx="42" cy="-18" r="9" fill="#ffffff"/>
            <rect x="-38" y="-28" width="76" height="14" rx="7" fill="#ffffff"/>
            <circle cx="0" cy="0" r="32" fill="#ffcdb2"/>
            <circle cx="-11" cy="-5" r="3.5" fill="#2b2d42"/>
            <circle cx="11" cy="-5" r="3.5" fill="#2b2d42"/>
            <circle cx="-18" cy="4" r="6" fill="#f28482" opacity="0.6"/>
            <circle cx="18" cy="4" r="6" fill="#f28482" opacity="0.6"/>
            <circle
