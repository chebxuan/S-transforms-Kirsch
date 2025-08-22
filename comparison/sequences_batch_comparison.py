import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import cv2
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.filters import sobel
from skimage.measure import shannon_entropy
import time
import pandas as pd
import os
import glob
from pathlib import Path

def calculate_image_metrics(original, processed):
    """计算图像质量指标"""
    metrics = {}
    
    # 确保图像类型一致
    if original.dtype != processed.dtype:
        original = original.astype(np.uint8)
        processed = processed.astype(np.uint8)
    
    # 1. PSNR (峰值信噪比)
    if processed.max() > 0:
        metrics['psnr'] = psnr(original, processed)
    else:
        metrics['psnr'] = 0
    
    # 2. SSIM (结构相似性)
    metrics['ssim'] = ssim(original, processed)
    
    # 3. 边缘保持度 (Edge Preservation)
    original_edges = sobel(original)
    processed_edges = sobel(processed)
    if original_edges.max() > 0 and processed_edges.max() > 0:
        edge_correlation = np.corrcoef(original_edges.flatten(), processed_edges.flatten())[0, 1]
        metrics['edge_preservation'] = edge_correlation if not np.isnan(edge_correlation) else 0
    else:
        metrics['edge_preservation'] = 0
    
    # 4. 信息熵
    metrics['entropy'] = shannon_entropy(processed)
    
    # 5. 对比度
    metrics['contrast'] = processed.std()
    
    # 6. 亮度保持度
    original_mean = original.mean()
    processed_mean = processed.mean()
    if original_mean > 0:
        metrics['brightness_preservation'] = 1 - abs(processed_mean - original_mean) / original_mean
    else:
        metrics['brightness_preservation'] = 0
    
    # 7. 细节保持度 (使用拉普拉斯算子)
    original_laplacian = cv2.Laplacian(original, cv2.CV_64F).var()
    processed_laplacian = cv2.Laplacian(processed, cv2.CV_64F).var()
    if original_laplacian > 0:
        metrics['detail_preservation'] = processed_laplacian / original_laplacian
    else:
        metrics['detail_preservation'] = 0
    
    return metrics

def run_quantum_s_kirsch_processor(image_path):
    """运行量子S-Kirsch处理器"""
    print(f"运行量子S-Kirsch处理器处理 {os.path.basename(image_path)}...")
    
    # 导入量子S-Kirsch处理器
    import sys
    sys.path.append('.')
    
    from quantum_s_kirsch_processor import QuantumImageProcessor, load_and_preprocess_image
    
    # 加载图像
    original_image = load_and_preprocess_image(image_path)
    
    # 创建量子图像处理器
    quantum_processor = QuantumImageProcessor(bit_precision=8, alpha=0.15)
    
    # 处理图像
    s_result, edge_result, s_time, kirsch_time = quantum_processor.process_image(original_image)
    
    return original_image, s_result, edge_result, s_time, kirsch_time

def run_quantum_kirsch_neqr(image_path):
    """运行量子Kirsch NEQR处理器"""
    print(f"运行量子Kirsch NEQR处理器处理 {os.path.basename(image_path)}...")
    
    # 导入量子Kirsch NEQR处理器
    import sys
    sys.path.append('.')
    
    from quantum_kirsch_neqr import quantum_kirsch_neqr_simulation
    import cv2
    
    # 加载图像
    original_image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    # 直接进行量子Kirsch边缘检测
    start_time = time.time()
    edge_result = quantum_kirsch_neqr_simulation(original_image)
    kirsch_time = time.time() - start_time
    
    # 为了比较，我们创建一个简单的S变换结果（原始图像）
    s_result = original_image.copy()
    s_time = 0.0  # 没有实际的S变换
    
    return original_image, s_result, edge_result, s_time, kirsch_time

def process_single_image(image_path, algorithms):
    """处理单个图像"""
    results = {}
    
    for name, func in algorithms.items():
        try:
            original, s_result, edge_result, s_time, kirsch_time = func(image_path)
            results[name] = {
                'original': original,
                's_result': s_result,
                'edge_result': edge_result,
                's_time': s_time,
                'kirsch_time': kirsch_time
            }
            print(f"{name} 处理完成")
        except Exception as e:
            print(f"{name} 处理失败: {e}")
            continue
    
    return results

def calculate_comprehensive_score(edge_metrics):
    """计算综合评分"""
    score = (
        edge_metrics['psnr'] * 0.25 +
        edge_metrics['ssim'] * 0.25 +
        edge_metrics['edge_preservation'] * 0.2 +
        edge_metrics['detail_preservation'] * 0.15 +
        edge_metrics['brightness_preservation'] * 0.15
    )
    return score

