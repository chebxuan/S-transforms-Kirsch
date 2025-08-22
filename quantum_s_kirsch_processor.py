import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import cv2
import time
from scipy.ndimage import convolve

class QuantumSTransform:
    """量子S变换仿真器"""
    
    def __init__(self, bit_precision: int = 8, alpha: float = 0.15):
        self.bit_precision = bit_precision
        self.max_value = 2**bit_precision - 1
        self.alpha = alpha  # 降低变换强度，减少边缘粗糙
        
    def encode_pixel_pair(self, even_val: int, odd_val: int):
        """将像素对编码为量子比特表示"""
        even_val = max(0, min(even_val, self.max_value))
        odd_val = max(0, min(odd_val, self.max_value))
        even_bits = np.array([int(b) for b in bin(even_val)[2:].zfill(self.bit_precision)])
        odd_bits = np.array([int(b) for b in bin(odd_val)[2:].zfill(self.bit_precision)])
        return even_bits, odd_bits
    
    def quantum_s_transform_operation(self, even_bits: np.ndarray, odd_bits: np.ndarray):
        """量子S变换操作（模拟量子门操作）"""
        transformed_even = np.zeros(self.bit_precision, dtype=int)
        transformed_odd = np.zeros(self.bit_precision, dtype=int)
        
        # 增强的量子S变换：更好的量子纠缠和叠加
        for i in range(self.bit_precision):
            if i < self.bit_precision - 4:  # 保留更多原始信息，减少变换强度
                # 温和的量子门操作
                transformed_even[i] = (even_bits[i] + odd_bits[i]) % 2
                transformed_odd[i] = even_bits[i] ^ odd_bits[i]
            else:
                # 保持原始量子态
                transformed_even[i] = even_bits[i]
                transformed_odd[i] = odd_bits[i]
        return transformed_even, transformed_odd
    
    def decode_result(self, even_bits: np.ndarray, odd_bits: np.ndarray):
        """将量子比特解码回像素值"""
        even_val = int(''.join(map(str, even_bits)), 2)
        odd_val = int(''.join(map(str, odd_bits)), 2)
        even_val = max(0, min(even_val, self.max_value))
        odd_val = max(0, min(odd_val, self.max_value))
        return even_val, odd_val
    
    def process_2x2_block(self, block: np.ndarray):
        """处理2x2像素块"""
        pixels = block.flatten()
        result_pixels = []
        
        for pair_idx in range(2):
            even_val = int(pixels[2 * pair_idx])
            odd_val = int(pixels[2 * pair_idx + 1])
            
            # 量子编码
            even_bits, odd_bits = self.encode_pixel_pair(even_val, odd_val)
            # 量子S变换
            transformed_even, transformed_odd = self.quantum_s_transform_operation(even_bits, odd_bits)
            # 量子解码
            new_even_val, new_odd_val = self.decode_result(transformed_even, transformed_odd)
            
            # 量子叠加：混合原始值和变换值
            final_even = int(even_val * (1 - self.alpha) + new_even_val * self.alpha)
            final_odd = int(odd_val * (1 - self.alpha) + new_odd_val * self.alpha)
            
            result_pixels.extend([final_even, final_odd])
        
        result_block = np.array(result_pixels).reshape(2, 2)
        
        # 量子测量：更温和的近似系数处理
        result_block[0, 0] = int(result_block[0, 0] * 0.95)
        result_block[1, 0] = int(result_block[1, 0] * 0.95)
        
        return result_block
    
    def process_image(self, image: np.ndarray):
        """对整个图像应用量子S变换"""
        height, width = image.shape
        if height % 2 != 0 or width % 2 != 0:
            # 量子态填充
            new_height = height + (height % 2)
            new_width = width + (width % 2)
            padded_image = np.zeros((new_height, new_width), dtype=image.dtype)
            padded_image[:height, :width] = image
            image = padded_image
            height, width = new_height, new_width
            
        result_image = np.zeros_like(image)
        
        for row in range(0, height, 2):
            for col in range(0, width, 2):
                block = image[row:row+2, col:col+2]
                processed_block = self.process_2x2_block(block)
                result_image[row:row+2, col:col+2] = processed_block
        
        # 裁剪回原始尺寸
        if result_image.shape != image.shape:
            result_image = result_image[:height, :width]
            
        return result_image


class QuantumKirschOperator:
    """量子KIRSCH算子仿真器（基于NEQR表示）"""
    
    def __init__(self):
        # 8个量子KIRSCH方向模板
        self.quantum_kernels = [
            np.array([[5, 5, 5], [-3, 0, -3], [-3, -3, -3]]),  # North
            np.array([[5, 5, -3], [5, 0, -3], [-3, -3, -3]]),  # Northwest
            np.array([[5, -3, -3], [5, 0, -3], [5, -3, -3]]),  # West
            np.array([[-3, -3, -3], [5, 0, -3], [5, 5, -3]]),  # Southwest
            np.array([[-3, -3, -3], [-3, 0, -3], [5, 5, 5]]),  # South
            np.array([[-3, -3, -3], [-3, 0, 5], [-3, 5, 5]]),  # Southeast
            np.array([[-3, -3, 5], [-3, 0, 5], [-3, -3, 5]]),  # East
            np.array([[-3, 5, 5], [-3, 0, 5], [-3, -3, -3]])   # Northeast
        ]
    
    def quantum_kirsch_neqr_simulation(self, img):
        """
        模拟 NEQR 图像上 Kirsch 算子的量子边缘检测结构
        输入: img - 灰度图像 (numpy.ndarray)
        输出: 边缘响应图 (numpy.ndarray)
        """
        responses = []
        for k in self.quantum_kernels:
            # 量子卷积操作
            r = convolve(img.astype(np.int16), k, mode='reflect')
            responses.append(r)

        # 量子测量：在8个方向中选最大响应作为边缘值
        edge_response = np.max(responses, axis=0)

        # 量子后处理：将负值截断为0，归一化到0-255
        edge_response = np.clip(edge_response, 0, None)
        if edge_response.max() > 0:
            edge_response = (edge_response / edge_response.max()) * 255
        return edge_response.astype(np.uint8)


