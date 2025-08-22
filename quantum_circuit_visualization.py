import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import cv2
import time
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from quantum_simulator import get_backend, execute
from qiskit.quantum_info import Operator
import qiskit.quantum_info as qi
from scipy.ndimage import convolve
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Arrow
import numpy as np
from matplotlib.patches import ConnectionPatch
import matplotlib.patches as mpatches

class QuantumCircuitVisualizer:
    """量子电路可视化器"""
    
    def __init__(self):
        self.fig = None
        self.ax = None
        self.colors = {
            'quantum_gate': '#4CAF50',
            'measurement': '#FF9800',
            'classical': '#2196F3',
            'quantum_wire': '#9C27B0',
            'classical_wire': '#607D8B',
            'background': '#F5F5F5',
            'text': '#212121'
        }
    
    def create_quantum_s_transform_circuit(self):
        """创建量子S变换的块状电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(16, 10))
        self.fig = fig
        self.ax = ax
        
        # 设置背景
        ax.set_xlim(0, 16)
        ax.set_ylim(0, 10)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # 标题
        ax.text(8, 9.5, '量子S变换电路图', fontsize=20, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 输入量子比特
        self._draw_quantum_inputs(ax)
        
        # 量子编码模块
        self._draw_encoding_module(ax)
        
        # 量子S变换门
        self._draw_s_transform_gates(ax)
        
        # 量子解码模块
        self._draw_decoding_module(ax)
        
        # 输出量子比特
        self._draw_quantum_outputs(ax)
        
        # 添加连接线
        self._draw_s_transform_connections(ax)
        
        # 添加说明文字
        self._add_s_transform_annotations(ax)
        
        plt.tight_layout()
        return fig
    
    def _draw_quantum_inputs(self, ax):
        """绘制输入量子比特"""
        # 输入标签
        ax.text(1, 8, '输入量子比特', fontsize=14, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 量子比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            # 量子线
            ax.plot([0.5, 2], [y_pos, y_pos], '--', color=self.colors['quantum_wire'], linewidth=2)
            # 量子比特标签
            ax.text(0.2, y_pos, f'|q{i}⟩', fontsize=10, ha='right', va='center')
            
        # 经典比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([0.5, 2], [y_pos-0.3, y_pos-0.3], '-', color=self.colors['classical_wire'], linewidth=1)
            ax.text(0.2, y_pos-0.3, f'c{i}', fontsize=10, ha='right', va='center')
    
    def _draw_encoding_module(self, ax):
        """绘制量子编码模块"""
        # 编码模块框
        encoding_box = FancyBboxPatch((2.5, 1), 2, 6, 
                                     boxstyle="round,pad=0.1", 
                                     facecolor=self.colors['quantum_gate'], 
                                     edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(encoding_box)
        ax.text(3.5, 4, '量子编码\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 编码门
        for i in range(4):
            y_pos = 6.5 - i * 1.2
            gate = Rectangle((3, y_pos-0.2), 1, 0.4, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(3.5, y_pos, 'E', fontsize=10, ha='center', va='center')
    
    def _draw_s_transform_gates(self, ax):
        """绘制量子S变换门"""
        # S变换模块框
        s_transform_box = FancyBboxPatch((6, 1), 3, 6, 
                                        boxstyle="round,pad=0.1", 
                                        facecolor=self.colors['measurement'], 
                                        edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(s_transform_box)
        ax.text(7.5, 4, '量子S变换\n核心模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # S变换门
        for i in range(4):
            y_pos = 6.5 - i * 1.2
            # 主要S门
            gate = Rectangle((6.5, y_pos-0.3), 1, 0.6, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(7, y_pos, 'S', fontsize=12, ha='center', va='center', fontweight='bold')
            
            # 控制门
            if i < 3:
                control_gate = Circle((7.5, y_pos-0.6), 0.1, 
                                    facecolor='white', edgecolor='black', linewidth=1)
                ax.add_patch(control_gate)
    
    def _draw_decoding_module(self, ax):
        """绘制量子解码模块"""
        # 解码模块框
        decoding_box = FancyBboxPatch((10.5, 1), 2, 6, 
                                     boxstyle="round,pad=0.1", 
                                     facecolor=self.colors['classical'], 
                                     edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(decoding_box)
        ax.text(11.5, 4, '量子解码\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 解码门
        for i in range(4):
            y_pos = 6.5 - i * 1.2
            gate = Rectangle((11, y_pos-0.2), 1, 0.4, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(11.5, y_pos, 'D', fontsize=10, ha='center', va='center')
    
    def _draw_quantum_outputs(self, ax):
        """绘制输出量子比特"""
        # 输出标签
        ax.text(14, 8, '输出量子比特', fontsize=14, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 量子比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            # 量子线
            ax.plot([13.5, 15], [y_pos, y_pos], '--', color=self.colors['quantum_wire'], linewidth=2)
            # 量子比特标签
            ax.text(15.3, y_pos, f'|q{i}⟩', fontsize=10, ha='left', va='center')
            
        # 经典比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([13.5, 15], [y_pos-0.3, y_pos-0.3], '-', color=self.colors['classical_wire'], linewidth=1)
            ax.text(15.3, y_pos-0.3, f'c{i}', fontsize=10, ha='left', va='center')
    
    def _draw_s_transform_connections(self, ax):
        """绘制S变换电路的连接线"""
        # 连接编码模块到S变换模块
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([4.5, 6], [y_pos, y_pos], '-', color=self.colors['quantum_wire'], linewidth=1)
        
        # 连接S变换模块到解码模块
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([9, 10.5], [y_pos, y_pos], '-', color=self.colors['quantum_wire'], linewidth=1)
    
    def _add_s_transform_annotations(self, ax):
        """添加S变换电路的说明文字"""
        annotations = [
            (2, 0.5, "量子编码：将像素值转换为量子比特表示", 10),
            (7.5, 0.5, "S变换：量子纠缠和叠加操作", 10),
            (11.5, 0.5, "量子解码：将量子比特转换回像素值", 10),
            (8, 9, "量子S变换：增强图像细节和纹理", 12)
        ]
        
        for x, y, text, size in annotations:
            ax.text(x, y, text, fontsize=size, ha='center', va='center', 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))
    
    def create_quantum_kirsch_circuit(self):
        """创建量子KIRSCH变换的块状电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(18, 12))
        self.fig = fig
        self.ax = ax
        
        # 设置背景
        ax.set_xlim(0, 18)
        ax.set_ylim(0, 12)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # 标题
        ax.text(9, 11.5, '量子KIRSCH边缘检测电路图', fontsize=20, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 输入图像
        self._draw_input_image(ax)
        
        # NEQR编码模块
        self._draw_neqr_encoding(ax)
        
        # 8个方向的量子KIRSCH算子
        self._draw_kirsch_operators(ax)
        
        # 量子测量模块
        self._draw_quantum_measurement(ax)
        
        # 输出边缘图像
        self._draw_output_edge(ax)
        
        # 添加连接线
        self._draw_kirsch_connections(ax)
        
        # 添加说明文字
        self._add_kirsch_annotations(ax)
        
        plt.tight_layout()
        return fig
    
    def _draw_input_image(self, ax):
        """绘制输入图像"""
        # 输入图像框
        input_box = FancyBboxPatch((1, 9), 3, 2, 
                                  boxstyle="round,pad=0.1", 
                                  facecolor=self.colors['classical'], 
                                  edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(input_box)
        ax.text(2.5, 10, '输入图像\n(灰度)', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
    
    def _draw_neqr_encoding(self, ax):
        """绘制NEQR编码模块"""
        # NEQR编码框
        neqr_box = FancyBboxPatch((5, 8), 3, 3, 
                                 boxstyle="round,pad=0.1", 
                                 facecolor=self.colors['quantum_gate'], 
                                 edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(neqr_box)
        ax.text(6.5, 9.5, 'NEQR编码\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 编码门
        for i in range(4):
            y_pos = 10.5 - i * 0.5
            gate = Rectangle((6, y_pos-0.15), 1, 0.3, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(6.5, y_pos, 'E', fontsize=10, ha='center', va='center')
    
    def _draw_kirsch_operators(self, ax):
        """绘制8个方向的量子KIRSCH算子"""
        directions = ['N', 'NW', 'W', 'SW', 'S', 'SE', 'E', 'NE']
        positions = [(2, 6), (4, 6), (6, 6), (8, 6), (10, 6), (12, 6), (14, 6), (16, 6)]
        
        for i, (direction, pos) in enumerate(zip(directions, positions)):
            x, y = pos
            # KIRSCH算子框
            kirsch_box = FancyBboxPatch((x-0.8, y-0.8), 1.6, 1.6, 
                                       boxstyle="round,pad=0.1", 
                                       facecolor=self.colors['measurement'], 
                                       edgecolor='black', linewidth=2, alpha=0.7)
            ax.add_patch(kirsch_box)
            ax.text(x, y, f'K{direction}', fontsize=10, fontweight='bold', 
                    ha='center', va='center', color='white')
            
            # 方向标签
            ax.text(x, y-1.2, f'{direction}', fontsize=8, ha='center', va='center')
    
    def _draw_quantum_measurement(self, ax):
        """绘制量子测量模块"""
        # 测量模块框
        measurement_box = FancyBboxPatch((7, 3), 4, 2, 
                                        boxstyle="round,pad=0.1", 
                                        facecolor=self.colors['measurement'], 
                                        edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(measurement_box)
        ax.text(9, 4, '量子测量\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 测量门
        for i in range(3):
            x_pos = 7.5 + i * 1.2
            gate = Rectangle((x_pos-0.3, 3.5-0.2), 0.6, 0.4, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(x_pos, 3.5, 'M', fontsize=10, ha='center', va='center')
    
    def _draw_output_edge(self, ax):
        """绘制输出边缘图像"""
        # 输出图像框
        output_box = FancyBboxPatch((13, 9), 3, 2, 
                                   boxstyle="round,pad=0.1", 
                                   facecolor=self.colors['classical'], 
                                   edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(output_box)
        ax.text(14.5, 10, '边缘检测\n结果', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
    
    def _draw_kirsch_connections(self, ax):
        """绘制KIRSCH电路的连接线"""
        # 输入到NEQR编码
        ax.plot([4, 5], [10, 10], '-', color=self.colors['quantum_wire'], linewidth=2)
        
        # NEQR编码到KIRSCH算子
        for i in range(8):
            x_pos = 2 + i * 2
            ax.plot([8, x_pos], [9.5, 7], '-', color=self.colors['quantum_wire'], linewidth=1)
        
        # KIRSCH算子到测量模块
        for i in range(8):
            x_pos = 2 + i * 2
            ax.plot([x_pos, 9], [5.2, 4], '-', color=self.colors['quantum_wire'], linewidth=1)
        
        # 测量模块到输出
        ax.plot([11, 13], [4, 10], '-', color=self.colors['quantum_wire'], linewidth=2)
    
    def _add_kirsch_annotations(self, ax):
        """添加KIRSCH电路的说明文字"""
        annotations = [
            (2.5, 8, "输入灰度图像", 10),
            (6.5, 7, "NEQR量子编码", 10),
            (9, 2, "8方向量子KIRSCH算子并行处理", 10),
            (14.5, 8, "边缘检测结果", 10),
            (9, 11, "量子KIRSCH边缘检测：基于NEQR的量子边缘检测算法", 12)
        ]
        
        for x, y, text, size in annotations:
            ax.text(x, y, text, fontsize=size, ha='center', va='center', 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgreen', alpha=0.7))
    
    def create_combined_circuit(self):
        """创建组合电路图：S变换 + KIRSCH变换"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(20, 16))
        
        # 上半部分：S变换
        ax1.set_xlim(0, 16)
        ax1.set_ylim(0, 10)
        ax1.set_aspect('equal')
        ax1.axis('off')
        ax1.text(8, 9.5, '量子S变换电路', fontsize=18, fontweight='bold', ha='center')
        
        # 下半部分：KIRSCH变换
        ax2.set_xlim(0, 18)
        ax2.set_ylim(0, 12)
        ax2.set_aspect('equal')
        ax2.axis('off')
        ax2.text(9, 11.5, '量子KIRSCH边缘检测电路', fontsize=18, fontweight='bold', ha='center')
        
        # 绘制S变换电路
        self._draw_quantum_inputs(ax1)
        self._draw_encoding_module(ax1)
        self._draw_s_transform_gates(ax1)
        self._draw_decoding_module(ax1)
        self._draw_quantum_outputs(ax1)
        self._draw_s_transform_connections(ax1)
        
        # 绘制KIRSCH电路
        self._draw_input_image(ax2)
        self._draw_neqr_encoding(ax2)
        self._draw_kirsch_operators(ax2)
        self._draw_quantum_measurement(ax2)
        self._draw_output_edge(ax2)
        self._draw_kirsch_connections(ax2)
        
        # 添加连接箭头
        arrow = ConnectionPatch((8, 0), (9, 12), "data", "data",
                              axesA=ax1, axesB=ax2, 
                              arrowstyle="->", shrinkA=5, shrinkB=5,
                              mutation_scale=20, fc="red", ec="red", linewidth=3)
        ax2.add_patch(arrow)
        
        plt.tight_layout()
        return fig
    
    def create_quantum_s_transform_circuit(self):
        """创建量子S变换的块状电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(16, 10))
        self.fig = fig
        self.ax = ax
        
        # 设置背景
        ax.set_xlim(0, 16)
        ax.set_ylim(0, 10)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # 标题
        ax.text(8, 9.5, '量子S变换电路图', fontsize=20, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 输入量子比特
        self._draw_quantum_inputs(ax)
        
        # 量子编码模块
        self._draw_encoding_module(ax)
        
        # 量子S变换门
        self._draw_s_transform_gates(ax)
        
        # 量子解码模块
        self._draw_decoding_module(ax)
        
        # 输出量子比特
        self._draw_quantum_outputs(ax)
        
        # 添加连接线
        self._draw_s_transform_connections(ax)
        
        # 添加说明文字
        self._add_s_transform_annotations(ax)
        
        plt.tight_layout()
        return fig
    
    def _draw_quantum_inputs(self, ax):
        """绘制输入量子比特"""
        # 输入标签
        ax.text(1, 8, '输入量子比特', fontsize=14, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 量子比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            # 量子线
            ax.plot([0.5, 2], [y_pos, y_pos], '--', color=self.colors['quantum_wire'], linewidth=2)
            # 量子比特标签
            ax.text(0.2, y_pos, f'|q{i}⟩', fontsize=10, ha='right', va='center')
            
        # 经典比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([0.5, 2], [y_pos-0.3, y_pos-0.3], '-', color=self.colors['classical_wire'], linewidth=1)
            ax.text(0.2, y_pos-0.3, f'c{i}', fontsize=10, ha='right', va='center')
    
    def _draw_encoding_module(self, ax):
        """绘制量子编码模块"""
        # 编码模块框
        encoding_box = FancyBboxPatch((2.5, 1), 2, 6, 
                                     boxstyle="round,pad=0.1", 
                                     facecolor=self.colors['quantum_gate'], 
                                     edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(encoding_box)
        ax.text(3.5, 4, '量子编码\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 编码门
        for i in range(4):
            y_pos = 6.5 - i * 1.2
            gate = Rectangle((3, y_pos-0.2), 1, 0.4, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(3.5, y_pos, 'E', fontsize=10, ha='center', va='center')
    
    def _draw_s_transform_gates(self, ax):
        """绘制量子S变换门"""
        # S变换模块框
        s_transform_box = FancyBboxPatch((6, 1), 3, 6, 
                                        boxstyle="round,pad=0.1", 
                                        facecolor=self.colors['measurement'], 
                                        edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(s_transform_box)
        ax.text(7.5, 4, '量子S变换\n核心模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # S变换门
        for i in range(4):
            y_pos = 6.5 - i * 1.2
            # 主要S门
            gate = Rectangle((6.5, y_pos-0.3), 1, 0.6, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(7, y_pos, 'S', fontsize=12, ha='center', va='center', fontweight='bold')
            
            # 控制门
            if i < 3:
                control_gate = Circle((7.5, y_pos-0.6), 0.1, 
                                    facecolor='white', edgecolor='black', linewidth=1)
                ax.add_patch(control_gate)
    
    def _draw_decoding_module(self, ax):
        """绘制量子解码模块"""
        # 解码模块框
        decoding_box = FancyBboxPatch((10.5, 1), 2, 6, 
                                     boxstyle="round,pad=0.1", 
                                     facecolor=self.colors['classical'], 
                                     edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(decoding_box)
        ax.text(11.5, 4, '量子解码\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 解码门
        for i in range(4):
            y_pos = 6.5 - i * 1.2
            gate = Rectangle((11, y_pos-0.2), 1, 0.4, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(11.5, y_pos, 'D', fontsize=10, ha='center', va='center')
    
    def _draw_quantum_outputs(self, ax):
        """绘制输出量子比特"""
        # 输出标签
        ax.text(14, 8, '输出量子比特', fontsize=14, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 量子比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            # 量子线
            ax.plot([13.5, 15], [y_pos, y_pos], '--', color=self.colors['quantum_wire'], linewidth=2)
            # 量子比特标签
            ax.text(15.3, y_pos, f'|q{i}⟩', fontsize=10, ha='left', va='center')
            
        # 经典比特线
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([13.5, 15], [y_pos-0.3, y_pos-0.3], '-', color=self.colors['classical_wire'], linewidth=1)
            ax.text(15.3, y_pos-0.3, f'c{i}', fontsize=10, ha='left', va='center')
    
    def _draw_s_transform_connections(self, ax):
        """绘制S变换电路的连接线"""
        # 连接编码模块到S变换模块
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([4.5, 6], [y_pos, y_pos], '-', color=self.colors['quantum_wire'], linewidth=1)
        
        # 连接S变换模块到解码模块
        for i in range(8):
            y_pos = 7.5 - i * 0.8
            ax.plot([9, 10.5], [y_pos, y_pos], '-', color=self.colors['quantum_wire'], linewidth=1)
    
    def _add_s_transform_annotations(self, ax):
        """添加S变换电路的说明文字"""
        annotations = [
            (2, 0.5, "量子编码：将像素值转换为量子比特表示", 10),
            (7.5, 0.5, "S变换：量子纠缠和叠加操作", 10),
            (11.5, 0.5, "量子解码：将量子比特转换回像素值", 10),
            (8, 9, "量子S变换：增强图像细节和纹理", 12)
        ]
        
        for x, y, text, size in annotations:
            ax.text(x, y, text, fontsize=size, ha='center', va='center', 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))
    
    def create_quantum_kirsch_circuit(self):
        """创建量子KIRSCH变换的块状电路图"""
        fig, ax = plt.subplots(1, 1, figsize=(18, 12))
        self.fig = fig
        self.ax = ax
        
        # 设置背景
        ax.set_xlim(0, 18)
        ax.set_ylim(0, 12)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # 标题
        ax.text(9, 11.5, '量子KIRSCH边缘检测电路图', fontsize=20, fontweight='bold', 
                ha='center', color=self.colors['text'])
        
        # 输入图像
        self._draw_input_image(ax)
        
        # NEQR编码模块
        self._draw_neqr_encoding(ax)
        
        # 8个方向的量子KIRSCH算子
        self._draw_kirsch_operators(ax)
        
        # 量子测量模块
        self._draw_quantum_measurement(ax)
        
        # 输出边缘图像
        self._draw_output_edge(ax)
        
        # 添加连接线
        self._draw_kirsch_connections(ax)
        
        # 添加说明文字
        self._add_kirsch_annotations(ax)
        
        plt.tight_layout()
        return fig
    
    def _draw_input_image(self, ax):
        """绘制输入图像"""
        # 输入图像框
        input_box = FancyBboxPatch((1, 9), 3, 2, 
                                  boxstyle="round,pad=0.1", 
                                  facecolor=self.colors['classical'], 
                                  edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(input_box)
        ax.text(2.5, 10, '输入图像\n(灰度)', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
    
    def _draw_neqr_encoding(self, ax):
        """绘制NEQR编码模块"""
        # NEQR编码框
        neqr_box = FancyBboxPatch((5, 8), 3, 3, 
                                 boxstyle="round,pad=0.1", 
                                 facecolor=self.colors['quantum_gate'], 
                                 edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(neqr_box)
        ax.text(6.5, 9.5, 'NEQR编码\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 编码门
        for i in range(4):
            y_pos = 10.5 - i * 0.5
            gate = Rectangle((6, y_pos-0.15), 1, 0.3, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(6.5, y_pos, 'E', fontsize=10, ha='center', va='center')
    
    def _draw_kirsch_operators(self, ax):
        """绘制8个方向的量子KIRSCH算子"""
        directions = ['N', 'NW', 'W', 'SW', 'S', 'SE', 'E', 'NE']
        positions = [(2, 6), (4, 6), (6, 6), (8, 6), (10, 6), (12, 6), (14, 6), (16, 6)]
        
        for i, (direction, pos) in enumerate(zip(directions, positions)):
            x, y = pos
            # KIRSCH算子框
            kirsch_box = FancyBboxPatch((x-0.8, y-0.8), 1.6, 1.6, 
                                       boxstyle="round,pad=0.1", 
                                       facecolor=self.colors['measurement'], 
                                       edgecolor='black', linewidth=2, alpha=0.7)
            ax.add_patch(kirsch_box)
            ax.text(x, y, f'K{direction}', fontsize=10, fontweight='bold', 
                    ha='center', va='center', color='white')
            
            # 方向标签
            ax.text(x, y-1.2, f'{direction}', fontsize=8, ha='center', va='center')
    
    def _draw_quantum_measurement(self, ax):
        """绘制量子测量模块"""
        # 测量模块框
        measurement_box = FancyBboxPatch((7, 3), 4, 2, 
                                        boxstyle="round,pad=0.1", 
                                        facecolor=self.colors['measurement'], 
                                        edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(measurement_box)
        ax.text(9, 4, '量子测量\n模块', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
        
        # 测量门
        for i in range(3):
            x_pos = 7.5 + i * 1.2
            gate = Rectangle((x_pos-0.3, 3.5-0.2), 0.6, 0.4, 
                           facecolor='white', edgecolor='black', linewidth=1)
            ax.add_patch(gate)
            ax.text(x_pos, 3.5, 'M', fontsize=10, ha='center', va='center')
    
    def _draw_output_edge(self, ax):
        """绘制输出边缘图像"""
        # 输出图像框
        output_box = FancyBboxPatch((13, 9), 3, 2, 
                                   boxstyle="round,pad=0.1", 
                                   facecolor=self.colors['classical'], 
                                   edgecolor='black', linewidth=2, alpha=0.7)
        ax.add_patch(output_box)
        ax.text(14.5, 10, '边缘检测\n结果', fontsize=12, fontweight='bold', 
                ha='center', va='center', color='white')
    
    def _draw_kirsch_connections(self, ax):
        """绘制KIRSCH电路的连接线"""
        # 输入到NEQR编码
        ax.plot([4, 5], [10, 10], '-', color=self.colors['quantum_wire'], linewidth=2)
        
        # NEQR编码到KIRSCH算子
        for i in range(8):
            x_pos = 2 + i * 2
            ax.plot([8, x_pos], [9.5, 7], '-', color=self.colors['quantum_wire'], linewidth=1)
        
        # KIRSCH算子到测量模块
        for i in range(8):
            x_pos = 2 + i * 2
            ax.plot([x_pos, 9], [5.2, 4], '-', color=self.colors['quantum_wire'], linewidth=1)
        
        # 测量模块到输出
        ax.plot([11, 13], [4, 10], '-', color=self.colors['quantum_wire'], linewidth=2)
    
    def _add_kirsch_annotations(self, ax):
        """添加KIRSCH电路的说明文字"""
        annotations = [
            (2.5, 8, "输入灰度图像", 10),
            (6.5, 7, "NEQR量子编码", 10),
            (9, 2, "8方向量子KIRSCH算子并行处理", 10),
            (14.5, 8, "边缘检测结果", 10),
            (9, 11, "量子KIRSCH边缘检测：基于NEQR的量子边缘检测算法", 12)
        ]
        
        for x, y, text, size in annotations:
            ax.text(x, y, text, fontsize=size, ha='center', va='center', 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgreen', alpha=0.7))
    
    def create_combined_circuit(self):
        """创建组合电路图：S变换 + KIRSCH变换"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(20, 16))
        
        # 上半部分：S变换
        ax1.set_xlim(0, 16)
        ax1.set_ylim(0, 10)
        ax1.set_aspect('equal')
        ax1.axis('off')
        ax1.text(8, 9.5, '量子S变换电路', fontsize=18, fontweight='bold', ha='center')
        
        # 下半部分：KIRSCH变换
        ax2.set_xlim(0, 18)
        ax2.set_ylim(0, 12)
        ax2.set_aspect('equal')
        ax2.axis('off')
        ax2.text(9, 11.5, '量子KIRSCH边缘检测电路', fontsize=18, fontweight='bold', ha='center')
        
        # 绘制S变换电路
        self._draw_quantum_inputs(ax1)
        self._draw_encoding_module(ax1)
        self._draw_s_transform_gates(ax1)
        self._draw_decoding_module(ax1)
        self._draw_quantum_outputs(ax1)
        self._draw_s_transform_connections(ax1)
        
        # 绘制KIRSCH电路
        self._draw_input_image(ax2)
        self._draw_neqr_encoding(ax2)
        self._draw_kirsch_operators(ax2)
        self._draw_quantum_measurement(ax2)
        self._draw_output_edge(ax2)
        self._draw_kirsch_connections(ax2)
        
        # 添加连接箭头
        arrow = ConnectionPatch((8, 0), (9, 12), "data", "data",
                              axesA=ax1, axesB=ax2, 
                              arrowstyle="->", shrinkA=5, shrinkB=5,
                              mutation_scale=20, fc="red", ec="red", linewidth=3)
        ax2.add_patch(arrow)
        
        plt.tight_layout()
        return fig

class QuantumSTransformCircuit:
    """量子S变换的量子电路实现"""
    
    def __init__(self, bit_precision: int = 8):
        self.bit_precision = bit_precision
        self.max_value = 2**bit_precision - 1
        
    def create_s_transform_circuit(self, even_val: int, odd_val: int):
        """创建量子S变换电路"""
        # 创建量子寄存器
        qr_even = QuantumRegister(self.bit_precision, 'even')
        qr_odd = QuantumRegister(self.bit_precision, 'odd')
        cr_even = ClassicalRegister(self.bit_precision, 'cr_even')
        cr_odd = ClassicalRegister(self.bit_precision, 'cr_odd')
        
        # 创建量子电路
        qc = QuantumCircuit(qr_even, qr_odd, cr_even, cr_odd)
        
        # 将像素值编码为量子态
        even_bits = [int(b) for b in bin(even_val)[2:].zfill(self.bit_precision)]
        odd_bits = [int(b) for b in bin(odd_val)[2:].zfill(self.bit_precision)]
        
        # 初始化量子比特
        for i in range(self.bit_precision):
            if even_bits[i]:
                qc.x(qr_even[i])
            if odd_bits[i]:
                qc.x(qr_odd[i])
        
        # 应用量子S变换门
        qc.barrier()
        qc.h(qr_even[0])  # Hadamard门创建叠加态
        qc.h(qr_odd[0])
        
        # CNOT门实现量子纠缠
        for i in range(self.bit_precision - 1):
            qc.cx(qr_even[i], qr_even[i+1])
            qc.cx(qr_odd[i], qr_odd[i+1])
            qc.cx(qr_even[i], qr_odd[i])
        
        # 量子S变换的核心操作
        for i in range(self.bit_precision - 4):
            # 创建自定义的S变换门
            qc.h(qr_even[i])
            qc.h(qr_odd[i])
            qc.cx(qr_even[i], qr_odd[i])
            qc.rz(np.pi/4, qr_even[i])
            qc.rz(np.pi/4, qr_odd[i])
        
        qc.barrier()
        
        # 测量量子比特
        qc.measure(qr_even, cr_even)
        qc.measure(qr_odd, cr_odd)
        
        return qc
    
    def execute_s_transform(self, even_val: int, odd_val: int):
        """执行量子S变换"""
        qc = self.create_s_transform_circuit(even_val, odd_val)
        
        # 使用自定义量子仿真器
        backend = get_backend('qasm_simulator')
        job = execute(qc, backend, shots=1000)
        result = job.result()
        counts = result.get_counts()
        
        # 解析结果
        most_likely_result = max(counts, key=counts.get)
        
        # 分离even和odd的结果
        even_result = most_likely_result[:self.bit_precision]
        odd_result = most_likely_result[self.bit_precision:2*self.bit_precision]
        
        # 转换为十进制
        new_even_val = int(even_result, 2)
        new_odd_val = int(odd_result, 2)
        
        return new_even_val, new_odd_val, qc, counts


class QuantumKirschCircuit:
    """量子Kirsch边缘检测的量子电路实现"""
    
    def __init__(self):
        # 8个Kirsch方向模板
        self.kirsch_kernels = [
            np.array([[5, 5, 5], [-3, 0, -3], [-3, -3, -3]]),  # North
            np.array([[5, 5, -3], [5, 0, -3], [-3, -3, -3]]),  # Northwest
            np.array([[5, -3, -3], [5, 0, -3], [5, -3, -3]]),  # West
            np.array([[-3, -3, -3], [5, 0, -3], [5, 5, -3]]),  # Southwest
            np.array([[-3, -3, -3], [-3, 0, -3], [5, 5, 5]]),  # South
            np.array([[-3, -3, -3], [-3, 0, 5], [-3, 5, 5]]),  # Southeast
            np.array([[-3, -3, 5], [-3, 0, 5], [-3, -3, 5]]),  # East
            np.array([[-3, 5, 5], [-3, 0, 5], [-3, -3, -3]])   # Northeast
        ]
    
    def create_kirsch_direction_circuit(self, pixel_values: np.ndarray, kernel: np.ndarray):
        """为单个Kirsch方向创建量子电路"""
        # 创建量子寄存器
        qr_pixels = QuantumRegister(9, 'pixels')  # 3x3像素块
        qr_kernel = QuantumRegister(9, 'kernel')  # 3x3核
        qr_result = QuantumRegister(8, 'result')  # 结果寄存器
        cr_result = ClassicalRegister(8, 'cr_result')
        
        qc = QuantumCircuit(qr_pixels, qr_kernel, qr_result, cr_result)
        
        # 初始化像素值
        for i, pixel_val in enumerate(pixel_values.flatten()):
            if pixel_val > 0:
                qc.x(qr_pixels[i])
        
        # 初始化核值
        for i, kernel_val in enumerate(kernel.flatten()):
            if kernel_val > 0:
                qc.x(qr_kernel[i])
        
        qc.barrier()
        
        # 量子卷积操作
        for i in range(9):
            qc.h(qr_pixels[i])
            qc.cx(qr_pixels[i], qr_kernel[i])
            qc.h(qr_kernel[i])
        
        # 量子测量和结果计算
        qc.barrier()
        qc.measure(qr_result, cr_result)
        
        return qc
    
    def quantum_kirsch_edge_detection(self, image: np.ndarray):
        """量子Kirsch边缘检测"""
        height, width = image.shape
        edge_result = np.zeros((height, width), dtype=np.uint8)
        
        # 为每个像素创建量子电路
        for i in range(1, height-1):
            for j in range(1, width-1):
                # 提取3x3邻域
                neighborhood = image[i-1:i+2, j-1:j+2]
                
                # 计算8个方向的响应
                responses = []
                for kernel in self.kirsch_kernels:
                    # 使用量子电路计算响应
                    qc = self.create_kirsch_direction_circuit(neighborhood, kernel)
                    
                    # 执行量子电路
                    backend = get_backend('qasm_simulator')
                    job = execute(qc, backend, shots=100)
                    result = job.result()
                    counts = result.get_counts()
                    
                    # 解析结果
                    most_likely = max(counts, key=counts.get)
                    response = int(most_likely, 2)
                    responses.append(response)
                
                # 选择最大响应
                edge_result[i, j] = np.max(responses)
        
        # 归一化到0-255
        if edge_result.max() > 0:
            edge_result = (edge_result / edge_result.max()) * 255
        
        return edge_result.astype(np.uint8)


class QuantumImageProcessorCircuit:
    """基于量子电路的图像处理器"""
    
    def __init__(self, bit_precision: int = 8):
        self.s_transform = QuantumSTransformCircuit(bit_precision)
        self.kirsch = QuantumKirschCircuit()
        self.visualizer = QuantumCircuitVisualizer()
    
    def process_image_with_circuits(self, image: np.ndarray):
        """使用量子电路处理图像"""
        print("开始量子电路图像处理...")
        
        height, width = image.shape
        s_result = np.zeros_like(image)
        edge_result = np.zeros_like(image)
        
        # 处理2x2块进行S变换
        for i in range(0, height-1, 2):
            for j in range(0, width-1, 2):
                block = image[i:i+2, j:j+2]
                
                # 对每个像素对应用量子S变换
                for pair_idx in range(2):
                    even_val = int(block[pair_idx//2, pair_idx%2])
                    odd_val = int(block[pair_idx//2, (pair_idx+1)%2])
                    
                    # 执行量子S变换
                    new_even, new_odd, qc, counts = self.s_transform.execute_s_transform(even_val, odd_val)
                    
                    # 存储结果
                    s_result[i+pair_idx//2, j+pair_idx%2] = new_even
                    s_result[i+pair_idx//2, j+(pair_idx+1)%2] = new_odd
        
        # 量子Kirsch边缘检测
        edge_result = self.kirsch.quantum_kirsch_edge_detection(s_result)
        
        return s_result, edge_result


def load_and_preprocess_image(image_path: str):
    """加载和预处理图像"""
    image = Image.open(image_path)
    if image.mode != 'L':
        image = image.convert('L')
    image_array = np.array(image)
    print(f"图像尺寸: {image_array.shape}")
    print(f"像素值范围: {image_array.min()} - {image_array.max()}")
    return image_array


def visualize_circuit_results(original: np.ndarray, s_result: np.ndarray, edge_result: np.ndarray):
    """可视化量子电路处理结果"""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    axes[0].imshow(original, cmap='gray')
    axes[0].set_title("原始图像")
    axes[0].axis('off')
    
    axes[1].imshow(s_result, cmap='gray')
    axes[1].set_title("量子S变换结果")
    axes[1].axis('off')
    
    axes[2].imshow(edge_result, cmap='gray')
    axes[2].set_title("量子Kirsch边缘检测")
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.show()


def demonstrate_quantum_circuits():
    """演示量子电路操作"""
    print("=" * 60)
    print("量子电路演示")
    print("=" * 60)
    
    # 演示量子S变换电路
    print("\n1. 量子S变换电路演示")
    visualizer = QuantumCircuitVisualizer()
    qc_s = visualizer.visualize_s_transform_circuit()
    
    # 演示量子Kirsch电路
    print("\n2. 量子Kirsch电路演示")
    pixel_values = np.array([[100, 120, 110],
                            [130, 140, 125],
                            [115, 135, 145]])
    kernel = np.array([[5, 5, 5],
                      [-3, 0, -3],
                      [-3, -3, -3]])
    qc_k = visualizer.visualize_kirsch_circuit(pixel_values, kernel)


def main():
    """主函数：生成量子电路图"""
    visualizer = QuantumCircuitVisualizer()
    
    print("正在生成量子电路图...")
    
    # 1. 生成量子S变换电路图
    print("1. 生成量子S变换电路图...")
    s_circuit = visualizer.create_quantum_s_transform_circuit()
    s_circuit.savefig('quantum_s_transform_circuit.png', dpi=300, bbox_inches='tight')
    print("   已保存: quantum_s_transform_circuit.png")
    
    # 2. 生成量子KIRSCH电路图
    print("2. 生成量子KIRSCH电路图...")
    kirsch_circuit = visualizer.create_quantum_kirsch_circuit()
    kirsch_circuit.savefig('quantum_kirsch_circuit.png', dpi=300, bbox_inches='tight')
    print("   已保存: quantum_kirsch_circuit.png")
    
    # 3. 生成组合电路图
    print("3. 生成组合电路图...")
    combined_circuit = visualizer.create_combined_circuit()
    combined_circuit.savefig('quantum_combined_circuit.png', dpi=300, bbox_inches='tight')
    print("   已保存: quantum_combined_circuit.png")
    
    # 显示图形
    plt.show()
    
    print("\n量子电路图生成完成！")
    print("生成的文件：")
    print("- quantum_s_transform_circuit.png (量子S变换电路图)")
    print("- quantum_kirsch_circuit.png (量子KIRSCH电路图)")
    print("- quantum_combined_circuit.png (组合电路图)")
    
    print("\n电路图说明：")
    print("1. 量子S变换电路：展示了从输入量子比特到输出量子比特的完整流程")
    print("   - 量子编码模块：将像素值转换为量子比特表示")
    print("   - 量子S变换核心模块：执行量子纠缠和叠加操作")
    print("   - 量子解码模块：将量子比特转换回像素值")
    print("")
    print("2. 量子KIRSCH电路：展示了基于NEQR的量子边缘检测流程")
    print("   - NEQR编码模块：将图像编码为量子态")
    print("   - 8方向KIRSCH算子：并行处理8个方向的边缘检测")
    print("   - 量子测量模块：测量量子态并输出边缘检测结果")
    print("")
    print("3. 组合电路图：展示了S变换和KIRSCH变换的完整处理流程")

if __name__ == "__main__":
    main() 