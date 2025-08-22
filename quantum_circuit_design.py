#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
量子电路图设计脚本
用于绘制论文中需要的各种量子电路图
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
import matplotlib.patches as mpatches

class QuantumCircuitDesigner:
    """量子电路图设计器"""
    
    def __init__(self):
        self.fig_width = 12
        self.fig_height = 8
        self.qubit_spacing = 0.3
        self.time_spacing = 0.8
        
    def draw_quantum_gate(self, ax, x, y, gate_type, label="", color='lightblue'):
        """绘制量子门"""
        gate_width = 0.4
        gate_height = 0.2
        
        # 绘制门框
        gate = Rectangle((x - gate_width/2, y - gate_height/2), 
                        gate_width, gate_height, 
                        facecolor=color, edgecolor='black', linewidth=1)
        ax.add_patch(gate)
        
        # 添加标签
        ax.text(x, y, gate_type, ha='center', va='center', fontsize=10, fontweight='bold')
        if label:
            ax.text(x, y - gate_height/2 - 0.05, label, ha='center', va='top', fontsize=8)
    
    def draw_quantum_wire(self, ax, x1, y1, x2, y2, style='-'):
        """绘制量子线"""
        ax.plot([x1, x2], [y1, y2], 'k-', linewidth=2, linestyle=style)
    
    def draw_measurement(self, ax, x, y):
        """绘制测量门"""
        # 绘制测量符号（双线矩形）
        rect1 = Rectangle((x - 0.2, y - 0.1), 0.4, 0.2, 
                         facecolor='lightgreen', edgecolor='black', linewidth=1)
        rect2 = Rectangle((x - 0.15, y - 0.05), 0.3, 0.1, 
                         facecolor='white', edgecolor='black', linewidth=1)
        ax.add_patch(rect1)
        ax.add_patch(rect2)
        ax.text(x, y, 'M', ha='center', va='center', fontsize=10, fontweight='bold')
    
    def draw_quantum_s_transform_circuit(self):
        """绘制量子S变换电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(self.fig_width, self.fig_height))
        ax.set_xlim(0, 8)
        ax.set_ylim(0, 6)
        ax.set_aspect('equal')
        
        # 标题
        ax.text(4, 5.5, 'Quantum S-Transform Circuit', ha='center', va='center', 
                fontsize=16, fontweight='bold')
        
        # 绘制量子比特线
        qubit_positions = [1, 2, 3, 4]
        for i, pos in enumerate(qubit_positions):
            ax.plot([0, 7.5], [pos, pos], 'k-', linewidth=2)
            ax.text(-0.5, pos, f'|q{i}⟩', ha='right', va='center', fontsize=12)
        
        # 绘制编码模块
        ax.text(1, 4.5, 'Quantum Encoding', ha='center', va='center', 
                fontsize=12, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))
        
        # 绘制S变换门
        self.draw_quantum_gate(ax, 2, 1, 'H', 'Hadamard')
        self.draw_quantum_gate(ax, 2, 2, 'X', 'NOT')
        self.draw_quantum_gate(ax, 2, 3, 'CNOT', 'Control')
        self.draw_quantum_gate(ax, 2, 4, 'S', 'Phase')
        
        # 绘制控制线
        ax.plot([2, 2], [3.1, 3.9], 'k-', linewidth=1)
        ax.plot([2, 2], [2.1, 2.9], 'k-', linewidth=1)
        
        # 绘制S变换核心门
        self.draw_quantum_gate(ax, 3.5, 1.5, 'S-T', 'S-Transform', 'orange')
        self.draw_quantum_gate(ax, 3.5, 2.5, 'S-T', 'S-Transform', 'orange')
        self.draw_quantum_gate(ax, 3.5, 3.5, 'S-T', 'S-Transform', 'orange')
        
        # 绘制解码模块
        ax.text(5, 4.5, 'Quantum Decoding', ha='center', va='center', 
                fontsize=12, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen"))
        
        # 绘制测量门
        self.draw_measurement(ax, 6, 1)
        self.draw_measurement(ax, 6, 2)
        self.draw_measurement(ax, 6, 3)
        self.draw_measurement(ax, 6, 4)
        
        # 添加时间轴标签
        ax.text(1, -0.5, 'Encoding', ha='center', va='center', fontsize=10)
        ax.text(2, -0.5, 'S-Gates', ha='center', va='center', fontsize=10)
        ax.text(3.5, -0.5, 'S-Transform', ha='center', va='center', fontsize=10)
        ax.text(5, -0.5, 'Decoding', ha='center', va='center', fontsize=10)
        ax.text(6, -0.5, 'Measurement', ha='center', va='center', fontsize=10)
        
        ax.set_title('Quantum S-Transform Circuit Design', fontsize=14, fontweight='bold', pad=20)
        ax.axis('off')
        
        plt.tight_layout()
        plt.savefig('quantum_s_transform_circuit.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def draw_quantum_kirsch_circuit(self):
        """绘制量子Kirsch算子电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(self.fig_width, self.fig_height))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
        ax.set_aspect('equal')
        
        # 标题
        ax.text(5, 7.5, 'Quantum Kirsch Operator Circuit', ha='center', va='center', 
                fontsize=16, fontweight='bold')
        
        # 绘制8个方向的量子卷积模块
        directions = ['N', 'NW', 'W', 'SW', 'S', 'SE', 'E', 'NE']
        y_positions = [6.5, 6, 5.5, 5, 4.5, 4, 3.5, 3]
        
        for i, (direction, y) in enumerate(zip(directions, y_positions)):
            # 绘制卷积模块
            conv_rect = Rectangle((1, y-0.15), 1.5, 0.3, 
                                facecolor='lightcoral', edgecolor='black', linewidth=1)
            ax.add_patch(conv_rect)
            ax.text(1.75, y, f'Conv_{direction}', ha='center', va='center', fontsize=9)
            
            # 绘制量子线
            ax.plot([0, 1], [y, y], 'k-', linewidth=1)
            ax.plot([2.5, 3.5], [y, y], 'k-', linewidth=1)
        
        # 绘制量子比较器
        ax.text(4.5, 4.75, 'Quantum\nComparator', ha='center', va='center', 
                fontsize=12, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))
        
        # 绘制最大响应选择器
        max_rect = Rectangle((5.5, 3.5), 1.5, 2, 
                           facecolor='lightblue', edgecolor='black', linewidth=2)
        ax.add_patch(max_rect)
        ax.text(6.25, 4.5, 'Max\nResponse\nSelector', ha='center', va='center', fontsize=10, fontweight='bold')
        
        # 绘制输出
        ax.plot([7, 8], [4.5, 4.5], 'k-', linewidth=2)
        ax.text(8.5, 4.5, 'Edge\nOutput', ha='left', va='center', fontsize=12, fontweight='bold')
        
        # 添加控制线
        for y in y_positions:
            ax.plot([3.5, 4.5], [y, 4.75], 'k--', linewidth=1, alpha=0.5)
        
        ax.set_title('Quantum Kirsch Operator Circuit Design', fontsize=14, fontweight='bold', pad=20)
        ax.axis('off')
        
        plt.tight_layout()
        plt.savefig('quantum_kirsch_circuit.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def draw_quantum_adder(self):
        """绘制量子加法器电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(10, 6))
        ax.set_xlim(0, 8)
        ax.set_ylim(0, 5)
        ax.set_aspect('equal')
        
        # 标题
        ax.text(4, 4.5, 'Quantum Adder Circuit', ha='center', va='center', 
                fontsize=16, fontweight='bold')
        
        # 绘制输入量子比特
        ax.plot([0, 7], [1, 1], 'k-', linewidth=2)
        ax.plot([0, 7], [2, 2], 'k-', linewidth=2)
        ax.plot([0, 7], [3, 3], 'k-', linewidth=2)
        
        ax.text(-0.5, 1, '|a⟩', ha='right', va='center', fontsize=12)
        ax.text(-0.5, 2, '|b⟩', ha='right', va='center', fontsize=12)
        ax.text(-0.5, 3, '|carry⟩', ha='right', va='center', fontsize=12)
        
        # 绘制量子门
        self.draw_quantum_gate(ax, 1, 1, 'H', 'Hadamard')
        self.draw_quantum_gate(ax, 1, 2, 'H', 'Hadamard')
        
        # 绘制CNOT门
        self.draw_quantum_gate(ax, 2.5, 1, 'CNOT', 'Control')
        self.draw_quantum_gate(ax, 2.5, 2, 'CNOT', 'Target')
        
        # 绘制Toffoli门
        self.draw_quantum_gate(ax, 4, 1, 'Toffoli', '3-qubit')
        
        # 绘制输出
        ax.text(7.5, 1, '|sum⟩', ha='left', va='center', fontsize=12)
        ax.text(7.5, 2, '|carry⟩', ha='left', va='center', fontsize=12)
        ax.text(7.5, 3, '|overflow⟩', ha='left', va='center', fontsize=12)
        
        # 添加控制线
        ax.plot([2.5, 2.5], [1.1, 1.9], 'k-', linewidth=1)
        ax.plot([4, 4], [1.1, 2.9], 'k-', linewidth=1)
        
        ax.set_title('Quantum Adder Circuit Design', fontsize=14, fontweight='bold', pad=20)
        ax.axis('off')
        
        plt.tight_layout()
        plt.savefig('quantum_adder_circuit.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def draw_quantum_multiplier(self):
        """绘制量子乘法器电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(12, 8))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 7)
        ax.set_aspect('equal')
        
        # 标题
        ax.text(5, 6.5, 'Quantum Multiplier Circuit', ha='center', va='center', 
                fontsize=16, fontweight='bold')
        
        # 绘制输入量子比特
        for i in range(4):
            ax.plot([0, 9], [i+1, i+1], 'k-', linewidth=2)
            ax.text(-0.5, i+1, f'|a{i}⟩', ha='right', va='center', fontsize=10)
        
        # 绘制乘法模块
        mult_rect = Rectangle((2, 0.5), 4, 5, 
                            facecolor='lightgreen', edgecolor='black', linewidth=2)
        ax.add_patch(mult_rect)
        ax.text(4, 3, 'Quantum\nMultiplier\nModule', ha='center', va='center', 
                fontsize=12, fontweight='bold')
        
        # 绘制输出
        for i in range(6):
            ax.text(9.5, i+0.5, f'|result{i}⟩', ha='left', va='center', fontsize=10)
        
        ax.set_title('Quantum Multiplier Circuit Design', fontsize=14, fontweight='bold', pad=20)
        ax.axis('off')
        
        plt.tight_layout()
        plt.savefig('quantum_multiplier_circuit.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def draw_quantum_encoder_decoder(self):
        """绘制量子编码器/解码器电路图"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # 编码器
        ax1.set_xlim(0, 6)
        ax1.set_ylim(0, 4)
        ax1.set_aspect('equal')
        
        ax1.text(3, 3.5, 'Quantum Encoder', ha='center', va='center', 
                fontsize=14, fontweight='bold')
        
        # 经典输入
        ax1.text(0.5, 2, 'Classical\nInput', ha='center', va='center', 
                fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))
        
        # 编码门
        self.draw_quantum_gate(ax1, 2.5, 2, 'Encode', 'Encoding Gate', 'orange')
        
        # 量子输出
        ax1.text(4.5, 2, 'Quantum\nOutput', ha='center', va='center', 
                fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen"))
        
        # 解码器
        ax2.set_xlim(0, 6)
        ax2.set_ylim(0, 4)
        ax2.set_aspect('equal')
        
        ax2.text(3, 3.5, 'Quantum Decoder', ha='center', va='center', 
                fontsize=14, fontweight='bold')
        
        # 量子输入
        ax2.text(0.5, 2, 'Quantum\nInput', ha='center', va='center', 
                fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen"))
        
        # 解码门
        self.draw_quantum_gate(ax2, 2.5, 2, 'Decode', 'Decoding Gate', 'orange')
        
        # 经典输出
        ax2.text(4.5, 2, 'Classical\nOutput', ha='center', va='center', 
                fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))
        
        plt.suptitle('Quantum Encoder/Decoder Circuit Design', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('quantum_encoder_decoder_circuit.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def draw_combined_quantum_circuit(self):
        """绘制完整的量子S-Kirsch处理器电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(16, 10))
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 8)
        ax.set_aspect('equal')
        
        # 标题
        ax.text(6, 7.5, 'Complete Quantum S-Kirsch Processor Circuit', ha='center', va='center', 
                fontsize=16, fontweight='bold')
        
        # 输入模块
        ax.text(1, 6.5, 'Image\nInput', ha='center', va='center', 
                fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))
        
        # 量子S变换模块
        s_transform_rect = Rectangle((2.5, 5), 2, 2, 
                                   facecolor='lightcoral', edgecolor='black', linewidth=2)
        ax.add_patch(s_transform_rect)
        ax.text(3.5, 6, 'Quantum\nS-Transform', ha='center', va='center', fontsize=10, fontweight='bold')
        
        # 量子Kirsch模块
        kirsch_rect = Rectangle((6, 5), 2, 2, 
                              facecolor='lightgreen', edgecolor='black', linewidth=2)
        ax.add_patch(kirsch_rect)
        ax.text(7, 6, 'Quantum\nKirsch\nOperator', ha='center', va='center', fontsize=10, fontweight='bold')
        
        # 输出模块
        ax.text(10, 6, 'Edge\nOutput', ha='center', va='center', 
                fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))
        
        # 连接线
        ax.annotate('', xy=(2.5, 6), xytext=(1.5, 6), arrowprops=dict(arrowstyle='->', lw=2))
        ax.annotate('', xy=(6, 6), xytext=(4.5, 6), arrowprops=dict(arrowstyle='->', lw=2))
        ax.annotate('', xy=(9.5, 6), xytext=(8, 6), arrowprops=dict(arrowstyle='->', lw=2))
        
        # 添加量子比特线
        for i in range(4):
            y_pos = 2 + i * 0.5
            ax.plot([0, 11], [y_pos, y_pos], 'k--', linewidth=1, alpha=0.5)
            ax.text(-0.5, y_pos, f'|q{i}⟩', ha='right', va='center', fontsize=8)
        
        # 添加时间轴
        ax.text(1, 1, 't=0: Input', ha='center', va='center', fontsize=8)
        ax.text(3.5, 1, 't=1: S-Transform', ha='center', va='center', fontsize=8)
        ax.text(7, 1, 't=2: Kirsch', ha='center', va='center', fontsize=8)
        ax.text(10, 1, 't=3: Output', ha='center', va='center', fontsize=8)
        
        ax.set_title('Complete Quantum S-Kirsch Processor Circuit', fontsize=14, fontweight='bold', pad=20)
        ax.axis('off')
        
        plt.tight_layout()
        plt.savefig('complete_quantum_s_kirsch_circuit.png', dpi=300, bbox_inches='tight')
        plt.show()

