#!/usr/bin/env python3
"""Generate all card illustrations using MiniMax image-01 API. Skips existing files."""

import json
import os
import re
import time
import urllib.request

API_KEY = "sk-cp-6AMb7ODqVW7sgIn3o_o4WbLmTXfupTwhUMjamMQHG2qSeZ8S87n6fQ_ESHd18Z1A3Tu6z3A9jobdptU63TqXXGIKwzncx8yaMpKO-_JM0K9C67DSxiMQ228"
API_URL = "https://api.minimaxi.com/v1/image_generation"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "images")
CARDS_JS = os.path.join(os.path.dirname(__file__), "..", "src", "data", "cards.js")

STYLE = "儿童绘本插画风格，圆润简洁的造型，马卡龙柔和配色，干净的纯色背景，没有任何文字和汉字，适合4岁幼儿认知"

PROMPTS = {
    # Level 1
    "我": "一个可爱的小宝宝用手指着自己的胸口，圆脸大眼，表情自豪开心，整个画面的重心就是'这是我'的感觉",
    "你": "一个可爱的小宝宝微笑着用手指向前方，像是在说'就是你呀'",
    "爸": "一个温柔的爸爸蹲下来张开双臂，准备抱孩子，脸上是温暖的笑容",
    "妈": "一个温柔的妈妈微笑着低头看，头发柔软，脸上满是爱意",
    "人": "一个简单可爱的卡通小人正面站着，圆圆的头和身体，招手打招呼",
    "口": "一个可爱的卡通小朋友张大嘴巴'啊'的样子，嘴巴是画面的重点",
    "手": "一个可爱的小宝宝开心地举起一只小手挥手打招呼，画面简洁只突出挥手动作",
    "脚": "一双可爱圆润的小脚丫，脚趾头胖嘟嘟的，踩在软软的地毯上",
    "头": "一个可爱宝宝的圆圆脑袋，蓬松柔软的头发，两只手摸着自己的头",
    "眼": "一双又大又亮的卡通眼睛特写，闪闪发光像星星，长长的睫毛",
    "耳": "一个可爱的宝宝侧着头，一只圆圆的耳朵特别突出，手放在耳边做倾听动作",
    "一": "一个又大又红的苹果放在桌上，只有一个，干净简洁",
    "二": "两个彩色气球飘在空中，一个粉色一个蓝色",
    "三": "三颗不同颜色的糖果排成一排，圆圆的很诱人",
    "大": "一头圆滚滚的大象占据画面大部分空间，旁边站着一只很小的蚂蚁做对比，一大一小非常直观",
    "小": "一只小小的蚂蚁站在一片大叶子上面，显得格外小巧可爱",
    "上": "一只小鸟站在树枝的上面，箭头朝上的感觉，画面重心在上方",
    "下": "一只小猫蹲在桌子下面，好奇地往上看，画面重心在下方",
    "多": "满满一盘五颜六色的糖果，数量特别多，堆成小山",
    "少": "一个大盘子里只有孤零零两颗樱桃，很少很少",

    # Level 2
    "门": "一扇微微打开的彩色房门，门缝里透出温暖的光线，门把手是圆圆的，让人一看就知道是一扇门",
    "窗": "一扇可爱的窗户，窗框是木质的，窗外可以看到蓝天白云和一只小鸟",
    "床": "一张可爱的儿童小床，铺着柔软的粉色被子，枕头上放着一只小熊玩偶",
    "桌": "一张圆润的小木桌，上面放着一杯牛奶和一本翻开的绘本",
    "椅": "一把可爱的儿童小椅子，上面放着一个软软的靠垫",
    "书": "一本打开的彩色绘本，书页上有可爱的动物插图",
    "衣": "一件挂在衣架上的可爱儿童T恤，上面有小星星图案",
    "袜": "一双可爱的彩色条纹短袜，整齐地放在一起",
    "鞋": "一双小巧的儿童运动鞋，有可爱的魔术贴",
    "包": "一个可爱的小书包，圆圆的，上面有小熊的脸",
    "车": "一辆圆圆的卡通小汽车，车灯像两只大眼睛，在路上开着",
    "家": "一栋温馨的小房子，有红色屋顶，窗户透出暖黄色的灯光，烟囱冒着小烟",
    "灯": "一盏亮着的小台灯，发出温暖的黄色光芒，周围有小光点",
    "日": "一个笑眯眯的卡通太阳，金黄色圆脸，散发出温暖的光线",
    "月": "一个弯弯的卡通月亮挂在深蓝色的夜空中，旁边有几颗小星星",
    "山": "几座圆润的绿色小山丘，一座比一座高，山上有小树",
    "水": "一杯清澈透明的水正在倒入杯中，水花溅起，晶莹的水珠，让人一看就想到水",
    "火": "一团可爱的卡通小火苗，橙红色渐变，表情友善不吓人",
    "云": "几朵白白胖胖的云飘在蓝天上，像棉花糖一样蓬松",
    "雨": "一朵灰色小云在下雨，蓝色的雨滴一颗颗落下来，地上有水花",
    "雪": "白色雪花纷纷飘落，地上有一个戴着红围巾的小雪人",
    "花": "一朵盛开的粉色小花，花瓣饱满圆润，绿色的茎和叶子，旁边有一只小蝴蝶",
    "草": "一片绿油油的小草地，草叶圆润嫩绿，像是刚发芽的样子",
    "木": "一截圆润的木头，能看到年轮的截面，旁边有小木屑",
    "树": "一棵圆润茂密的大树，树冠像一个大大的绿色球，树干粗壮",
    "天": "蓝蓝的天空占满画面，几朵白云和一个微笑的太阳",
    "地": "一片绿色的草地特写，上面有几朵小野花和一只小瓢虫",
    "里": "一个打开的宝箱，里面装满了玩具和星星，发出光芒",
    "外": "一扇打开的门，门外是阳光明媚的花园，有蝴蝶飞舞",
    "中": "三个彩色球排成一排，中间那个特别大特别亮，强调'中间'的概念",

    # Level 3 - 动物
    "猫": "一只胖嘟嘟的小猫咪正面蹲坐着，大大的圆眼睛，粉色小鼻子，短短的小尾巴微微翘起，让人一看就知道这是猫",
    "狗": "一只可爱的小狗摇着尾巴，吐着粉色舌头，耳朵耷拉着，表情忠诚开心",
    "鱼": "一条橙色的小金鱼在清澈的水中游泳，嘴巴一张一合吐着小泡泡，鱼鳍轻轻摆动",
    "鸟": "一只圆滚滚的小鸟站在树枝上，张开小嘴在唱歌，翅膀微微展开",
    "兔": "一只白色小兔子竖着长长的耳朵，红红的眼睛，在草地上蹦跳",
    "马": "一匹小马驹在草地上奔跑，鬃毛飘起来，四条腿在动",
    "牛": "一头可爱的小奶牛，身上有黑白花纹，低头在吃草",
    "羊": "一只白色小绵羊，身上的毛像云朵一样蓬松卷曲",

    # Level 3 - 食物
    "米": "一碗白白的大米饭，冒着热气，米粒圆润饱满",
    "饭": "一碗热腾腾的米饭配上筷子，碗是可爱的卡通碗",
    "面": "一碗热气腾腾的面条，筷子夹着长长的面条举起来",
    "菜": "一棵新鲜翠绿的青菜，叶子圆润水灵，带着小水珠",
    "果": "一个红苹果和一根黄香蕉和一个橙子组合在一起，水果大集合",
    "奶": "一杯白白的牛奶倒在玻璃杯里，旁边溅出一滴奶花",
    "蛋": "一个光滑圆润的鸡蛋，旁边有一只刚破壳的小黄鸡仔",

    # Level 3 - 动作
    "吃": "一个可爱的宝宝坐在餐椅上，嘴巴张大正在吃一口米饭，腮帮子鼓鼓的，很享受的表情",
    "喝": "一个可爱的宝宝双手捧着杯子在喝水，嘴巴贴着杯口",
    "看": "一个可爱的宝宝趴在桌上，睁大好奇的眼睛在看一本绘本",
    "听": "一个可爱的宝宝闭着眼睛侧着头，手放在耳朵旁边认真听",
    "说": "一个可爱的宝宝张着嘴在说话，旁边有彩色的语音气泡",
    "走": "一个可爱的宝宝迈着小腿在走路，一步一步的，很认真",
    "跑": "一个可爱的宝宝在开心地跑步，头发被风吹起来",
    "跳": "一个可爱的宝宝双脚离地跳起来，双手举高，表情兴奋",
    "坐": "一个可爱的宝宝乖乖端正地坐在小椅子上，双手放膝盖",
    "站": "一个可爱的宝宝挺胸站得直直的，双手叉腰很神气",
    "开": "一双小手正在把一本书翻开，书页展开的瞬间",
    "关": "一双小手正在把一扇小门推上关好",
    "拿": "一个可爱的宝宝双手举着一只毛绒玩具熊，很珍惜的样子",
    "拍": "一个可爱的宝宝双手合在一起拍手，手掌之间有小星星",
    "笑": "一个可爱宝宝的大特写脸庞，眼睛弯成月牙，嘴巴咧开露出笑容，整个画面充满快乐的氛围",

    # Level 4 - 颜色
    "红": "画面中央一个又大又圆的红苹果，鲜艳夺目的红色，旁边有红色的小爱心点缀，整个画面以红色为主题",
    "黄": "一根弯弯的黄色大香蕉，明亮温暖的黄色，旁边有黄色的小星星",
    "蓝": "蓝蓝的天空和蓝蓝的大海连在一起，一望无际的蓝色",
    "绿": "一大片绿油油的草地和绿色的树叶，清新自然的绿色世界",
    "白": "白白的云朵和白色的小兔子在一起，纯净洁白的画面",
    "黑": "一只黑色的小猫咪蹲坐着，毛茸茸圆滚滚，黑色但很可爱不吓人",

    # Level 4 - 方位/方向
    "前": "一只小鸭子走在队伍最前面，后面跟着几只小鸭子排成一排",
    "后": "一只小猫躲在沙发后面，只露出圆圆的脑袋和两只耳朵",
    "左": "一个可爱的小手掌举起来，画面偏左，旁边有可爱的左方向箭头",
    "右": "一个可爱的小手掌举起来，画面偏右，旁边有可爱的右方向箭头",
    "来": "一个可爱的宝宝张开双臂朝前走来，表情期待开心",
    "去": "一个可爱的宝宝背着小书包从背面走向远方的小路",
    "出": "一个可爱的宝宝从门里迈步走出来，门框形成一个框",
    "回": "一个可爱的宝宝走向一栋温暖的小房子，房子窗户亮着灯",

    # Level 4 - 概念
    "有": "一个可爱的宝宝开心地抱着一本书和一只玩具熊，怀里满满的",
    "没": "一个空空的盘子放在桌上，干干净净什么都没有",
    "心": "一颗大大的粉红色爱心，闪闪发光，周围有小星星和光点",
    "好": "一个可爱的宝宝开心地竖起大拇指，表情赞许",
    "宝": "一颗闪亮的彩色宝石，周围散发着星星点点的光芒",
    "乐": "一个可爱的宝宝在开心地跳舞，周围飘着彩色音符和气球",
}


