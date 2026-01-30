import streamlit as st
from datetime import date

# 페이지 기본 설정 (탭 제목, 아이콘 등)
st.set_page_config(
    page_title="나만의 D-Day 계산기",
    page_icon="📅",
    layout="centered"
)

# 앱 제목
st.title("📅 D-Day 계산기")
st.subheader("중요한 날까지 얼마나 남았을까요?")

# 구분선
st.divider()

# 1. 기준 날짜 선택하기 (오늘 날짜가 기본값)
target_date = st.date_input(
    "디데이 기준 날짜를 선택하세요",
    value=date.today(),
    help="기념일, 시험일, 여행 등 중요한 날짜를 선택하세요."
)

# 2. 계산 로직
today = date.today()
delta = target_date - today
days_diff = delta.days

# 3. 결과 출력
st.write("---") # 구분선

if days_diff == 0:
    st.balloons() # 풍선 애니메이션 효과
    st.markdown(f"## 🎉 오늘은 **D-Day** 입니다! 🎉")
    st.metric(label="남은 시간", value="D-Day", delta="Today")

elif days_diff > 0:
    st.markdown(f"## 목표일까지 **{days_diff}일** 남았습니다.")
    # delta_color="normal"로 설정하면 양수일 때 초록색 화살표가 뜹니다
    st.metric(label="디데이", value=f"D-{days_diff}", delta=f"-{days_diff} days")

else:
    # 날짜가 지났을 경우 (절대값 사용)
    past_days = abs(days_diff)
    st.markdown(f"## 그 날로부터 **{past_days}일** 지났습니다.")
    # delta_color="inverse"로 설정하면 음수일 때 빨간색 대신 다른 색상 표현 가능
    st.metric(label="지난 시간", value=f"D+{past_days}", delta=f"+{past_days} days", delta_color="inverse")

# 사이드바 (추가 정보)
with st.sidebar:
    st.info("💡 **사용 팁**")
    st.write("달력 아이콘을 눌러 원하는 날짜를 선택하면 자동으로 계산됩니다.")