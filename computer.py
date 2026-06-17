import streamlit as st

# 1. 비품 데이터베이스 생성 (웹 전용 저장소 사용)
if "stock" not in st.session_state:
    st.session_state.stock = {
        "마우스": {"keywords": ["마우스", "mouse", "마우수"], "count": 5, "location": "A캐비닛 2층"},
        "키보드": {"keywords": ["키보드", "keyboard", "자판"], "count": 3, "location": "B박스 안"},
        "헤드셋": {"keywords": ["헤드셋", "headset", "귀마개"], "count": 0, "location": "교탁 밑 바구니"}
    }

# 웹 페이지 제목과 설명
st.title("🖥️ 컴퓨터실 비품 관리 시스템")
st.write("학교 컴퓨터실 비품을 검색하고 대여/반납을 실시간으로 관리하세요!")
st.markdown("---")

# 📊 [추가된 기능 1] 전체 비품 현황판 상시 노출
st.subheader("📊 현재 비품 재고 현황판")
# 보기 좋게 표(Table) 형태로 화면에 대시보드를 그려줍니다.
cols = st.columns(3)
for i, (item, info) in enumerate(st.session_state.stock.items()):
    with cols[i]:
        st.森 = st.container(border=True)
        with st.森:
            st.markdown(f"### **{item}**")
            st.caption(f"📍 위치: {info['location']}")
            if info["count"] > 0:
                st.metric(label="남은 수량", value=f"{info['count']}개")
            else:
                st.metric(label="남은 수량", value="품절 🚨", delta_color="inverse")

st.markdown("---")

# 🔍 비품 검색 및 대여/반납 로직
st.subheader("🔍 비품 검색 및 관리")
user_input = st.text_input("찾으시는 비품 이름을 입력하세요 (예: 마우스, 자판, mouse)")

if user_input:
    clean_input = user_input.strip().lower()
    matched = False
    
    # 스마트 검색 로직 구동
    for item, info in st.session_state.stock.items():
        for kw in info["keywords"]:
            if clean_input in kw or kw in clean_input:
                st.success(f"📍 [조회 성공] 실제 물품명: {item}")
                st.info(f"📦 보관 위치: {info['location']}")
                
                # 버튼을 나란히 놓기 위해 칸 분할
                btn_col1, btn_col2 = st.columns(2)
                
                with btn_col1:
                    # 대여 버튼 (재고 차감)
                    if info["count"] > 0:
                        if st.button(f"👉 {item} 1개 대여하기"):
                            st.session_state.stock[item]["count"] -= 1
                            st.toast(f"✅ {item} 대여 완료!", icon="🚀")
                            st.rerun()
                    else:
                        st.error("🚨 재고가 없어서 대여할 수 없습니다!")
                        
                with btn_col2:
                    # [추가된 기능 2] 반납 버튼 (재고 추가)
                    if st.button(f"🔄 {item} 1개 반납하기"):
                        st.session_state.stock[item]["count"] += 1
                        st.toast(f"✅ {item} 반납 완료! 재고가 채워졌습니다.", icon="🔄")
                        st.rerun()
                
                matched = True
                break
        if matched: break

    if not matched:
        st.warning("❌ 일치하는 물품을 찾을 수 없습니다. 다시 검색해 주세요.")