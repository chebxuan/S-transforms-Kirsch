#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
量子图像边缘检测系统快速开始脚本
演示系统的基本功能
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

def demo_single_image_processing():
    """演示单图像处理功能"""
    print("=" * 60)
    print("演示单图像处理功能")
    print("=" * 60)
    
    # 检查是否有测试图像
    test_images = ['1.1.01.tiff', 'misc/4.1.01.tiff', 'textures/1.1.01.tiff']
    image_path = None
    
    for img_path in test_images:
        if os.path.exists(img_path):
            image_path = img_path
            break
    
    if not image_path:
        print("未找到测试图像，请确保项目根目录下有图像文件")
        return False
    
    print(f"使用测试图像: {image_path}")
    
    try:
        # 导入量子处理器
        from quantum_s_kirsch_processor import QuantumImageProcessor, load_and_preprocess_image
        
        # 加载图像
        original_image = load_and_preprocess_image(image_path)
        print(f"图像尺寸: {original_image.shape}")
        
        # 创建量子处理器
        processor = QuantumImageProcessor(bit_precision=8, alpha=0.15)
        
        # 处理图像
        print("开始量子图像处理...")
        s_result, edge_result, s_time, kirsch_time = processor.process_image(original_image)
        
        print(f"S变换处理时间: {s_time:.4f}秒")
        print(f"Kirsch边缘检测时间: {kirsch_time:.4f}秒")
        
        # 显示结果
        processor.visualize_quantum_results(original_image, s_result, edge_result)
        
        return True
        
    except Exception as e:
        print(f"处理过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def demo_quantum_circuit_visualization():
    """演示量子电路可视化功能"""
    print("\n" + "=" * 60)
    print("演示量子电路可视化功能")
    print("=" * 60)
    
    try:
        from quantum_circuit_visualization import QuantumCircuitVisualizer
        
        # 创建可视化器
        visualizer = QuantumCircuitVisualizer()
        
        # 生成量子S变换电路图
        print("生成量子S变换电路图...")
        fig1 = visualizer.create_quantum_s_transform_circuit()
        fig1.savefig('quantum_s_transform_circuit.png', dpi=300, bbox_inches='tight')
        print("✓ 量子S变换电路图已保存为: quantum_s_transform_circuit.png")
        
        # 生成量子Kirsch电路图
        print("生成量子Kirsch电路图...")
        fig2 = visualizer.create_quantum_kirsch_circuit()
        fig2.savefig('quantum_kirsch_circuit.png', dpi=300, bbox_inches='tight')
        print("✓ 量子Kirsch电路图已保存为: quantum_kirsch_circuit.png")
        
        plt.close('all')  # 关闭所有图形
        return True
        
    except Exception as e:
        print(f"可视化过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def demo_batch_processing():
    """演示批量处理功能"""
    print("\n" + "=" * 60)
    print("演示批量处理功能")
    print("=" * 60)
    
    # 检查是否有批量处理脚本
    batch_scripts = [
        'comparison/texture_batch_comparison.py',
        'comparison/sequences_batch_comparison.py',
        'comparison/misc_batch_comparison.py'
    ]
    
    available_scripts = []
    for script in batch_scripts:
        if os.path.exists(script):
            available_scripts.append(script)
    
    if not available_scripts:
        print("未找到批量处理脚本")
        return False
    
    print("可用的批量处理脚本:")
    for i, script in enumerate(available_scripts, 1):
        print(f"{i}. {script}")
    
    print("\n要运行批量处理，请执行以下命令之一:")
    for script in available_scripts:
        print(f"python {script}")
    
    return True

def main():
    """主函数"""
    print("量子图像边缘检测系统 - 快速开始")
    print("=" * 60)
    
    # 检查环境
    try:
        import qiskit
        print(f"✓ Qiskit版本: {qiskit.__version__}")
    except ImportError:
        print("⚠ Qiskit未安装（可选依赖），将使用自定义量子仿真器")
    
    # 演示单图像处理
    success1 = demo_single_image_processing()
    
    # 演示量子电路可视化
    success2 = demo_quantum_circuit_visualization()
    
    # 演示批量处理
    success3 = demo_batch_processing()
    
    print("\n" + "=" * 60)
    print("快速开始演示完成")
    print("=" * 60)
    
    if success1 and success2 and success3:
        print("🎉 所有演示功能运行成功！")
        print("\n接下来您可以:")
        print("1. 处理自己的图像文件")
        print("2. 运行批量处理脚本")
        print("3. 生成更多量子电路图")
        print("4. 查看生成的CSV结果文件")
    else:
        print("⚠️ 部分功能运行失败，请检查环境配置")
    
    print("\n详细使用说明请参考 README.md")

if __name__ == "__main__":
    main() 