def main():
    """主函数：生成所有量子电路图"""
    print("=" * 60)
    print("量子电路图设计系统")
    print("=" * 60)
    
    designer = QuantumCircuitDesigner()
    
    print("1. 绘制量子S变换电路图...")
    designer.draw_quantum_s_transform_circuit()
    
    print("2. 绘制量子Kirsch算子电路图...")
    designer.draw_quantum_kirsch_circuit()
    
    print("3. 绘制量子加法器电路图...")
    designer.draw_quantum_adder()
    
    print("4. 绘制量子乘法器电路图...")
    designer.draw_quantum_multiplier()
    
    print("5. 绘制量子编码器/解码器电路图...")
    designer.draw_quantum_encoder_decoder()
    
    print("6. 绘制完整量子S-Kirsch处理器电路图...")
    designer.draw_combined_quantum_circuit()
    
    print("\n" + "=" * 60)
    print("所有量子电路图已生成完成！")
    print("生成的文件：")
    print("- quantum_s_transform_circuit.png")
    print("- quantum_kirsch_circuit.png")
    print("- quantum_adder_circuit.png")
    print("- quantum_multiplier_circuit.png")
    print("- quantum_encoder_decoder_circuit.png")
    print("- complete_quantum_s_kirsch_circuit.png")
    print("=" * 60)

if __name__ == "__main__":
    main() 