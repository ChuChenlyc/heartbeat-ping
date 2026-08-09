import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from database import PingDatabase
import config
import time


# 页面配置
st.set_page_config(
    page_title="IP 心跳监控系统",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义样式
st.markdown("""
    <style>
    .main {
        padding-top: 0rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .status-online {
        color: #00cc44;
        font-weight: bold;
    }
    .status-offline {
        color: #ff4444;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# 初始化数据库
@st.cache_resource
def get_database():
    return PingDatabase()

db = get_database()

# 侧边栏配置
with st.sidebar:
    st.title("⚙️ 系统控制")

    refresh_interval = st.select_slider(
        "刷新间隔",
        options=[5, 10, 15, 30, 60],
        value=10,
        help="界面自动刷新的间隔（秒）"
    )

    st.markdown("---")

    # 统计摘要
    st.subheader("📊 快速统计")
    stats = db.get_statistics()

    if stats:
        total_ips = len(stats)
        total_online = sum(1 for s in stats if s and s[3] > 0)
        avg_uptime = sum((s[3]/s[2]*100) if s[2] > 0 else 0 for s in stats) / len(stats) if stats else 0

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("监控数", total_ips, delta=None)
        with col2:
            st.metric("在线", total_online, delta=None)
        with col3:
            st.metric("可用率", f"{avg_uptime:.1f}%", delta=None)

    st.markdown("---")

    # 关于
    st.subheader("ℹ️ 信息")
    st.info("""
    **IP 心跳监控系统 v1.0**

    实时监控网络设备状态，
    记录历史数据，生成统计报告。

    🔧 Python + Streamlit
    💾 SQLite 数据库
    """)

# 主标题
st.markdown("""
    <h1 style='text-align: center; color: #1f77b4;'>
    📡 IP 地址心跳监控系统
    </h1>
""", unsafe_allow_html=True)

# 自动刷新
placeholder_refresh = st.empty()
auto_refresh = st.checkbox("🔄 自动刷新", value=True, help="启用自动刷新数据")

if auto_refresh:
    placeholder_refresh.info(f"⏱️ 每 {refresh_interval} 秒自动刷新一次")
    time.sleep(refresh_interval)
    st.rerun()

# 标签页
tab1, tab2, tab3, tab4 = st.tabs(["🏠 实时监控", "📊 统计分析", "📈 历史趋势", "⚡ 事件日志"])

# ==================== TAB 1: 实时监控 ====================
with tab1:
    st.header("实时监控面板")

    stats = db.get_statistics()

    if not stats:
        st.warning("📭 暂无监控数据，请先启动监控程序")
    else:
        # 创建状态卡片
        cols = st.columns(len(config.MONITOR_IPS) if len(config.MONITOR_IPS) <= 4 else 4)

        for idx, stat in enumerate(stats):
            ip_address = stat[1]
            total = stat[2]
            success = stat[3]
            failed = stat[4]

            # 获取最新状态
            latest_status = db.get_latest_status(ip_address)

            # 计算在线率
            if total > 0:
                uptime = (success / total) * 100
            else:
                uptime = 0

            col = cols[idx % len(cols)]

            with col:
                # 状态指示器
                status_color = "🟢" if latest_status == "online" else "🔴"
                status_text = "在线" if latest_status == "online" else "离线"

                st.markdown(f"""
                    <div style='
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        padding: 20px;
                        border-radius: 10px;
                        color: white;
                        text-align: center;
                        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                    '>
                        <h3>{status_color} {ip_address}</h3>
                        <p style='font-size: 16px; margin: 5px 0;'><b>{status_text}</b></p>
                        <p style='font-size: 12px; margin: 5px 0;'>可用率: <b>{uptime:.1f}%</b></p>
                        <p style='font-size: 12px; margin: 5px 0;'>检测: {total} | 成功: {success} | 失败: {failed}</p>
                    </div>
                """, unsafe_allow_html=True)

# ==================== TAB 2: 统计分析 ====================
with tab2:
    st.header("📊 统计分析")

    stats = db.get_statistics()

    if not stats:
        st.warning("📭 暂无统计数据")
    else:
        # 创建数据框
        data = []
        for stat in stats:
            ip = stat[1]
            total = stat[2]
            success = stat[3]
            failed = stat[4]
            uptime = (success / total * 100) if total > 0 else 0

            latest_status = db.get_latest_status(ip)
            latest_change = db.get_status_changes(ip, limit=1)
            last_change_time = latest_change[0][0] if latest_change else "无"

            data.append({
                'IP 地址': ip,
                '总检测': total,
                '在线次': success,
                '离线次': failed,
                '可用率': f"{uptime:.2f}%",
                '当前状态': latest_status,
                '最后变化': last_change_time
            })

        df = pd.DataFrame(data)

        # 显示表格
        st.subheader("详细统计表")
        st.dataframe(df, use_container_width=True)

        # 可用率柱状图
        st.subheader("可用率对比")

        uptime_data = []
        for stat in stats:
            ip = stat[1]
            total = stat[2]
            success = stat[3]
            uptime = (success / total * 100) if total > 0 else 0
            uptime_data.append({'IP': ip, '可用率': uptime})

        uptime_df = pd.DataFrame(uptime_data)

        fig = px.bar(
            uptime_df,
            x='IP',
            y='可用率',
            color='可用率',
            color_continuous_scale='RdYlGn',
            range_color=[0, 100],
            title='各 IP 可用率比较',
            labels={'可用率': '可用率 (%)'},
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        # 在线/离线统计
        st.subheader("检测结果分布")
        col1, col2 = st.columns(2)

        with col1:
            total_success = sum(s[3] for s in stats)
            total_failed = sum(s[4] for s in stats)

            fig_pie = go.Figure(data=[go.Pie(
                labels=['在线', '离线'],
                values=[total_success, total_failed],
                marker=dict(colors=['#00cc44', '#ff4444']),
                hoverinfo='label+value+percent'
            )])
            fig_pie.update_layout(title='整体统计', height=400)
            st.plotly_chart(fig_pie, use_container_width=True)

        with col2:
            # 显示关键指标
            st.subheader("关键指标")

            total_checks = sum(s[2] for s in stats)
            total_online = sum(s[3] for s in stats)
            avg_uptime = (total_online / total_checks * 100) if total_checks > 0 else 0

            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("总检测次数", total_checks)
            with col_b:
                st.metric("总在线次数", total_online)
            with col_c:
                st.metric("总可用率", f"{avg_uptime:.2f}%")

# ==================== TAB 3: 历史趋势 ====================
with tab3:
    st.header("📈 历史趋势分析")

    # IP 选择
    ip_list = [stat[1] for stat in db.get_statistics()]

    if not ip_list:
        st.warning("📭 暂无监控数据")
    else:
        selected_ip = st.selectbox("选择要查看的 IP", ip_list)

        if selected_ip:
            # 获取历史数据
            history = db.get_history(selected_ip, limit=100)

            if history:
                # 转换数据
                history_data = []
                for record in reversed(history):
                    timestamp, status, response_time, error_msg = record
                    history_data.append({
                        '时间': timestamp,
                        '状态': status,
                        '响应时间(ms)': response_time if response_time else 0,
                    })

                history_df = pd.DataFrame(history_data)

                # 状态时间线
                st.subheader(f"状态时间线 - {selected_ip}")

                # 创建状态颜色
                colors = ['green' if status == 'online' else 'red' for status in history_df['状态']]

                fig_timeline = go.Figure()

                for idx, row in history_df.iterrows():
                    color = 'green' if row['状态'] == 'online' else 'red'
                    fig_timeline.add_trace(go.Scatter(
                        x=[row['时间']],
                        y=[row['响应时间(ms)']],
                        mode='markers',
                        marker=dict(size=10, color=color),
                        text=f"{row['状态']} ({row['响应时间(ms)']}ms)" if row['响应时间(ms)'] > 0 else row['状态'],
                        hoverinfo='text'
                    ))

                fig_timeline.update_layout(
                    title=f"{selected_ip} 的响应时间趋势",
                    xaxis_title="时间",
                    yaxis_title="响应时间 (ms)",
                    height=400,
                    hovermode='x unified'
                )
                st.plotly_chart(fig_timeline, use_container_width=True)

                # 响应时间统计
                st.subheader("响应时间统计")
                response_times = [r['响应时间(ms)'] for r in history_data if r['响应时间(ms)'] > 0]

                if response_times:
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("最小响应", f"{min(response_times):.1f}ms")
                    with col2:
                        st.metric("最大响应", f"{max(response_times):.1f}ms")
                    with col3:
                        st.metric("平均响应", f"{sum(response_times)/len(response_times):.1f}ms")
                    with col4:
                        st.metric("样本数", len(response_times))

                # 历史记录表
                st.subheader("最近 20 条记录")
                st.dataframe(history_df.head(20), use_container_width=True)
            else:
                st.info("📭 该 IP 暂无历史数据")

# ==================== TAB 4: 事件日志 ====================
with tab4:
    st.header("⚡ 事件日志")

    ip_list = [stat[1] for stat in db.get_statistics()]

    if not ip_list:
        st.warning("📭 暂无监控数据")
    else:
        col1, col2 = st.columns(2)

        with col1:
            selected_ip = st.selectbox("选择 IP 查看状态变化", ip_list, key='event_tab_ip')

        with col2:
            limit = st.selectbox("显示最近", [10, 20, 50, 100], index=1, key='event_limit')

        if selected_ip:
            # 获取状态变化
            changes = db.get_status_changes(selected_ip, limit=limit)

            if changes:
                # 创建事件列表
                events = []
                for change in reversed(changes):
                    timestamp, old_status, new_status = change

                    if old_status == 'online' and new_status == 'offline':
                        event_type = "⬇️ 下线"
                        event_color = "#ff4444"
                    elif old_status == 'offline' and new_status == 'online':
                        event_type = "⬆️ 上线"
                        event_color = "#00cc44"
                    else:
                        event_type = "↔️ 状态变化"
                        event_color = "#ffaa00"

                    events.append({
                        '时间': timestamp,
                        '事件': event_type,
                        '从': old_status or "未知",
                        '到': new_status,
                        '颜色': event_color
                    })

                events_df = pd.DataFrame(events)

                # 显示事件表
                for idx, event in enumerate(events):
                    st.markdown(f"""
                        <div style='
                            background-color: {event["颜色"]}15;
                            border-left: 4px solid {event["颜色"]};
                            padding: 12px;
                            margin: 8px 0;
                            border-radius: 5px;
                        '>
                            <p style='margin: 0;'>
                                <b>{event["时间"]}</b> -
                                {event["事件"]}
                                ({event["从"]} → {event["到"]})
                            </p>
                        </div>
                    """, unsafe_allow_html=True)

                # 统计
                st.subheader("事件统计")
                up_events = len([e for e in events if "上线" in e["事件"]])
                down_events = len([e for e in events if "下线" in e["事件"]])

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("上线事件", up_events)
                with col2:
                    st.metric("下线事件", down_events)
            else:
                st.info(f"📭 {selected_ip} 暂无状态变化事件")

# 底部信息
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p><small>IP 地址心跳监控系统 v1.0 | 由 Python + Streamlit 驱动</small></p>
        <p><small>💾 数据持久化 | 📊 实时分析 | ⚡ 高效监控</small></p>
    </div>
""", unsafe_allow_html=True)