def batch_process_sequences():
    """批量处理sequences图像"""
    print("=" * 80)
    print("Sequences图像批量处理测试")
    print("=" * 80)
    
    # 定义算法
    algorithms = {
        "量子S-Kirsch处理器": run_quantum_s_kirsch_processor,
        "量子Kirsch NEQR": run_quantum_kirsch_neqr
    }
    
    # 获取sequences图像文件列表
    sequences_dir = "sequences"
    sequences_files = glob.glob(os.path.join(sequences_dir, "*.tiff"))
    sequences_files.extend(glob.glob(os.path.join(sequences_dir, "*.tif")))
    
    print(f"找到 {len(sequences_files)} 个sequences图像文件")
    
    # 存储所有结果
    all_results = []
    summary_results = {
        "量子S-Kirsch处理器": {
            'total_images': 0,
            'successful_images': 0,
            'avg_s_time': 0,
            'avg_kirsch_time': 0,
            'avg_psnr': 0,
            'avg_ssim': 0,
            'avg_edge_preservation': 0,
            'avg_entropy': 0,
            'avg_contrast': 0,
            'avg_brightness_preservation': 0,
            'avg_detail_preservation': 0,
            'avg_score': 0
        },
        "量子Kirsch NEQR": {
            'total_images': 0,
            'successful_images': 0,
            'avg_s_time': 0,
            'avg_kirsch_time': 0,
            'avg_psnr': 0,
            'avg_ssim': 0,
            'avg_edge_preservation': 0,
            'avg_entropy': 0,
            'avg_contrast': 0,
            'avg_brightness_preservation': 0,
            'avg_detail_preservation': 0,
            'avg_score': 0
        }
    }
    
    # 处理每个图像
    for i, image_path in enumerate(sequences_files, 1):
        print(f"\n处理图像 {i}/{len(sequences_files)}: {os.path.basename(image_path)}")
        
        # 处理单个图像
        results = process_single_image(image_path, algorithms)
        
        if not results:
            print(f"跳过 {os.path.basename(image_path)} - 处理失败")
            continue
        
        # 计算指标
        image_name = os.path.basename(image_path)
        image_results = {'image_name': image_name}
        
        for name, data in results.items():
            # 计算边缘检测指标
            edge_metrics = calculate_image_metrics(data['original'], data['edge_result'])
            
            # 计算综合评分
            score = calculate_comprehensive_score(edge_metrics)
            
            # 记录结果
            image_results.update({
                f'{name}_psnr': edge_metrics['psnr'],
                f'{name}_ssim': edge_metrics['ssim'],
                f'{name}_edge_preservation': edge_metrics['edge_preservation'],
                f'{name}_entropy': edge_metrics['entropy'],
                f'{name}_contrast': edge_metrics['contrast'],
                f'{name}_brightness_preservation': edge_metrics['brightness_preservation'],
                f'{name}_detail_preservation': edge_metrics['detail_preservation'],
                f'{name}_score': score,
                f'{name}_s_time': data['s_time'],
                f'{name}_kirsch_time': data['kirsch_time']
            })
            
            # 更新汇总统计
            summary_results[name]['total_images'] += 1
            summary_results[name]['successful_images'] += 1
            summary_results[name]['avg_psnr'] += edge_metrics['psnr']
            summary_results[name]['avg_ssim'] += edge_metrics['ssim']
            summary_results[name]['avg_edge_preservation'] += edge_metrics['edge_preservation']
            summary_results[name]['avg_entropy'] += edge_metrics['entropy']
            summary_results[name]['avg_contrast'] += edge_metrics['contrast']
            summary_results[name]['avg_brightness_preservation'] += edge_metrics['brightness_preservation']
            summary_results[name]['avg_detail_preservation'] += edge_metrics['detail_preservation']
            summary_results[name]['avg_score'] += score
            summary_results[name]['avg_s_time'] += data['s_time']
            summary_results[name]['avg_kirsch_time'] += data['kirsch_time']
        
        all_results.append(image_results)
        
        # 保存处理结果图像
        for name, data in results.items():
            output_dir = f"batch_results/{name}"
            os.makedirs(output_dir, exist_ok=True)
            
            # 保存边缘检测结果
            edge_filename = f"{os.path.splitext(image_name)[0]}_edge_result.tiff"
            Image.fromarray(data['edge_result']).save(os.path.join(output_dir, edge_filename))
    
    # 计算平均值
    for name in summary_results:
        if summary_results[name]['successful_images'] > 0:
            count = summary_results[name]['successful_images']
            summary_results[name]['avg_psnr'] /= count
            summary_results[name]['avg_ssim'] /= count
            summary_results[name]['avg_edge_preservation'] /= count
            summary_results[name]['avg_entropy'] /= count
            summary_results[name]['avg_contrast'] /= count
            summary_results[name]['avg_brightness_preservation'] /= count
            summary_results[name]['avg_detail_preservation'] /= count
            summary_results[name]['avg_score'] /= count
            summary_results[name]['avg_s_time'] /= count
            summary_results[name]['avg_kirsch_time'] /= count
    
    # 创建详细结果表格
    df_detailed = pd.DataFrame(all_results)
    df_detailed.to_csv('sequences_batch_detailed_results.csv', index=False, encoding='utf-8-sig')
    
    # 创建汇总结果表格
    summary_data = []
    for name, stats in summary_results.items():
        if stats['successful_images'] > 0:
            summary_data.append({
                '算法': name,
                '总图像数': stats['total_images'],
                '成功处理数': stats['successful_images'],
                '平均PSNR': f"{stats['avg_psnr']:.4f}",
                '平均SSIM': f"{stats['avg_ssim']:.4f}",
                '平均边缘保持度': f"{stats['avg_edge_preservation']:.4f}",
                '平均信息熵': f"{stats['avg_entropy']:.4f}",
                '平均对比度': f"{stats['avg_contrast']:.4f}",
                '平均亮度保持度': f"{stats['avg_brightness_preservation']:.4f}",
                '平均细节保持度': f"{stats['avg_detail_preservation']:.4f}",
                '平均综合评分': f"{stats['avg_score']:.4f}",
                '平均S变换时间(秒)': f"{stats['avg_s_time']:.2f}",
                '平均边缘检测时间(秒)': f"{stats['avg_kirsch_time']:.2f}"
            })
    
    df_summary = pd.DataFrame(summary_data)
    df_summary.to_csv('sequences_batch_summary_results.csv', index=False, encoding='utf-8-sig')
    
    # 输出汇总结果
    print("\n" + "=" * 80)
    print("Sequences批量处理汇总结果")
    print("=" * 80)
    print(df_summary.to_string(index=False))
    
    # 找出最佳算法
    if len(summary_data) > 0:
        best_algorithm = max(summary_data, key=lambda x: float(x['平均综合评分']))
        print(f"\n最佳算法: {best_algorithm['算法']} (平均评分: {best_algorithm['平均综合评分']})")
    
    print(f"\n详细结果已保存为: sequences_batch_detailed_results.csv")
    print(f"汇总结果已保存为: sequences_batch_summary_results.csv")
    print(f"处理结果图像已保存到: batch_results/ 目录")
    
    return df_detailed, df_summary

