from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import random

app = FastAPI(title="用户地区分布大屏")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

REGIONS = ["华北", "华东", "华南", "华中", "西南", "西北", "东北"]

BASE_USERS = {
    "华北": 120000,
    "华东": 210000,
    "华南": 185000,
    "华中": 95000,
    "西南": 78000,
    "西北": 42000,
    "东北": 63000,
}

CITIES = {
    "华北": ["北京", "天津", "石家庄", "太原", "呼和浩特"],
    "华东": ["上海", "南京", "杭州", "合肥", "济南", "福州"],
    "华南": ["广州", "深圳", "南宁", "海口", "珠海"],
    "华中": ["武汉", "长沙", "郑州", "南昌"],
    "西南": ["成都", "重庆", "贵阳", "昆明", "拉萨"],
    "西北": ["西安", "兰州", "西宁", "银川", "乌鲁木齐"],
    "东北": ["沈阳", "长春", "哈尔滨", "大连"],
}


@app.get("/api/regions")
def get_regions():
    data = []
    for region in REGIONS:
        base = BASE_USERS[region]
        fluctuation = random.randint(-5000, 5000)
        total = base + fluctuation
        data.append({"region": region, "users": total})
    return {"code": 0, "data": data}


@app.get("/api/cities/{region}")
def get_cities(region: str):
    if region not in CITIES:
        return {"code": 1, "message": "地区不存在", "data": []}
    cities = CITIES[region]
    base = BASE_USERS.get(region, 50000)
    data = []
    for city in cities:
        users = int(base / len(cities) * random.uniform(0.6, 1.4))
        data.append({"city": city, "users": users})
    data.sort(key=lambda x: x["users"], reverse=True)
    return {"code": 0, "data": data, "region": region}


@app.get("/api/trend")
def get_trend():
    months = ["1月", "2月", "3月", "4月", "5月", "6月",
              "7月", "8月", "9月", "10月", "11月", "12月"]
    data = {}
    for region in REGIONS:
        base = BASE_USERS[region]
        series = []
        current = int(base * 0.7)
        for _ in months:
            current = int(current * random.uniform(1.0, 1.08))
            series.append(current)
        data[region] = series
    return {"code": 0, "months": months, "data": data}


@app.get("/api/summary")
def get_summary():
    total = sum(BASE_USERS.values()) + random.randint(-10000, 10000)
    active_rate = round(random.uniform(0.62, 0.78), 4)
    new_today = random.randint(3200, 5800)
    return {
        "code": 0,
        "data": {
            "total_users": total,
            "active_rate": active_rate,
            "new_today": new_today,
            "regions": len(REGIONS),
        }
    }


app.mount("/", StaticFiles(directory="../frontend", html=True), name="frontend")
