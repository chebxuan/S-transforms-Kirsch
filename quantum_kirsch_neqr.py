import numpy as np
import cv2
from scipy.ndimage import convolve
import matplotlib.pyplot as plt

def quantum_kirsch_neqr_simulation(img):
    """
    模拟 NEQR 图像上 Kirsch 算子的量子边缘检测结构
    输入: img - 灰度图像 (numpy.ndarray)
    输出: 边缘响应图 (numpy.ndarray)
    """
    # 8个Kirsch方向模板（经典定义）
    kernels = [
        np.array([[5, 5, 5], [-3, 0, -3], [-3, -3, -3]]),  # North
        np.array([[5, 5, -3], [5, 0, -3], [-3, -3, -3]]),  # Northwest
        np.array([[5, -3, -3], [5, 0, -3], [5, -3, -3]]),  # West
        np.array([[-3, -3, -3], [5, 0, -3], [5, 5, -3]]),  # Southwest
        np.array([[-3, -3, -3], [-3, 0, -3], [5, 5, 5]]),  # South
        np.array([[-3, -3, -3], [-3, 0, 5], [-3, 5, 5]]),  # Southeast
        np.array([[-3, -3, 5], [-3, 0, 5], [-3, -3, 5]]),  # East
        np.array([[-3, 5, 5], [-3, 0, 5], [-3, -3, -3]])   # Northeast
    ]

    responses = []
    for k in kernels:
        r = convolve(img.astype(np.int16), k, mode='reflect')
        responses.append(r)

    # 在8个方向中选最大响应作为边缘值
    edge_response = np.max(responses, axis=0)

    # 将负值截断为0，归一化到0-255
    edge_response = np.clip(edge_response, 0, None)
    edge_response = (edge_response / edge_response.max()) * 255
    return edge_response.astype(np.uint8)

# 示例用法
if __name__ == '__main__':
    img = cv2.imread('4.1.05.tiff', cv2.IMREAD_GRAYSCALE)
    edge_img = quantum_kirsch_neqr_simulation(img)

    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    plt.imshow(img, cmap='gray')
    plt.title("Original")
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(edge_img, cmap='gray')
    plt.title("Simulated Quantum Kirsch (NEQR)")
    plt.axis('off')

    plt.tight_layout()
    plt.show()