def visualize_sequences_results(df_summary):
    """可视化sequences批量处理结果"""
    if df_summary.empty:
        print("没有可可视化的结果")
        return
    
    # 创建对比图表
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    # 提取数据
    algorithms = df_summary['算法'].tolist()
    psnr_values = [float(x) for x in df_summary['平均PSNR']]
    ssim_values = [float(x) for x in df_summary['平均SSIM']]
    edge_preservation_values = [float(x) for x in df_summary['平均边缘保持度']]
    entropy_values = [float(x) for x in df_summary['平均信息熵']]
    contrast_values = [float(x) for x in df_summary['平均对比度']]
    score_values = [float(x) for x in df_summary['平均综合评分']]
    
    # PSNR对比
    axes[0, 0].bar(algorithms, psnr_values, color=['#1f77b4', '#ff7f0e'])
    axes[0, 0].set_title('Sequences图像 - 平均PSNR对比')
    axes[0, 0].set_ylabel('PSNR')
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # SSIM对比
    axes[0, 1].bar(algorithms, ssim_values, color=['#1f77b4', '#ff7f0e'])
    axes[0, 1].set_title('Sequences图像 - 平均SSIM对比')
    axes[0, 1].set_ylabel('SSIM')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # 边缘保持度对比
    axes[0, 2].bar(algorithms, edge_preservation_values, color=['#1f77b4', '#ff7f0e'])
    axes[0, 2].set_title('Sequences图像 - 平均边缘保持度对比')
    axes[0, 2].set_ylabel('边缘保持度')
    axes[0, 2].tick_params(axis='x', rotation=45)
    
    # 信息熵对比
    axes[1, 0].bar(algorithms, entropy_values, color=['#1f77b4', '#ff7f0e'])
    axes[1, 0].set_title('Sequences图像 - 平均信息熵对比')
    axes[1, 0].set_ylabel('信息熵')
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # 对比度对比
    axes[1, 1].bar(algorithms, contrast_values, color=['#1f77b4', '#ff7f0e'])
    axes[1, 1].set_title('Sequences图像 - 平均对比度对比')
    axes[1, 1].set_ylabel('对比度')
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    # 综合评分对比
    axes[1, 2].bar(algorithms, score_values, color=['#1f77b4', '#ff7f0e'])
    axes[1, 2].set_title('Sequences图像 - 平均综合评分对比')
    axes[1, 2].set_ylabel('综合评分')
    axes[1, 2].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('sequences_batch_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()

def main():
    """主函数"""
    print("=" * 80)
    print("Sequences图像量子边缘检测批量处理系统")
    print("=" * 80)
    
    # 检查qis2环境
    try:
        import qiskit
        print(f"Qiskit版本: {qiskit.__version__}")
        print("✓ Qis2环境检测成功")
    except ImportError:
        print("⚠ 警告: 未检测到Qiskit，请确保在qis2环境下运行")
        print("建议运行: pip install qiskit")
    
    # 运行批量处理
    df_detailed, df_summary = batch_process_sequences()
    
    # 可视化结果
    visualize_sequences_results(df_summary)
    
    print("\nSequences批量处理完成！")

if __name__ == "__main__":
    main() 