import os
import zipfile

# 创建临时文件夹
os.makedirs('/mnt/data/cokay_website/images', exist_ok=True)

# HTML 文件内容示例（占位，可按之前提供的模板替换）
html_files = {
    'index.html': '<html><head><title>首页 - 长江万里纺织有限公司</title></head><body><h1>首页</h1></body></html>',
    'products.html': '<html><head><title>产品 - 长江万里服饰</title></head><body><h1>产品页</h1></body></html>',
    'news.html': '<html><head><title>新闻 - 长江万里服饰</title></head><body><h1>新闻动态</h1></body></html>',
    'contact.html': '<html><head><title>联系我们 - 长江万里服饰</title></head><body><h1>联系我们</h1></body></html>'
}

# 创建 HTML 文件
for filename, content in html_files.items():
    with open(f'/mnt/data/cokay_website/{filename}', 'w', encoding='utf-8') as f:
        f.write(content)

# 创建图片占位文件
image_names = ['carousel1.jpg','carousel2.jpg','carousel3.jpg','product1.jpg','product2.jpg','product3.jpg','product4.jpg','case1.jpg','case2.jpg','case3.jpg','case4.jpg']
for img in image_names:
    with open(f'/mnt/data/cokay_website/images/{img}', 'w') as f:
        f.write('占位图')

# 生成 ZIP 文件
zipf = zipfile.ZipFile('/mnt/data/cokay_website.zip', 'w', zipfile.ZIP_DEFLATED)
for root, dirs, files in os.walk('/mnt/data/cokay_website'):
    for file in files:
        zipf.write(os.path.join(root, file), os.path.relpath(os.path.join(root, file), '/mnt/data/cokay_website'))
zipf.close()
