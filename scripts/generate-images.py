#!/usr/bin/env python3
"""Generate card illustrations using MiniMax image-01 API."""

import json
import os
import re
import time
import urllib.request
import urllib.error

API_KEY = "sk-cp-6AMb7ODqVW7sgIn3o_o4WbLmTXfupTwhUMjamMQHG2qSeZ8S87n6fQ_ESHd18Z1A3Tu6z3A9jobdptU63TqXXGIKwzncx8yaMpKO-_JM0K9C67DSxiMQ228"
API_URL = "https://api.minimaxi.com/v1/image_generation"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "images")
CARDS_JS = os.path.join(os.path.dirname(__file__), "..", "src", "data", "cards.js")

STYLE_BASE = "可爱卡通插画风格，圆润造型，大眼睛，马卡龙柔和配色，干净简洁的背景，适合4岁幼儿的童趣画风，无文字"

# Per-card prompt mapping: char -> specific scene description
CARD_PROMPTS = {
    # Level 1 - 自我/家人/身体/数字/概念
    "我": "一个可爱的小宝宝指着自己，圆圆的脸蛋，开心的表情",
    "你": "一个可爱的小宝宝用手指向前方，友善微笑的表情",
    "爸": "一个温柔的爸爸微笑着，戴着围裙，卡通风格",
    "妈": "一个温柔的妈妈微笑着抱着小熊玩偶，卡通风格",
    "人": "一个简单可爱的卡通小人站立着，圆圆的身体",
    "口": "一个可爱的卡通嘴巴张开着，粉嫩的嘴唇",
    "手": "一双可爱的卡通小手张开着，胖胖的手指",
    "脚": "一双可爱的卡通小脚丫，圆润的脚趾",
    "头": "一个可爱的卡通小宝宝的头，圆圆的大脸蛋，蓬松的头发",
    "眼": "一双可爱的卡通大眼睛，闪闪发亮，长长的睫毛",
    "耳": "一个可爱的卡通小兔子竖着大耳朵",
    "一": "一个红苹果，简单干净，数字1的概念",
    "二": "两个彩色气球飘在空中",
    "三": "三颗彩色糖果排成一排",
    "大": "一只大大的卡通大象，圆润可爱",
    "小": "一只小小的卡通蚂蚁，戴着小帽子",
    "上": "一只小鸟站在树枝上面，往上看",
    "下": "一只小猫趴在桌子下面，探出头",
    "多": "一堆五颜六色的糖果，很多很多",
    "少": "盘子里只有两颗樱桃，很少",

    # Level 2 - 家居/物品/出行/自然
    "门": "一扇可爱的卡通房门，上面有爱心门把手",
    "窗": "一扇可爱的窗户，窗外有蓝天白云和小鸟",
    "床": "一张可爱的小床，铺着粉色被子，放着小熊",
    "桌": "一张圆润的小桌子，上面放着一本书和一杯牛奶",
    "椅": "一把可爱的小椅子，上面放着小靠垫",
    "书": "一本打开的彩色绘本，上面有可爱的插图",
    "衣": "一件可爱的儿童T恤，上面有小星星图案",
    "袜": "一双可爱的彩色条纹小袜子",
    "鞋": "一双可爱的小运动鞋，系着蝴蝶结鞋带",
    "包": "一个可爱的小书包，上面有小熊图案",
    "车": "一辆可爱的卡通小汽车，圆圆的车灯像眼睛",
    "家": "一栋可爱的卡通小房子，烟囱冒着爱心烟",
    "灯": "一盏可爱的小台灯，发出温暖的黄色光芒",
    "日": "一个微笑的卡通太阳，金黄色的光芒",
    "月": "一个微笑的卡通弯月亮，戴着睡帽",
    "山": "几座圆润的卡通小山丘，绿色的草地",
    "水": "一杯清澈的水，旁边有水滴溅起",
    "火": "一团可爱的卡通小火苗，橙红色，表情友善",
    "云": "几朵胖胖的白云飘在蓝天上",
    "雨": "一朵小云在下雨，雨滴是蓝色的水珠",
    "雪": "雪花飘落在地上，一个小雪人戴着围巾",
    "花": "一朵粉色的小花，花瓣圆润，带着露珠",
    "草": "一片绿油油的小草地，草叶圆润可爱",
    "木": "一根可爱的木头，纹理简单清晰",
    "树": "一棵圆润的大树，茂密的绿色树冠",
    "天": "蓝蓝的天空，几朵白云和一个微笑的太阳",
    "地": "一片绿色的草地，上面有几朵小花",
    "里": "一个打开的宝箱，里面有玩具和星星",
    "外": "一扇打开的门，门外有阳光和花园",
    "中": "一个靶心的中间有一颗星星",

    # Level 3 - 动物/食物/动作/表情
    "猫": "一只可爱的卡通小猫咪，圆滚滚的，在喵喵叫",
    "狗": "一只可爱的卡通小狗，摇着尾巴，吐着舌头",
    "鱼": "一条可爱的卡通小金鱼，在水里游泳，有气泡",
    "鸟": "一只可爱的卡通小鸟，张开翅膀在飞",
    "兔": "一只可爱的卡通白兔子，长耳朵，在蹦跳",
    "马": "一匹可爱的卡通小马，鬃毛飘飘，在奔跑",
    "牛": "一头可爱的卡通小牛，圆圆的身体，在吃草",
    "羊": "一只可爱的卡通小绵羊，蓬松的白色毛",
    "米": "一碗白白的大米饭，冒着热气",
    "饭": "一碗可爱的米饭，上面有笑脸海苔装饰",
    "面": "一碗热腾腾的面条，筷子夹起面条",
    "菜": "一棵新鲜的绿色青菜，叶子圆润翠绿",
    "果": "一个红苹果和一个橙子，水果组合",
    "奶": "一杯白白的牛奶，旁边有一头小奶牛",
    "蛋": "一个圆圆的鸡蛋，旁边有一只小鸡仔",
    "吃": "一个可爱的宝宝在开心地吃东西，嘴巴张大",
    "喝": "一个可爱的宝宝在喝水，双手抱着杯子",
    "看": "一个可爱的宝宝睁大眼睛在看绘本",
    "听": "一个可爱的宝宝侧着头认真听声音，手放耳边",
    "说": "一个可爱的宝宝张嘴在说话，旁边有语音气泡",
    "走": "一个可爱的宝宝在走路，迈着小腿",
    "跑": "一个可爱的宝宝在开心地跑步",
    "跳": "一个可爱的宝宝在开心地跳起来",
    "坐": "一个可爱的宝宝乖乖坐在小椅子上",
    "站": "一个可爱的宝宝站得直直的，双手叉腰",
    "开": "一双小手把一本书打开",
    "关": "一扇可爱的门正在关上",
    "拿": "一个可爱的宝宝双手拿着一个玩具熊",
    "拍": "一个可爱的宝宝在拍手，双手对拍",
    "笑": "一个可爱的宝宝露出灿烂的笑脸，眼睛弯弯的",

    # Level 4 - 颜色/方位/方向/概念
    "红": "一个红红的苹果，鲜艳的红色",
    "黄": "一根黄黄的香蕉，明亮的黄色",
    "蓝": "蓝蓝的天空和大海，清澈的蓝色",
    "绿": "绿油油的小草和树叶，清新的绿色",
    "白": "白白的云朵和小兔子，纯净的白色",
    "黑": "一只黑色的小猫咪，毛茸茸的黑色",
    "前": "一只小鸭子走在队伍最前面",
    "后": "一只小猫躲在沙发后面探头",
    "左": "一个可爱的箭头指向左边，旁边有小星星",
    "右": "一个可爱的箭头指向右边，旁边有小星星",
    "来": "一个可爱的宝宝张开双手朝前走来",
    "去": "一个可爱的宝宝背着小书包往前走",
    "出": "一个可爱的宝宝从门里走出来",
    "回": "一个可爱的宝宝走向一栋小房子",
    "有": "一个可爱的宝宝抱着一本书，开心的样子",
    "没": "一个空空的盘子，干干净净",
    "心": "一颗大大的粉色爱心，闪闪发光",
    "好": "一个可爱的宝宝竖起大拇指",
    "宝": "一颗闪亮的宝石，周围有星星光芒",
    "乐": "一个可爱的宝宝在开心地跳舞，周围有音符",
}


