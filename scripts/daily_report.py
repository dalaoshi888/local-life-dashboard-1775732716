#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
范大虾的每日数据报告脚本
每天早上8点自动运行，生成上一日数据报告和今日热点
"""

import json
from datetime import datetime, timedelta
import subprocess

def get_yesterday_date():
    """获取昨天的日期"""
    yesterday = datetime.now() - timedelta(days=1)
    return yesterday.strftime("%Y-%m-%d")

def get_today_date():
    """获取今天的日期"""
    return datetime.now().strftime("%Y-%m-%d")

def create_daily_report():
    """创建每日报告并发送到飞书"""
    yesterday = get_yesterday_date()
    today = get_today_date()

    report = f"""📊 **范大虾每日数据报告**
🦐 日期：{today} 08:00

---

## 📅 上一日数据概况 ({yesterday})

由于这是首次运行，暂无历史数据。后续将展示：
- 抖音数据：播放量、点赞、评论、转发
- 小红书数据：阅读量、收藏、点赞、评论

## 🔥 今日热点内容 ({today})

*（热点内容将通过搜索API获取）*

---

备注：此报告每天早上8点自动生成。如需调整时间或内容，请告诉范大虾。"""

    return report

def send_to_feishu(report_text):
    """发送报告到飞书"""
    # 通过OpenClaw的message工具发送
    # 这个脚本将通过exec被调用，由OpenClaw处理消息发送
    print("=" * 60)
    print(report_text)
    print("=" * 60)

if __name__ == "__main__":
    report = create_daily_report()
    send_to_feishu(report)
