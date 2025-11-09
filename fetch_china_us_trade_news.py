import os
from datetime import datetime, timedelta

# 创建HTML内容
html_content = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>中美贸易关键新闻 - {}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            text-align: center;
            border-bottom: 2px solid #007cba;
            padding-bottom: 10px;
        }}
        .news-item {{
            margin: 20px 0;
            padding: 15px;
            border-left: 3px solid #007cba;
            background-color: #f9f9f9;
        }}
        .news-title {{
            font-size: 18px;
            font-weight: bold;
            color: #007cba;
            margin-bottom: 5px;
        }}
        .news-snippet {{
            color: #666;
            line-height: 1.5;
        }}
        .news-date {{
            color: #999;
            font-size: 14px;
            margin-top: 5px;
        }}
        .footer {{
            text-align: center;
            margin-top: 30px;
            color: #999;
            font-size: 12px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>中美贸易关键新闻</h1>
        <p style="text-align:center;color:#666;">时间范围：2025年11月2日 - 2025年11月9日</p>
        
        <div class="news-item">
            <div class="news-title">中美贸易协议细节公布</div>
            <div class="news-snippet">根据白宫发布的新闻稿，这项协议于本周在韩国釜山举行的双边会谈中最终敲定，文本标题名为《情况说明：特朗普与中国达成经贸关系协议》。美方将为缓解芬太尼问题调整对华关税措施：自2025年11月10日起，将针对中国进口商品加征的复合关税税率下调10%。</div>
            <div class="news-date">2025-11-04</div>
        </div>
        
        <div class="news-item">
            <div class="news-title">中国承诺采购美国大豆</div>
            <div class="news-snippet">北京德润林2025年11月6日消息：周四，芝加哥期货交易所（CBOT）大豆期货收盘温和上涨，反映了中国方面确认将下调对美国部分产品关税，这使得市场再次关注中美贸易休战协议。中国正式宣布暂停部分美国产品的报复性关税一年，并自11月10日起下调部分农产品关税。</div>
            <div class="news-date">2025-11-06</div>
        </div>
        
        <div class="news-item">
            <div class="news-title">中美将相互支持办好2026年APEC和G20会议</div>
            <div class="news-snippet">2025年11月3日，中国驻美国大使谢锋在美中贸易全国委员会2025年度中国运营大会交流晚宴上致辞表示，中美可以也应该共同展现大国担当，携手多办一些有利于两国和世界的大事、实事、好事。2026年，中美将分别主办亚太经合组织领导人非正式会议、二十国集团领导人峰会。</div>
            <div class="news-date">2025-11-04</div>
        </div>
        
        <div class="news-item">
            <div class="news-title">商务部调整对美实体措施</div>
            <div class="news-snippet">商务部表示，为落实中美吉隆坡经贸磋商共识，中方决定自2025年11月10日起，对第13号公告的15家美国实体停止相关措施；对第21号公告的16家美国实体继续暂停相关措施1年。</div>
            <div class="news-date">2025-11-06</div>
        </div>
        
        <div class="news-item">
            <div class="news-title">美豆创15个月新高 中国继续采购</div>
            <div class="news-snippet">北京德润林2025年11月1日消息：周五，芝加哥期货交易所（CBOT）大豆期货收盘温和上涨，创下15个月新高，也创下近五年来的最大月度涨幅，主要受到对华出口复苏的提振。据报道，在中美贸易谈判结束后，中国至少又购买了四船美国大豆，总计约920万蒲式耳。</div>
            <div class="news-date">2025-11-03</div>
        </div>
        
        <div class="news-item">
            <div class="news-title">郭正亮评中美贸易格局</div>
            <div class="news-snippet">2025年11月中美会谈落幕之际，台湾时事评论员郭正亮表示，美国发起的科技战与贸易战已难以为继，"中升美降"的格局已然确定。贸易战非但未能压制中国出口，反而倒逼中国大陆加速开拓多元市场，降低对美依赖。</div>
            <div class="news-date">2025-11-03</div>
        </div>

        <div class="footer">
            <p>新闻整理时间：{}<br>
            数据来源：网络公开信息整理</p>
        </div>
    </div>
</body>
</html>
'''.format(datetime.now().strftime('%Y-%m-%d'), datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

# 保存HTML文件到D盘news文件夹
file_path = r'D:\news\china_us_trade_news.html'
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"新闻已成功保存到: {file_path}")