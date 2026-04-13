#!/usr/bin/env python3
"""Test: generate 10 card illustrations using MiniMax image-01 API."""

import json
import os
import time
import urllib.request

API_KEY = "sk-cp-6AMb7ODqVW7sgIn3o_o4WbLmTXfupTwhUMjamMQHG2qSeZ8S87n6fQ_ESHd18Z1A3Tu6z3A9jobdptU63TqXXGIKwzncx8yaMpKO-_JM0K9C67DSxiMQ228"
API_URL = "https://api.minimaxi.com/v1/image_generation"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "images")

# 统一风格后缀：确保所有图一致
STYLE = "儿童绘本插画风格，圆润简洁的造型，马卡龙柔和配色，干净的纯色背景，没有任何文字和汉字，适合4岁幼儿认知"

# 10张测试：每张 prompt 的核心是让宝宝看到图就能联想到这个字的意思
TEST_CARDS = [
    ("我", "一个可爱的小宝宝用手指着自己的胸口，圆脸大眼，表情自豪开心，整个画面的重心就是'这是我'的感觉"),
    ("猫", "一只胖嘟嘟的小猫咪正面蹲坐着，大大的圆眼睛，粉色小鼻子，短短的小尾巴微微翘起，让人一看就知道这是猫"),
    ("大", "一头圆滚滚的大象占据画面大部分空间，旁边站着一只很小的蚂蚁做对比，一大一小非常直观"),
    ("水", "一杯清澈透明的水正在倒入杯中，水花溅起，晶莹的水珠，让人一看就想到水"),
    ("花", "一朵盛开的粉色小花，花瓣饱满圆润，绿色的茎和叶子，旁边有一只小蝴蝶"),
    ("吃", "一个可爱的宝宝坐在餐椅上，嘴巴张大正在吃一口米饭，腮帮子鼓鼓的，很享受的表情"),
    ("红", "画面中央一个又大又圆的红苹果，鲜艳夺目的红色，旁边有红色的小爱心点缀，整个画面以红色为主题"),
    ("笑", "一个可爱宝宝的大特写脸庞，眼睛弯成月牙，嘴巴咧开露出笑容，整个画面充满快乐的氛围"),
    ("门", "一扇微微打开的彩色房门，门缝里透出温暖的光线，门把手是圆圆的，让人一看就知道是一扇门"),
    ("鱼", "一条橙色的小金鱼在清澈的水中游泳，嘴巴一张一合吐着小泡泡，鱼鳍轻轻摆动"),
]


def generate_image(char, scene):
    output_path = os.path.join(OUTPUT_DIR, f"{char}.webp")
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
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))

        if result.get("base_resp", {}).get("status_code") != 0:
            msg = result.get("base_resp", {}).get("status_msg", "unknown")
            print(f"  FAIL: {msg}")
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
    print(f"Generating 10 test images...\n")

    for i, (char, scene) in enumerate(TEST_CARDS):
        print(f"[{i+1}/10] {char}")
        generate_image(char, scene)
        time.sleep(0.5)

    print(f"\nDone! Check {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