def parse_cards():
    with open(CARDS_JS, "r", encoding="utf-8") as f:
        content = f.read()
    chars = []
    for m in re.finditer(r"\{\s*char:\s*'([^']+)'", content):
        chars.append(m.group(1))
    return chars


def generate_image(char):
    output_path = os.path.join(OUTPUT_DIR, f"{char}.webp")
    if os.path.exists(output_path) and os.path.getsize(output_path) > 5000:
        print(f"  skip (exists)")
        return True

    scene = PROMPTS.get(char, f"可爱的卡通'{char}'的概念插画")
    prompt = f"{scene}，{STYLE}"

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
        with urllib.request.urlopen(req, timeout=60) as resp:
            result = json.loads(resp.read().decode("utf-8"))

        status = result.get("base_resp", {}).get("status_code")
        if status != 0:
            msg = result.get("base_resp", {}).get("status_msg", "unknown")
            print(f"  FAIL: [{status}] {msg}")
            return False

        image_url = result["data"]["image_urls"][0]
        urllib.request.urlretrieve(image_url, output_path)
        size_kb = os.path.getsize(output_path) // 1024
        print(f"  done ({size_kb}KB)")
        return True

    except Exception as e:
        print(f"  ERROR: {e}")
        return False


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    chars = parse_cards()
    print(f"Found {len(chars)} cards, generating images (skipping existing)...\n")

    success = 0
    skipped = 0
    failed = []

    for i, char in enumerate(chars):
        output_path = os.path.join(OUTPUT_DIR, f"{char}.webp")
        exists = os.path.exists(output_path) and os.path.getsize(output_path) > 5000
        print(f"[{i+1}/{len(chars)}] {char}", end=" ")

        if exists:
            print("  skip (exists)")
            skipped += 1
            success += 1
            continue

        if generate_image(char):
            success += 1
        else:
            failed.append(char)

        time.sleep(1)

    print(f"\n=== Done! {success}/{len(chars)} total ({skipped} skipped) ===")
    if failed:
        print(f"Failed ({len(failed)}): {' '.join(failed)}")


if __name__ == "__main__":
    main()
