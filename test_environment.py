#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
量子图像边缘检测系统环境测试脚本
"""

import sys
import os
import glob

def test_environment():
    """测试运行环境"""
    print("=" * 60)
    print("量子图像边缘检测系统环境测试")
    print("=" * 60)
    
    # 测试Python版本
    print(f"Python版本: {sys.version}")
    
    # 测试核心依赖包
    required_packages = [
        ('numpy', 'NumPy'),
        ('matplotlib', 'Matplotlib'),
        ('PIL', 'Pillow'),
        ('cv2', 'OpenCV'),
        ('skimage', 'scikit-image'),
        ('pandas', 'Pandas'),
        ('scipy', 'SciPy')
    ]
    
    # 测试可选依赖包
    optional_packages = [
        ('qiskit', 'Qiskit')
    ]
    
    all_installed = True
    for package, name in required_packages:
        try:
            __import__(package)
            print(f"✓ {name} 已安装")
        except ImportError:
            print(f"✗ {name} 未安装")
            all_installed = False
    
    if not all_installed:
        print("\n请安装缺失的包:")
        print("pip install -r requirements.txt")
        return False
    
    # 测试可选依赖包
    print("\n可选依赖包:")
    for package, name in optional_packages:
        try:
            __import__(package)
            print(f"✓ {name} 已安装")
        except ImportError:
            print(f"⚠ {name} 未安装（可选，不影响核心功能）")
    
    # 测试数据集文件夹
    datasets = ['textures', 'sequences', 'misc']
    missing_datasets = []
    
    for dataset in datasets:
        if os.path.exists(dataset):
            # 检查文件夹中的图像
            image_files = glob.glob(f"{dataset}/*.tiff")
            image_files.extend(glob.glob(f"{dataset}/*.tif"))
            print(f"✓ {dataset} 文件夹存在，包含 {len(image_files)} 个图像文件")
        else:
            print(f"✗ {dataset} 文件夹不存在")
            missing_datasets.append(dataset)
    
    if missing_datasets:
        print(f"\n请创建缺失的数据集文件夹: {', '.join(missing_datasets)}")
        return False
    
    # 测试核心算法文件
    core_files = [
        'quantum_s_kirsch_processor.py',
        'quantum_kirsch_neqr.py',
        'quantum_circuit_design.py',
        'quantum_circuit_visualization.py'
    ]
    
    missing_files = []
    for file in core_files:
        if os.path.exists(file):
            print(f"✓ {file} 存在")
        else:
            print(f"✗ {file} 不存在")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n缺少核心文件: {', '.join(missing_files)}")
        return False
    
    # 测试批量处理脚本
    comparison_files = [
        'comparison/texture_batch_comparison.py',
        'comparison/sequences_batch_comparison.py',
        'comparison/misc_batch_comparison.py'
    ]
    
    missing_comparison = []
    for file in comparison_files:
        if os.path.exists(file):
            print(f"✓ {file} 存在")
        else:
            print(f"✗ {file} 不存在")
            missing_comparison.append(file)
    
    if missing_comparison:
        print(f"\n缺少批量处理脚本: {', '.join(missing_comparison)}")
        return False
    
    print("\n✓ 环境测试通过！系统可以正常运行")
    return True

def main():
    """主函数"""
    success = test_environment()
    
    if success:
        print("\n🎉 环境检查完成，可以开始使用系统")
        print("\n使用方法:")
        print("1. 单图像处理:")
        print("   from quantum_s_kirsch_processor import QuantumImageProcessor")
        print("   processor = QuantumImageProcessor()")
        print("   result = processor.process_image(image)")
        print("\n2. 批量处理:")
        print("   python comparison/texture_batch_comparison.py")
        print("   python comparison/sequences_batch_comparison.py")
        print("   python comparison/misc_batch_comparison.py")
        print("\n3. 量子电路可视化:")
        print("   from quantum_circuit_visualization import QuantumCircuitVisualizer")
        print("   visualizer = QuantumCircuitVisualizer()")
    else:
        print("\n❌ 环境检查失败，请安装必要的依赖包和数据集")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main() 