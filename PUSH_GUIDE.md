# 推送 GitHub 指南

## 当前状态 ✅
- 本地仓库: `C:\Users\Administrator\koch-multi-angle\`
- 已有 1 个 commit: "🚀 Initial commit: 二阶科赫曲线生成器"
- 3 个文件: `index.html`, `koch_geometry.py`, `README.md`

## 推送步骤

### 1. 在 GitHub 上创建仓库
打开 https://github.com/xinhong-li999 → "New repository" →
- Repository name: `koch-multi-angle`
- Description: 二阶科赫曲线生成器 — 5个独立缩进角度控制
- Public ✓
- **不要**勾选 "Add a README file"（已有）
- 点击 "Create repository"

### 2. 推送代码
```bash
cd C:\Users\Administrator\koch-multi-angle
git remote add origin https://github.com/xinhong-li999/koch-multi-angle.git
git branch -M main
git push -u origin main
```

### 3. （可选）启用 GitHub Pages
在仓库 Settings → Pages →
- Source: "Deploy from a branch"
- Branch: `main`, `/ (root)`
- Save

然后访问 https://xinhong-li999.github.io/koch-multi-angle/ 即可在线使用！

---

## 代理配置（如果需要）
```bash
git config --global http.proxy http://127.0.0.1:7890
git config --global https.proxy http://127.0.0.1:7890
```

## 后续更新
```bash
cd C:\Users\Administrator\koch-multi-angle
git add -A
git commit -m "描述你的改动"
git push
```
