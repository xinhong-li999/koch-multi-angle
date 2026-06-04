# 二阶科赫曲线生成器 (2nd-Order Koch Curve Generator)

**5 个独立缩进角度** — 探索传统固定 60° 科赫曲线之外的无限可能。

[🌐 **在线交互式生成器**](https://xinhong-li999.github.io/koch-curve-generator/) (GitHub Pages)

---

## 核心思想

传统科赫曲线每层使用**固定的 60°** 缩进角。本工具允许你**独立控制每一段**的缩进角度：

```
θ₀ — 1阶中间大三角的 apex 角
θ₁ — 2阶左臂段 A→P₁
θ₂ — 2阶左三角边 P₁→C
θ₃ — 2阶右三角边 C→P₂
θ₄ — 2阶右臂段 P₂→B
```

θ → 0° 产生极高尖峰 | θ = 60° 标准 Koch | θ → 180° 趋近直线

## 使用方式

### 🌐 交互式浏览器工具

打开 [index.html](index.html) 或访问 [GitHub Pages](https://xinhong-li999.github.io/koch-curve-generator/)：
- 5 个颜色编码滑块实时调整角度
- 滚轮缩放 + 拖拽平移
- 8 个预设配置一键切换
- 曲线总长实时计算

### 🐍 Python 模块

```python
from koch_geometry import koch_curve_2nd_order_2d, total_curve_length

# 标准 Koch（全 60°）
pts = koch_curve_2nd_order_2d(30, 60, 60, 60, 60, 60)
# → (17, 2) 顶点数组

# 不对称探索
pts = koch_curve_2nd_order_2d(30, 80, 40, 70, 30, 60)

# 计算总长
total = total_curve_length(30, 80, 40, 70, 30, 60)
print(f"长度比: {total/30:.4f}")
```

**零依赖**（numpy 可选，自动检测并优化）：

```bash
pip install numpy  # 可选，启用向量化加速
python koch_geometry.py  # 运行演示
```

## API 参考

### `koch_segment(p_start, p_end, theta_deg=60, scale_factor=1.0)`

对单个线段执行一次 Koch 迭代。返回 5 个点定义 4 个子段。

### `koch_curve_2nd_order(length, theta0..theta4, direction?, start_point?)`

生成二阶 Koch 曲线，5 个独立角度。返回 17 个顶点（16 段 = 4²）。

### `total_curve_length(base_length, theta0..theta4)`

解析计算曲线总长度。

### `segment_length_ratio(theta_deg)`

单次 Koch 迭代的长度乘数。θ=60° → 4/3。

## 数学原理

对长度为 L 的线段，以 apex 角 θ 进行一次 Koch 迭代：

```
等腰三角形 P₁-C-P₂：
  - 底边 P₁P₂ = L/3
  - 顶点角 ∠P₁CP₂ = θ
  - 两腰 CP₁ = CP₂ = (L/6) / sin(θ/2)
  - 高度 h = (L/6) · cot(θ/2)
```

四段新长度：`L/3, (L·sin(θ/2)·2/3), (L·sin(θ/2)·2/3), L/3`

总长乘数：`(2 + 4·sin(θ/2)) / 3`

## 预设探索

| 配置 | θ₀ | θ₁ | θ₂ | θ₃ | θ₄ | 效果 |
|------|----|----|----|----|----|------|
| 标准 Koch | 60 | 60 | 60 | 60 | 60 | 经典雪花曲线 |
| 尖峰三角 | 40 | 80 | 80 | 80 | 80 | 高耸中心 + 平坦次级 |
| 宽峰+尖臂 | 120 | 40 | 120 | 120 | 40 | 宽中心 + 尖锐侧臂 |
| 全直角 | 90 | 90 | 90 | 90 | 90 | 直角美学 |
| 近直线 | 179 | 179 | 60 | 60 | 179 | 几乎平坦的边缘 |

## 应用场景

- 🎨 **分形艺术** — 探索非常规 Koch 变体的视觉美感
- 📡 **天线设计** — Koch 分形天线中不同缩进角影响谐振频率和带宽
- 📐 **数学教育** — 直观理解分形维度与角度参数的关系
- 🧪 **参数化研究** — 5 维参数空间的系统探索

## 项目结构

```
koch-curve-generator/
├── index.html          # 交互式 Web 生成器
├── koch_geometry.py    # 独立 Python 模块（numpy 可选）
└── README.md
```

## License

MIT — 自由使用、修改、分发。
