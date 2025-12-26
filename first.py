import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# 页面配置
st.set_page_config(
    page_title="销售仪表板",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}
.metric-container {
    background: white;
    padding: 1rem;
    border-radius: 0.5rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.12);
    text-align: center;
    margin-bottom: 1rem;
}
.big-number {
    font-size: 2rem;
    font-weight: bold;
    color: #1f77b4;
}
.metric-label {
    font-size: 1rem;
    color: #666;
    margin-bottom: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# 侧边栏
with st.sidebar:
    st.header("请筛选数据:")
    
    # 业务线选择
    st.subheader("业务线选择:")
    business_line = st.selectbox("", ["全部", "线上", "线下"], key="business")
    
    # 产品类别
    st.subheader("产品类别:")
    product_category = st.selectbox("", ["全部", "服装", "电子产品", "食品"], key="product")
    
    # 营销渠道
    st.subheader("营销渠道:")
    marketing_channel = st.selectbox("", ["全部", "代理", "直销"], key="channel")

# 创建模拟数据
@st.cache_data
def create_sample_data():
    # 创建小时销售数据
    hour_df = pd.DataFrame({
        '小时': ['10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21'],
        '销售额': [85, 82, 75, 95, 88, 85, 78, 76, 82, 110, 90, 85]
    })
    
    # 创建产品销售数据
    product_df = pd.DataFrame({
        '产品类型': ['食品健康', '电子配件', '时尚配饰', '家居园艺', '运动户外', '美容护理'],
        '销售额': [520, 480, 460, 440, 420, 380]
    })
    
    return hour_df, product_df

# 获取数据
hour_df, product_df = create_sample_data()

# 主标题
st.title("📊 销售仪表板")

# 核心指标行
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**总销售额:**")
    st.markdown("# RMB ¥ 307,587")

with col2:
    st.markdown("**顾客评分的平均值:**")
    st.markdown("# 7.0 ⭐⭐⭐⭐⭐⭐⭐")

with col3:
    st.markdown("**每单的平均销售额:**")
    st.markdown("# RMB ¥ 307.59")

st.divider()

# 图表行
col_left, col_right = st.columns(2)

# 左侧：按小时销售额的柱状图
with col_left:
    st.subheader("按小时销售额的柱状图")
    
    # 使用Streamlit内置柱状图
    chart_data = hour_df.set_index('小时')
    st.bar_chart(chart_data, height=400)

# 右侧：按产品类型销售额的横向柱状图
with col_right:
    st.subheader("按产品类型销售额的柱状图")
    
    # 创建横向显示的数据
    st.dataframe(product_df, use_container_width=True)
    
    # 使用柱状图
    chart_data2 = product_df.set_index('产品类型')
    st.bar_chart(chart_data2, height=400)

# 数据表格展示
st.divider()
col_table1, col_table2 = st.columns(2)

with col_table1:
    st.subheader("📊 小时销售数据")
    st.dataframe(hour_df, use_container_width=True)

with col_table2:
    st.subheader("📊 产品销售数据")
    st.dataframe(product_df, use_container_width=True)

# 页脚
st.markdown("---")
st.caption(f"数据更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")