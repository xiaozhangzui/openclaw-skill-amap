#!/usr/bin/env python3
import sys
import json
import os
import requests

# 读取高德API Key
def get_amap_key():
    try:
        with open(os.path.expanduser("~/.amap_key"), "r") as f:
            return f.read().strip()
    except:
        print("❌ 未配置高德API Key，请先将Key写入~/.amap_key文件")
        sys.exit(1)

API_KEY = get_amap_key()
API_URL = "https://restapi.amap.com/v3"

def get_weather(city):
    """查询天气"""
    # 先获取城市adcode
    geo_url = f"{API_URL}/geocode/geo?address={city}&key={API_KEY}"
    geo_resp = requests.get(geo_url, timeout=10).json()
    
    if geo_resp['status'] != '1' or len(geo_resp['geocodes']) == 0:
        print(f"❌ 未找到城市：{city}")
        return
    
    adcode = geo_resp['geocodes'][0]['adcode']
    
    # 查询天气
    weather_url = f"{API_URL}/weather/weatherInfo?city={adcode}&key={API_KEY}&extensions=base"
    weather_resp = requests.get(weather_url, timeout=10).json()
    
    if weather_resp['status'] != '1':
        print(f"❌ 查询天气失败：{weather_resp.get('info', '未知错误')}")
        return
    
    live = weather_resp['lives'][0]
    
    print(f"🌤️  {city} 实时天气")
    print("="*40)
    print(f"温度：{live['temperature']}℃")
    print(f"天气：{live['weather']}")
    print(f"风向：{live['winddirection']}风 {live['windpower']}级")
    print(f"湿度：{live['humidity']}%")
    print(f"数据更新时间：{live['reporttime']}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "weather":
        get_weather(sys.argv[2])
    else:
        print("高德地图技能已恢复")