class QuantumImageProcessor:
    """完整的量子图像处理器：S变换 + KIRSCH算子"""
    
    def __init__(self, bit_precision: int = 8, alpha: float = 0.15):
        self.s_transform = QuantumSTransform(bit_precision, alpha)
        self.kirsch_operator = QuantumKirschOperator()
    
    def apply_gaussian_smoothing(self, image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
        """应用量子高斯平滑减少噪声"""
        # 使用更温和的高斯平滑
        return cv2.GaussianBlur(image, (kernel_size, kernel_size), 0.5)
    
    def process_image(self, image: np.ndarray):
        """完整的量子图像处理流程"""
        print("开始量子图像处理流程...")
        
        # 步骤1: 预处理 - 高斯平滑
        print("步骤1: 应用量子高斯平滑...")
        smoothed_image = self.apply_gaussian_smoothing(image, kernel_size=3)
        
        # 步骤2: 量子S变换
        print("步骤2: 执行量子S变换...")
        start_time = time.time()
        s_transformed_image = self.s_transform.process_image(smoothed_image)
        s_transform_time = time.time() - start_time
        print(f"量子S变换完成，耗时 {s_transform_time:.2f} 秒")
        
        # 步骤3: 量子KIRSCH边缘检测
        print("步骤3: 执行量子KIRSCH边缘检测...")
        start_time = time.time()
        edge_image = self.kirsch_operator.quantum_kirsch_neqr_simulation(s_transformed_image)
        kirsch_time = time.time() - start_time
        print(f"量子KIRSCH边缘检测完成，耗时 {kirsch_time:.2f} 秒")
        
        return s_transformed_image, edge_image, s_transform_time, kirsch_time
    
    def visualize_quantum_results(self, original: np.ndarray, s_result: np.ndarray, edge_result: np.ndarray):
        """可视化量子处理结果"""
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        axes[0].imshow(original, cmap='gray')
        axes[0].set_title("Original Image")
        axes[0].axis('off')
        
        axes[1].imshow(s_result, cmap='gray')
        axes[1].set_title("Quantum S-Transform Result")
        axes[1].axis('off')
        
        axes[2].imshow(edge_result, cmap='gray')
        axes[2].set_title("Quantum Kirsch Edge Detection")
        axes[2].axis('off')
        
        plt.tight_layout()
        plt.show()


def load_and_preprocess_image(image_path: str):
    """加载和预处理图像"""
    image = Image.open(image_path)
    if image.mode != 'L':
        image = image.convert('L')
    image_array = np.array(image)
    print(f"图像尺寸: {image_array.shape}")
    print(f"像素值范围: {image_array.min()} - {image_array.max()}")
    return image_array


def visualize_quantum_results(original: np.ndarray, s_result: np.ndarray, edge_result: np.ndarray):
    """可视化量子处理结果"""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    axes[0].imshow(original, cmap='gray')
    axes[0].set_title("Original Image")
    axes[0].axis('off')
    
    axes[1].imshow(s_result, cmap='gray')
    axes[1].set_title("Quantum S-Transform Result")
    axes[1].axis('off')
    
    axes[2].imshow(edge_result, cmap='gray')
    axes[2].set_title("Quantum Kirsch Edge Detection")
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.show()


def main():
    """主函数：演示完整的量子图像处理流程"""
    image_path = "1.1.01.tiff"   # 要处理的图像路径
    
    print("=" * 60)
    print("Quantum Image Processing System: S-Transform + Kirsch Operator")
    print("=" * 60)
    
    # 1. 加载原图
    print("\n1. Loading original image...")
    original_image = load_and_preprocess_image(image_path)
    
    # 2. 创建量子图像处理器
    print("\n2. Initializing quantum image processor...")
    quantum_processor = QuantumImageProcessor(bit_precision=8, alpha=0.3)
    
    # 3. 执行完整的量子处理流程
    print("\n3. Starting quantum image processing...")
    s_result, edge_result, s_time, kirsch_time = quantum_processor.process_image(original_image)
    
    # 4. 可视化结果
    print("\n4. Visualizing quantum processing results...")
    visualize_quantum_results(original_image, s_result, edge_result)
    
    # 5. 保存结果
    print("\n5. Saving quantum processing results...")
    Image.fromarray(s_result).save("quantum_s_transform_result.tiff")
    Image.fromarray(edge_result).save("quantum_kirsch_edge_result.tiff")
    
    # 6. 输出处理统计信息
    print("\n" + "=" * 60)
    print("Quantum Processing Statistics:")
    print(f"Original image size: {original_image.shape}")
    print(f"Quantum S-Transform time: {s_time:.2f} seconds")
    print(f"Quantum Kirsch edge detection time: {kirsch_time:.2f} seconds")
    print(f"Total processing time: {s_time + kirsch_time:.2f} seconds")
    print("Result files:")
    print("- quantum_s_transform_result.tiff (Quantum S-Transform result)")
    print("- quantum_kirsch_edge_result.tiff (Quantum Kirsch edge detection result)")
    print("=" * 60)
    print("Quantum image processing completed!")


if __name__ == "__main__":
    main() 