# -*- coding: utf-8 -*-
import os
import shutil
import sys

# 设置UTF-8编码
sys.stdout.reconfigure(encoding='utf-8') if hasattr(sys.stdout, 'reconfigure') else None

# 创建News文件夹
news_dir = r"D:\News"
if not os.path.exists(news_dir):
    os.makedirs(news_dir)
    print(f"已创建文件夹: {news_dir}")

# 要移动的文件列表
files_to_move = [
    "中美贸易最新信息.html",
    "中美贸易一周关键信息.html",
    "中美贸易一周关键新闻_2025.html"
]

# 移动文件
moved_count = 0
for filename in files_to_move:
    source = os.path.join("D:\\", filename)
    destination = os.path.join(news_dir, filename)
    
    if os.path.exists(source):
        try:
            shutil.move(source, destination)
            print(f"[OK] 已移动: {filename}")
            moved_count += 1
        except Exception as e:
            print(f"[FAIL] 移动失败 {filename}: {e}")
    else:
        print(f"[NOT FOUND] 文件不存在: {filename}")

print(f"\n总共移动了 {moved_count} 个文件")

# 列出News文件夹中的文件
print("\nNews文件夹中的文件:")
if os.path.exists(news_dir):
    files_in_news = [f for f in os.listdir(news_dir) if f.endswith('.html')]
    if files_in_news:
        for f in files_in_news:
            print(f"  - {f}")
    else:
        print("  (空)")
