# panpan0001

一个使用 Python 标准库实现的网页版 Hello World 示例，不需要安装任何第三方依赖。

## 本地运行

要求 Python 3.9 或更高版本。

```powershell
python app.py
```

然后打开浏览器访问 <http://127.0.0.1:8000>。

如果要换一个端口：

```powershell
python app.py --port 8080
```

## 部署到 Render

仓库已经包含 `requirements.txt` 和 `render.yaml`，可以直接用 Render 的 Blueprint 部署。

1. 登录 Render，点击 **New → Blueprint**，连接并选择本仓库。
2. Render 会按 `render.yaml` 创建 Web Service，启动命令为 `python app.py`。
3. 部署完成后，在服务的 **Settings → Custom Domains** 添加 `lvpanpan.com` 和 `www.lvpanpan.com`。
4. 按 Render 页面给出的 DNS 记录，到域名当前的 DNS 服务商添加解析。
5. 等待 Render 自动签发 HTTPS 证书。

应用会读取 `PORT` 环境变量；在 Render 上会自动监听 `0.0.0.0`。

## 文件

- `app.py`：HTTP 服务和 Hello World 页面
- `requirements.txt`：Python 依赖声明（当前无第三方依赖）
- `render.yaml`：Render Blueprint 部署配置
- `README.md`：项目说明