def parse_cards():
    with open(CARDS_JS, "r", encoding="utf-8") as f:
        content = f.read()
    cards = []
    pattern = r"\{\s*char:\s*'([^']+)'"
    for m in re.finditer(pattern, content):
        cards.append(m.group(1))
    return cards


def generate_image(char):
    output_path = os.path.join(OUTPUT_DIR, f"{char}.webp")
    if os.path.exists(output_path) and os.path.getsize(output_path) > 1000:
        print(f"  skip {char} (exists)")
        return True

    scene = CARD_PROMPTS.get(char, f"可爱的卡通{char}的概念插画")
    prompt = f"{scene}，{STYLE_BASE}"

    data = json.dumps({
        "model": "image-01",
        "prompt": prompt,
        "aspect_ratio": "1:1",
        "n": 1,
        "response_format": "url",
    }).encode("utf-8")

    req = urllib.request.Request(API_URL, data=data, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {API_KEY}")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))

        if result.get("base_resp", {}).get("status_code") != 0:
            msg = result.get("base_resp", {}).get("status_msg", "unknown")
            print(f"  FAIL {char}: {msg}")
            return False

        image_url = result["data"]["image_urls"][0]

        # Download image
        urllib.request.urlretrieve(image_url, output_path)
        size_kb = os.path.getsize(output_path) // 1024
        print(f"  done {char} ({size_kb}KB)")
        return True

    except Exception as e:
        print(f"  ERROR {char}: {e}")
        return False


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    chars = parse_cards()
    print(f"Found {len(chars)} cards, generating images...")
    print(f"Output: {OUTPUT_DIR}\n")

    success = 0
    failed = []

    for i, char in enumerate(chars):
        print(f"[{i+1}/{len(chars)}] {char}")
        if generate_image(char):
            success += 1
        else:
            failed.append(char)
        # Rate limit: small delay between requests
        time.sleep(0.5)

    print(f"\n=== Done! {success}/{len(chars)} succeeded ===")
    if failed:
        print(f"Failed: {' '.join(failed)}")


if __name__ == "__main__":
    main()
