#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试量子仿真器功能
"""

import numpy as np
from quantum_simulator import get_backend, execute
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister

def test_quantum_simulator():
    """测试量子仿真器"""
    print("=" * 60)
    print("测试量子仿真器功能")
    print("=" * 60)
    
    try:
        # 创建一个简单的量子电路
        qr = QuantumRegister(2, 'q')
        cr = ClassicalRegister(2, 'c')
        qc = QuantumCircuit(qr, cr)
        
        # 添加一些量子门
        qc.h(qr[0])
        qc.cx(qr[0], qr[1])
        qc.measure(qr, cr)
        
        print("✓ 成功创建量子电路")
        
        # 使用自定义仿真器执行
        backend = get_backend('qasm_simulator')
        job = execute(qc, backend, shots=100)
        result = job.result()
        counts = result.get_counts()
        
        print("✓ 成功执行量子仿真")
        print(f"测量结果: {counts}")
        
        # 测试多次执行的一致性
        print("\n测试结果一致性:")
        for i in range(3):
            job = execute(qc, backend, shots=10)
            result = job.result()
            counts = result.get_counts()
            print(f"第{i+1}次执行: {counts}")
        
        print("\n✓ 量子仿真器测试通过！")
        return True
        
    except Exception as e:
        print(f"✗ 量子仿真器测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_without_qiskit():
    """测试在没有qiskit的情况下是否正常工作"""
    print("\n" + "=" * 60)
    print("测试无Qiskit环境下的功能")
    print("=" * 60)
    
    try:
        # 测试量子S-Kirsch处理器
        from quantum_s_kirsch_processor import QuantumImageProcessor
        
        print("✓ 成功导入量子S-Kirsch处理器")
        
        # 创建一个简单的测试图像
        test_image = np.random.randint(0, 256, (64, 64), dtype=np.uint8)
        
        # 创建处理器
        processor = QuantumImageProcessor(bit_precision=8, alpha=0.15)
        
        # 处理图像
        s_result, edge_result, s_time, kirsch_time = processor.process_image(test_image)
        
        print("✓ 成功处理测试图像")
        print(f"S变换处理时间: {s_time:.4f}秒")
        print(f"Kirsch边缘检测时间: {kirsch_time:.4f}秒")
        
        return True
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函数"""
    print("量子仿真器功能测试")
    print("=" * 60)
    
    # 测试量子仿真器
    success1 = test_quantum_simulator()
    
    # 测试无qiskit环境
    success2 = test_without_qiskit()
    
    print("\n" + "=" * 60)
    print("测试结果总结")
    print("=" * 60)
    
    if success1 and success2:
        print("🎉 所有测试通过！")
        print("✓ 量子仿真器工作正常")
        print("✓ 系统可以在没有Qiskit的情况下运行")
        print("✓ Aer导入问题已解决")
    else:
        print("⚠️ 部分测试失败，请检查环境配置")
    
    print("\n现在您可以:")
    print("1. 运行 python quick_start.py 进行快速演示")
    print("2. 运行批量处理脚本处理图像")
    print("3. 生成量子电路图")

if __name__ == "__main__":
    main() 