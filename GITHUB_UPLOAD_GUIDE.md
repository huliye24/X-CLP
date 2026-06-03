# X-CLP GitHub 上传指南

## 1. 解压项目

将 `X-CLP.zip` 解压到本地，得到 `X-CLP/` 文件夹。

## 2. 初始化 Git

```bash
cd X-CLP
git init
git add .
git commit -m "Initial commit: X-CLP protocol v0.1"
```

## 3. 在 GitHub 创建仓库

仓库名建议使用：

```text
X-CLP
```

简介可以写：

```text
XuanZhen Code Life Protocol: turning fast code into living engineering assets.
```

## 4. 推送到 GitHub

将下面的地址替换为你的 GitHub 仓库地址：

```bash
git remote add origin https://github.com/huliye24/X-CLP.git
git branch -M main
git push -u origin main
```

## 5. 本地测试

```bash
pip install -e .
xclp report examples/xclp.config.yaml --output report.md
xclp gate examples/xclp.config.yaml --min-score 20
xclp audit . --output audit_report.md
```

## 6. 后续路线

v0.1 是协议原型。下一步可以增加：

- 多语言静态分析
- GitHub PR 评论机器人
- AEP/NEM 自动 Gate 报告
- JSON 报告输出
- VS Code 插件
- 具体项目的工程质量接入
