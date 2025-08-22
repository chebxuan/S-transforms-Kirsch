# 量子图像边缘检测系统

本项目实现了基于量子计算的图像边缘检测算法，包括量子S-Kirsch处理器和量子Kirsch NEQR算法。系统支持批量处理多种类型的图像，并提供详细的性能评估。

## 项目结构

```
jiarukirsch/
├── quantum_s_kirsch_processor.py    # 量子S-Kirsch处理器核心算法
├── quantum_kirsch_neqr.py          # 量子Kirsch NEQR算法
├── quantum_circuit_design.py        # 量子电路设计
├── quantum_circuit_visualization.py # 量子电路可视化
├── comparison/                      # 批量处理脚本
│   ├── texture_batch_comparison.py
│   ├── sequences_batch_comparison.py
│   └── misc_batch_comparison.py
├── textures/                        # 纹理图像数据集
├── sequences/                       # 序列图像数据集
├── misc/                           # 杂项图像数据集
├── batch_results/                   # 处理结果输出
└── requirements.txt                 # 依赖包列表
```

## 核心算法

### 1. 量子S-Kirsch处理器
- **文件**: `quantum_s_kirsch_processor.py`
- **功能**: 实现量子S变换预处理 + 量子Kirsch边缘检测
- **特点**: 
  - 量子编码/解码机制
  - 量子纠缠和叠加操作
  - 8方向Kirsch算子并行处理
  - 自适应参数调节

### 2. 量子Kirsch NEQR
- **文件**: `quantum_kirsch_neqr.py`
- **功能**: 基于NEQR编码的量子Kirsch边缘检测
- **特点**:
  - NEQR量子图像表示
  - 8方向卷积核并行处理
  - 量子测量和经典后处理

## 环境要求

### Python环境
```bash
# 创建虚拟环境（推荐）
conda create -n quantum_image python=3.8
conda activate quantum_image

# 安装依赖包
pip install -r requirements.txt
```

### 依赖包
```
# 核心依赖包
numpy>=1.21.0
matplotlib>=3.5.0
Pillow>=8.3.0
opencv-python>=4.5.0
scipy>=1.7.0
scikit-image>=0.19.0
pandas>=1.3.0

# 可选依赖包（用于量子电路可视化）
qiskit>=0.44.0  # 如果遇到Aer导入问题，可以不安装
```

## 使用方法

### 1. 单图像处理

```python
from quantum_s_kirsch_processor import QuantumImageProcessor
import cv2

# 加载图像
image = cv2.imread('image.tiff', cv2.IMREAD_GRAYSCALE)

# 创建量子处理器
processor = QuantumImageProcessor(bit_precision=8, alpha=0.15)

# 处理图像
s_result, edge_result, s_time, kirsch_time = processor.process_image(image)

# 显示结果
processor.visualize_quantum_results(image, s_result, edge_result)
```

### 2. 批量处理

#### 处理纹理图像
```bash
python comparison/texture_batch_comparison.py
```

#### 处理序列图像
```bash
python comparison/sequences_batch_comparison.py
```

#### 处理杂项图像
```bash
python comparison/misc_batch_comparison.py
```

### 3. 量子电路可视化

```python
from quantum_circuit_visualization import QuantumCircuitVisualizer

# 创建可视化器
visualizer = QuantumCircuitVisualizer()

# 生成量子S变换电路图
fig1 = visualizer.create_quantum_s_transform_circuit()
fig1.savefig('quantum_s_transform_circuit.png', dpi=300, bbox_inches='tight')

# 生成量子Kirsch电路图
fig2 = visualizer.create_quantum_kirsch_circuit()
fig2.savefig('quantum_kirsch_circuit.png', dpi=300, bbox_inches='tight')
```

### 4. 测试量子仿真器

```bash
# 测试量子仿真器功能
python test_quantum_simulator.py

# 测试环境配置
python test_environment.py

# 快速开始演示
python quick_start.py
```

## 评估指标

系统计算以下指标来评估算法性能：

- **PSNR** (峰值信噪比) - 图像质量评估
- **SSIM** (结构相似性) - 结构保持度
- **边缘保持度** - 边缘信息保持能力
- **信息熵** - 图像信息量
- **对比度** - 图像对比度保持
- **亮度保持度** - 亮度信息保持
- **细节保持度** - 细节信息保持
- **综合评分** - 多指标加权评分

## 输出结果

### 1. CSV文件
- `{dataset}_batch_detailed_results.csv` - 详细处理结果
- `{dataset}_batch_summary_results.csv` - 算法性能对比

### 2. 图像文件
- `{dataset}_batch_comparison.png` - 性能对比图表
- `batch_results/量子S-Kirsch处理器/` - S-Kirsch处理结果
- `batch_results/量子Kirsch NEQR/` - NEQR处理结果

### 3. 量子电路图
- `quantum_s_transform_circuit.png` - 量子S变换电路
- `quantum_kirsch_circuit.png` - 量子Kirsch电路
- `complete_quantum_s_kirsch_circuit.png` - 完整处理器电路

## 数据集说明

### textures/
- 包含各种纹理图像
- 用于测试算法在纹理细节上的表现
- 文件格式: .tiff

### sequences/
- 包含序列图像数据
- 用于测试算法在连续变化场景中的表现
- 文件格式: .tiff

### misc/
- 包含杂项测试图像
- 用于综合性能评估
- 文件格式: .tiff

## 算法特点

### 量子S-Kirsch处理器
1. **量子编码**: 将经典像素值编码为量子比特表示
2. **S变换**: 实现像素对的量子纠缠和叠加
3. **量子解码**: 将量子比特解码回经典像素值
4. **边缘检测**: 8方向Kirsch算子并行处理
5. **自适应调节**: 根据图像特征自动调节参数

### 量子Kirsch NEQR
1. **NEQR编码**: 使用量子比特表示图像像素
2. **并行卷积**: 8个方向核的并行处理
3. **量子测量**: 量子态的经典测量
4. **后处理**: 经典图像处理优化

## 性能优化

### 1. 内存优化
- 分批处理大量图像
- 使用numpy的高效数组操作
- 及时释放不需要的变量

### 2. 计算优化
- 向量化操作减少循环
- 并行处理多个方向核
- 缓存中间计算结果

### 3. 质量优化
- 自适应参数调节
- 多尺度处理
- 边缘保持优化

## 故障排除

### 常见问题

1. **Qiskit Aer导入错误**
   - 如果遇到Aer导入错误，系统会自动使用自定义量子仿真器
   - 自定义仿真器使用numpy实现，功能完全兼容
   - 可以完全不安装qiskit，系统仍能正常运行
   
2. **Qiskit安装失败**
   ```bash
   pip install qiskit --upgrade
   ```

2. **内存不足**
   - 减少批量处理图像数量
   - 关闭其他占用内存的程序

3. **图像文件不存在**
   - 确保数据集文件夹存在
   - 检查图像文件格式(.tiff/.tif)

4. **依赖包缺失**
   ```bash
   pip install -r requirements.txt
   ```

### 调试模式
```python
# 启用详细日志
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 技术细节

### 量子算法复杂度
- **时间复杂度**: O(n²) 其中n为图像尺寸
- **空间复杂度**: O(n²) 用于存储量子态
- **量子比特数**: 8位精度，每像素8个量子比特

### 量子仿真实现
- **自定义仿真器**: 使用numpy实现量子仿真，避免Aer导入问题
- **兼容性**: 完全兼容Qiskit API，无需修改现有代码
- **稳定性**: 固定随机种子，确保结果可重现
- **性能**: 优化的仿真算法，支持大规模量子电路

### 经典仿真
- 使用numpy模拟量子操作
- 保持量子算法的数学特性
- 为未来量子硬件实现做准备

## 扩展功能

### 1. 新算法集成
- 添加新的量子边缘检测算法
- 支持自定义量子门操作
- 模块化设计便于扩展

### 2. 硬件适配
- 适配IBM Quantum设备
- 支持真实量子计算机
- 量子错误校正

### 3. 可视化增强
- 3D量子电路可视化
- 实时处理过程显示
- 交互式参数调节

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件
- 参与讨论

---

**注意**: 本项目为量子图像处理研究项目，当前使用经典仿真实现量子算法。未来将支持真实量子硬件。 