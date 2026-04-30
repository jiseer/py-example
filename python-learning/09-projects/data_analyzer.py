"""
数据分析应用程序
一个综合性的数据分析和可视化工具
支持数据加载、清洗、统计分析、可视化和报告生成
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import warnings
# 忽略警告，保持输出整洁
warnings.filterwarnings('ignore')

class DataAnalyzer:
    """
    数据分析应用程序主类
    提供完整的数据分析功能，包括���据加载、清洗、统计分析和可视化
    """

    def __init__(self, data_dir: str = "data"):
        """
        初始化数据分析器
        参数:
            data_dir: 数据目录（默认：data）
        """
        self.data_dir = data_dir
        # 存储加载的数据集
        self.datasets: Dict[str, pd.DataFrame] = {}
        # 存储分析结果
        self.analysis_results: Dict[str, Dict] = {}

        # 创建数据目录（如果不存在）
        Path(data_dir).mkdir(exist_ok=True)

        # 设置绘图风格
        plt.style.use('seaborn-v0_8')  # 使用seaborn风格
        sns.set_palette("husl")  # 设置颜色调色板

    def load_csv(self, filename: str, name: Optional[str] = None) -> pd.DataFrame:
        """
        加载CSV文件
        支持多种CSV格式的读取
        参数:
            filename: CSV文件名
            name: 数据集名称（可选，默认使用文件名去掉扩展名）
        返回:
            加载的DataFrame对象，失败时返回None
        """
        filepath = os.path.join(self.data_dir, filename)
        try:
            # 读取CSV文件
            df = pd.read_csv(filepath)
            # 设置数据集名称
            name = name or filename.replace('.csv', '')
            # 存储数据集
            self.datasets[name] = df
            print(f"已加载 {filename}：{len(df)} 行，{len(df.columns)} 列")
            return df
        except FileNotFoundError:
            print(f"错误：文件 {filename} 不存在")
        except pd.errors.EmptyDataError:
            print(f"错误：文件 {filename} 为空")
        except Exception as e:
            print(f"加载文件 {filename} 时发生错误: {e}")
        return None

    def load_json(self, filename: str, name: Optional[str] = None) -> pd.DataFrame:
        """
        加载JSON文件
        支持JSON格式的数据读取
        参数:
            filename: JSON文件名
            name: 数据集名称（可选，默认使用文件名去掉扩展名）
        返回:
            加载的DataFrame对象，失败时返回None
        """
        filepath = os.path.join(self.data_dir, filename)
        try:
            # 读取JSON文件
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            # 转换为DataFrame
            df = pd.DataFrame(data)
            # 设置数据集名称
            name = name or filename.replace('.json', '')
            # 存储数据集
            self.datasets[name] = df
            print(f"已加载 {filename}：{len(df)} 行，{len(df.columns)} 列")
            return df
        except FileNotFoundError:
            print(f"错误：文件 {filename} 不存在")
        except json.JSONDecodeError as e:
            print(f"JSON解析错误：{e}")
        except Exception as e:
            print(f"加载文件 {filename} 时发生错误: {e}")
        return None

    def get_dataset_info(self, dataset_name: str) -> Dict:
        """
        获取数据集的基本信息
        包括形状、列名、数据类型、缺失值等
        参数:
            dataset_name: 数据集名称
        返回:
            包含数据集详细信息的字典
        """
        if dataset_name not in self.datasets:
            print(f"错误：数据集 {dataset_name} 不存在")
            return {}

        df = self.datasets[dataset_name]
        return {
            'shape': df.shape,  # 数据形状（行数，列数）
            'columns': list(df.columns),  # 列名列表
            'dtypes': df.dtypes.to_dict(),  # 每列的数据类型
            'missing_values': df.isnull().sum().to_dict(),  # 每列的缺失值数量
            'memory_usage': df.memory_usage(deep=True).sum(),  # 内存使用量（字节）
            'numeric_columns': list(df.select_dtypes(include=[np.number]).columns),  # 数值列
            'categorical_columns': list(df.select_dtypes(include=['object']).columns),  # 分类列
            'datetime_columns': list(df.select_dtypes(include=['datetime64']).columns)  # 日期时间列
        }

    def clean_data(self, dataset_name: str, operations: List[str] = None) -> pd.DataFrame:
        """
        执行数据清洗操作
        支持多种清洗功能：去重、处理缺失值、类型转换
        参数:
            dataset_name: 数据集名称
            operations: 要执行的清洗操作列表（可选，默认：['remove_duplicates', 'handle_missing', 'convert_types']）
        返回:
            清洗后的DataFrame
        """
        if dataset_name not in self.datasets:
            print(f"错误：数据集 {dataset_name} 不存在")
            return None

        # 创建数据副本以避免修改原始数据
        df = self.datasets[dataset_name].copy()
        # 设置默认操作列表
        operations = operations or ['remove_duplicates', 'handle_missing', 'convert_types']

        print(f"正在清洗数据集 {dataset_name}...")

        for operation in operations:
            if operation == 'remove_duplicates':
                # 移除重复行
                initial_count = len(df)
                df = df.drop_duplicates()
                removed_count = initial_count - len(df)
                print(f"已移除 {removed_count} 个重复行")

            elif operation == 'handle_missing':
                # 处理缺失值
                for col in df.columns:
                    if df[col].isnull().sum() > 0:
                        missing_count = df[col].isnull().sum()
                        print(f"列 '{col}' 有 {missing_count} 个缺失值")

                        if df[col].dtype in ['int64', 'float64']:
                            # 数值列：用中位数填充
                            median_value = df[col].median()
                            df[col].fillna(median_value, inplace=True)
                            print(f"  用中位数 {median_value} 填充缺失值")
                        else:
                            # 分类列：用众数填充
                            mode_values = df[col].mode()
                            if not mode_values.empty:
                                fill_value = mode_values.iloc[0]
                                df[col].fillna(fill_value, inplace=True)
                                print(f"  用众数 '{fill_value}' 填充缺失值")
                            else:
                                df[col].fillna('Unknown', inplace=True)
                                print(f"  用 'Unknown' 填充缺失值")

            elif operation == 'convert_types':
                # 数据类型转换
                for col in df.columns:
                    # 自动识别日期列
                    if col.endswith('_date') or col.endswith('_time') or col.endswith('_at'):
                        try:
                            df[col] = pd.to_datetime(df[col])
                            print(f"列 '{col}' 转换为日期时间类型")
                        except:
                            print(f"警告：无法将列 '{col}' 转换为日期时间类型")

        # 更新数据集
        self.datasets[dataset_name] = df
        return df

    def analyze_descriptive(self, dataset_name: str, columns: List[str] = None) -> Dict:
        """
        执行描述性统计分析
        计算数值列的统计量：均值、中位数、标准差、分位数等
        参数:
            dataset_name: 数据集名称
            columns: 要分析的列名列表（可选，默认分析所有数值列）
        返回:
            描述性统计结果字典
        """
        if dataset_name not in self.datasets:
            print(f"错误：数据集 {dataset_name} 不存在")
            return {}

        df = self.datasets[dataset_name]
        # 如果未指定列，默认分析所有数值列
        columns = columns or df.select_dtypes(include=[np.number]).columns.tolist()

        results = {}

        for col in columns:
            if col in df.columns:
                # 计算各种统计量
                stats = {
                    'count': int(df[col].count()),  # 非空值数量
                    'mean': float(df[col].mean()),  # 均值
                    'median': float(df[col].median()),  # 中位数
                    'std': float(df[col].std()),  # 标准差
                    'min': float(df[col].min()),  # 最小值
                    'max': float(df[col].max()),  # 最大值
                    'q25': float(df[col].quantile(0.25)),  # 25%分位数
                    'q75': float(df[col].quantile(0.75)),  # 75%分位数
                    'skewness': float(df[col].skew()),  # 偏度
                    'kurtosis': float(df[col].kurtosis()),  # 峰度
                    'variance': float(df[col].var()),  # 方差
                    'range': float(df[col].max() - df[col].min())  # 范围
                }
                results[col] = stats
                print(f"列 '{col}' 的描述性统计完成")

        # 保存分析结果
        self.analysis_results[f"{dataset_name}_descriptive"] = results
        return results

    def analyze_correlation(self, dataset_name: str, method: str = 'pearson') -> pd.DataFrame:
        """
        分析数值列之间的相关性
        支持多种相关系数计算方法
        参数:
            dataset_name: 数据集名称
            method: 相关性计算方法（可选：'pearson', 'spearman', 'kendall'，默认：'pearson'）
        返回:
            相关性矩阵DataFrame
        """
        if dataset_name not in self.datasets:
            print(f"错误：数据集 {dataset_name} 不存在")
            return None

        df = self.datasets[dataset_name]
        # 选择数值列
        numeric_cols = df.select_dtypes(include=[np.number]).columns

        # 至少需要2个数值列才能计算相关性
        if len(numeric_cols) < 2:
            print("警告：相关性分析至少需要2个数值列")
            return None

        try:
            # 计算相关性矩阵
            correlation_matrix = df[numeric_cols].corr(method=method)

            # 保存分析结果
            self.analysis_results[f"{dataset_name}_correlation"] = {
                'matrix': correlation_matrix.to_dict(),
                'method': method,
                'numeric_columns': numeric_cols.tolist()
            }

            print(f"已使用 {method} 方法计算相关性矩阵")
            return correlation_matrix
        except Exception as e:
            print(f"计算相关性矩阵时发生错误: {e}")
            return None

    def analyze_distribution(self, dataset_name: str, column: str, bins: int = 30) -> Dict:
        """
        分析指定列的数据分布
        根据数据类型自动选择分布分析方法
        参数:
            dataset_name: 数据集名称
            column: 要分析的列名
            bins: 数值分箱数量（仅数值列，默认：30）
        返回:
            分布分析结果字典
        """
        if dataset_name not in self.datasets or column not in self.datasets[dataset_name].columns:
            print(f"错误：数据集 {dataset_name} 或列 {column} 不存在")
            return {}

        df = self.datasets[dataset_name]
        # 移除缺失值
        col_data = df[column].dropna()

        if col_data.dtype in ['int64', 'float64']:
            # 数值列的分布分析
            results = {
                'column_type': 'numeric',
                'bin_count': bins,
                'histogram': col_data.value_counts(bins=bins, sort=False).to_dict(),
                'stats': {
                    'count': int(col_data.count()),
                    'mean': float(col_data.mean()),
                    'median': float(col_data.median()),
                    'std': float(col_data.std()),
                    'min': float(col_data.min()),
                    'max': float(col_data.max()),
                    'skewness': float(col_data.skew()),  # 偏度：对称性指标
                    'kurtosis': float(col_data.kurtosis()),  # 峰度：尾部厚度指标
                    'variance': float(col_data.var()),  # 方差
                    'range': float(col_data.max() - col_data.min())  # 范围
                },
                'outliers': {
                    'iqr_lower': float(col_data.quantile(0.25) - 1.5 * (col_data.quantile(0.75) - col_data.quantile(0.25))),
                    'iqr_upper': float(col_data.quantile(0.75) + 1.5 * (col_data.quantile(0.75) - col_data.quantile(0.25)))
                }
            }
            print(f"数值列 '{column}' 的分布分析完成")
        else:
            # 分类列的分布分析
            value_counts = col_data.value_counts()
            results = {
                'column_type': 'categorical',
                'value_counts': value_counts.to_dict(),
                'unique_count': int(col_data.nunique()),
                'most_common': col_data.mode().iloc[0] if not col_data.mode().empty else None,
                'least_common': value_counts.index[-1] if len(value_counts) > 0 else None,
                'entropy': float(-sum((value / len(col_data)) * np.log2(value / len(col_data))
                                    for value in value_counts if value > 0))  # 信息熵
            }
            print(f"分类列 '{column}' 的分布分析完成")

        # 保存分析结果
        self.analysis_results[f"{dataset_name}_{column}_distribution"] = results
        return results

    def create_visualization(self, dataset_name: str, viz_type: str, **kwargs):
        """
        创建各种类型的可视化图表
        支持直方图、箱线图、相关性热力图、散点图、柱状图
        参数:
            dataset_name: 数据集名称
            viz_type: 可视化类型（'histogram', 'boxplot', 'correlation', 'scatter', 'bar'）
            **kwargs: 可视化参数
        返回:
            生成的图表文件名
        """
        if dataset_name not in self.datasets:
            print(f"错误：数据集 {dataset_name} 不存在")
            return None

        df = self.datasets[dataset_name]
        # 生成时间戳文件名，避免文件名冲突
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        try:
            if viz_type == 'histogram':
                # 直方图：显示数值分布
                column = kwargs.get('column')
                if not column or column not in df.columns:
                    print("错误：直方图需要指定column参数")
                    return None

                plt.figure(figsize=(10, 6))
                df[column].hist(bins=kwargs.get('bins', 30), alpha=0.7, color='skyblue', edgecolor='black')
                plt.title(f"直方图 - {column} 的分布")
                plt.xlabel(column)
                plt.ylabel("频次")
                plt.grid(True, alpha=0.3)
                filename = f"histogram_{dataset_name}_{column}_{timestamp}.png"
                plt.savefig(os.path.join(self.data_dir, filename), dpi=300, bbox_inches='tight')
                plt.close()
                print(f"已生成直方图: {filename}")
                return filename

            elif viz_type == 'boxplot':
                # 箱线图：显示数据分布和异常值
                columns = kwargs.get('columns', df.select_dtypes(include=[np.number]).columns.tolist())
                if not columns:
                    print("错误：没有可用于箱线图的数值列")
                    return None

                plt.figure(figsize=(12, 6))
                df[columns].boxplot()
                plt.title(f"箱线图 - {dataset_name}")
                plt.xticks(rotation=45)
                plt.tight_layout()
                filename = f"boxplot_{dataset_name}_{timestamp}.png"
                plt.savefig(os.path.join(self.data_dir, filename), dpi=300, bbox_inches='tight')
                plt.close()
                print(f"已生成箱线图: {filename}")
                return filename

            elif viz_type == 'correlation':
                # 相关性热力图：显示变量间相关性
                corr_matrix = self.analyze_correlation(dataset_name)
                if corr_matrix is None:
                    return None

                plt.figure(figsize=(10, 8))
                sns.heatmap(corr_matrix,
                           annot=True,  # 显示数值
                           cmap='coolwarm',  # 颜色映射
                           center=0,  # 中心值为0
                           fmt='.2f',  # 数值格式
                           square=True)  # 方形格子
                plt.title(f"相关性热力图 - {dataset_name}")
                plt.tight_layout()
                filename = f"correlation_{dataset_name}_{timestamp}.png"
                plt.savefig(os.path.join(self.data_dir, filename), dpi=300, bbox_inches='tight')
                plt.close()
                print(f"已生成相关性热力图: {filename}")
                return filename

            elif viz_type == 'scatter':
                # 散点图：显示两个变量的关系
                x_col = kwargs.get('x')
                y_col = kwargs.get('y')
                if not x_col or not y_col:
                    print("错误：散点图需要指定x和y参数")
                    return None

                plt.figure(figsize=(10, 6))
                plt.scatter(df[x_col], df[y_col], alpha=0.6, color='green')
                plt.xlabel(x_col)
                plt.ylabel(y_col)
                plt.title(f"散点图 - {y_col} vs {x_col} ({dataset_name})")
                plt.grid(True, alpha=0.3)
                filename = f"scatter_{dataset_name}_{x_col}_{y_col}_{timestamp}.png"
                plt.savefig(os.path.join(self.data_dir, filename), dpi=300, bbox_inches='tight')
                plt.close()
                print(f"已生成散点图: {filename}")
                return filename

            elif viz_type == 'bar':
                # 柱状图：显示分类变量的频数
                column = kwargs.get('column')
                if not column or column not in df.columns:
                    print("错误：柱状图需要指定column参数")
                    return None

                plt.figure(figsize=(12, 6))
                value_counts = df[column].value_counts().head(10)  # 只显示前10个
                value_counts.plot(kind='bar', color='orange', alpha=0.8)
                plt.title(f"柱状图 - {column} 前10项")
                plt.xlabel(column)
                plt.ylabel("频次")
                plt.xticks(rotation=45)
                plt.tight_layout()
                filename = f"bar_{dataset_name}_{column}_{timestamp}.png"
                plt.savefig(os.path.join(self.data_dir, filename), dpi=300, bbox_inches='tight')
                plt.close()
                print(f"已生成柱状图: {filename}")
                return filename

            else:
                print(f"错误：未知可视化类型: {viz_type}")
                return None
        except Exception as e:
            print(f"生成可视化图表时发生错误: {e}")
            return None

    def generate_report(self, dataset_name: str, filename: Optional[str] = None) -> str:
        """
        生成综合分析报告
        包含数据集信息、描述性统计、相关性分析等
        参数:
            dataset_name: 数据集名称
            filename: 输出文件名（可选，默认自动生成）
        返回:
            报告文件路径
        """
        if dataset_name not in self.datasets:
            print(f"错误：数据集 {dataset_name} 不存在")
            return ""

        df = self.datasets[dataset_name]
        # 生成默认文件名
        filename = filename or f"analysis_report_{dataset_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        filepath = os.path.join(self.data_dir, filename)

        # 获取数据集信息
        info = self.get_dataset_info(dataset_name)
        # 获取描述性统计
        descriptive_stats = self.analysis_results.get(f"{dataset_name}_descriptive", {})
        # 获取相关性分析
        correlation_info = self.analysis_results.get(f"{dataset_name}_correlation", {})

        # 生成报告
        report = f"""
数据分析报告
====================
数据集名称: {dataset_name}
生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

1. 数据集基本信息:
- 数据形状: {info.get('shape', 'N/A')}
- 列数: {len(info.get('columns', []))}
- 列名列表: {', '.join(info.get('columns', [])[:5])}{'...' if len(info.get('columns', [])) > 5 else ''}
- 缺失值总数: {sum(info.get('missing_values', {}).values())}
- 内存使用: {info.get('memory_usage', 0) / 1024 / 1024:.2f} MB

2. 列类型统计:
- 数值列: {len(info.get('numeric_columns', []))} 个
  - {', '.join(info.get('numeric_columns', [])[:3])}{'...' if len(info.get('numeric_columns', [])) > 3 else ''}
- 分类列: {len(info.get('categorical_columns', []))} 个
  - {', '.join(info.get('categorical_columns', [])[:3])}{'...' if len(info.get('categorical_columns', [])) > 3 else ''}
- 日期列: {len(info.get('datetime_columns', []))} 个

3. 描述性统计分析:
"""
        # 添加描述性统计
        for col, stats in descriptive_stats.items():
            report += f"\n列 '{col}' 的统计信息:\n"
            for stat, value in stats.items():
                report += f"  {stat}: {value:.2f}\n"

        # 添加相关性分析
        if correlation_info:
            report += f"\n4. 相关性分析:\n"
            report += f"- 计算方法: {correlation_info.get('method', '未知')}\n"
            report += f"- 数值列数量: {len(correlation_info.get('numeric_columns', []))}\n"
            report += f"- 相关系数矩阵:\n"
            for col1, col2_dict in correlation_info['matrix'].items():
                for col2, value in col2_dict.items():
                    if col1 != col2:
                        report += f"  {col1} vs {col2}: {value:.3f}\n"

        # 添加数据质量评估
        report += f"\n5. 数据质量评估:\n"
        missing_percent = sum(info.get('missing_values', {}).values()) / df.shape[0] * 100
        report += f"- 数据完整性: {(100 - missing_percent):.1f}%\n"
        report += f"- 缺失值比例: {missing_percent:.1f}%\n"

        # 添加推荐
        report += f"\n6. 分析建议:\n"
        if missing_percent > 10:
            report += f"- 建议: 数据缺失值比例较高({missing_percent:.1f}%)，考虑数据清洗\n"
        if len(info.get('numeric_columns', [])) > 1:
            report += f"- 建议: 数据集包含多个数值列，适合进行相关性分析\n"
        if len(info.get('categorical_columns', [])) > 0:
            report += f"- 建议: 数据集包含分类列，可进行类别分析\n"

        # 保存报告
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"报告已生成: {filepath}")
        return filepath

    def compare_datasets(self, dataset_names: List[str]) -> Dict:
        """
        比较多个数据集
        比较数据集的形状、列名、缺失值等
        参数:
            dataset_names: 数据集名称列表
        返回:
            比较结果字典
        """
        comparison = {}

        for name in dataset_names:
            if name in self.datasets:
                df = self.datasets[name]
                comparison[name] = {
                    'shape': df.shape,  # 数据形状
                    'columns_count': len(df.columns),  # 列数
                    'columns': list(df.columns),  # 列名列表
                    'missing_values_total': df.isnull().sum().sum(),  # 总缺失值
                    'missing_values_percent': (df.isnull().sum().sum() / df.shape[0]) * 100,  # 缺失值比例
                    'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024 / 1024,  # 内存使用
                    'numeric_columns_count': len(df.select_dtypes(include=[np.number]).columns),  # 数值列数
                    'categorical_columns_count': len(df.select_dtypes(include=['object']).columns)  # 分类列数
                }
                print(f"已比较数据集: {name}")

        return comparison

    def export_analysis(self, output_dir: str = "analysis_results"):
        """
        导出所有分析结果
        将统计结果和元数据保存为JSON文件
        参数:
            output_dir: 输出目录（默认：analysis_results）
        """
        # 创建输出目录
        Path(output_dir).mkdir(exist_ok=True)

        # 导出描述性统计
        for key, data in self.analysis_results.items():
            if 'descriptive' in key:
                filename = os.path.join(output_dir, f"{key}.json")
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump(data, f, indent=2, default=str, ensure_ascii=False)
                    print(f"已导出: {filename}")
                except Exception as e:
                    print(f"导出失败 {filename}: {e}")

        # 导出数据集信息
        for name, df in self.datasets.items():
            info = self.get_dataset_info(name)
            filename = os.path.join(output_dir, f"{name}_info.json")
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(info, f, indent=2, default=str, ensure_ascii=False)
                print(f"已导出数据集信息: {filename}")
            except Exception as e:
                print(f"导出失败 {filename}: {e}")

        # 导出比较结果（如果有多个数据集）
        if len(self.datasets) > 1:
            comparison = self.compare_datasets(list(self.datasets.keys()))
            comparison_file = os.path.join(output_dir, "dataset_comparison.json")
            try:
                with open(comparison_file, 'w', encoding='utf-8') as f:
                    json.dump(comparison, f, indent=2, default=str, ensure_ascii=False)
                print(f"已导出数据集比较结果: {comparison_file}")
            except Exception as e:
                print(f"导出比较结果失败: {e}")

        print(f"分析结果已导出到: {output_dir}")

def main():
    """
    主应用程序入口点
    演示数据分析器的各种功能
    """
    # 创建数据分析器实例
    analyzer = DataAnalyzer()

    # 示例使用
    print("=== 数据分析器演示 ===")

    # 创建示例数据用于演示
    print("\n创建示例数据...")
    sample_data = {
        'sales': pd.DataFrame({
            'date': pd.date_range('2023-01-01', periods=100),  # 日期列
            'product': np.random.choice(['A', 'B', 'C', 'D'], 100),  # 产品名称
            'sales_amount': np.random.normal(100, 20, 100),  # 销售金额
            'region': np.random.choice(['North', 'South', 'East', 'West'], 100),  # 销售区域
            'customer_id': range(1, 101)  # 客户ID
        }),
        'customers': pd.DataFrame({
            'id': range(1, 51),  # 客户ID
            'name': [f'Customer_{i}' for i in range(1, 51)],  # 客户名称
            'age': np.random.randint(18, 70, 50),  # 年龄
            'city': np.random.choice(['NY', 'LA', 'CH', 'SF'], 50),  # 城市
            'registration_date': pd.date_range('2022-01-01', periods=50)  # 注册日期
        })
    }

    # 加载示例数据
    for name, df in sample_data.items():
        analyzer.datasets[name] = df

    # 分析数据集
    print("\n分析数据集基本信息...")
    for name in analyzer.datasets.keys():
        info = analyzer.get_dataset_info(name)
        print(f"\n数据集 '{name}':")
        print(f"  形状（行×列）: {info['shape']}")
        print(f"  数值列: {len(info['numeric_columns'])} 个")
        print(f"  分类列: {len(info['categorical_columns'])} 个")
        print(f"  缺失值: {sum(info.get('missing_values', {}).values())} 个")

    # 对销售数据进行描述性分析
    print("\n对销售数据进行描述性统计分析...")
    descriptive_stats = analyzer.analyze_descriptive('sales', ['sales_amount'])
    if descriptive_stats:
        print(f"销售金额统计信息:")
        stats = descriptive_stats['sales_amount']
        print(f"  - 平均值: {stats['mean']:.2f}")
        print(f"  - 中位数: {stats['median']:.2f}")
        print(f"  - 标准差: {stats['std']:.2f}")
        print(f"  - 最小值: {stats['min']:.2f}")
        print(f"  - 最大值: {stats['max']:.2f}")

    # 分析相关性
    print("\n分析数值列间的相关性...")
    corr_matrix = analyzer.analyze_correlation('sales')
    if corr_matrix is not None:
        print("相关性分析完成")
        print("相关性矩阵:")
        print(corr_matrix.round(3))

    # 创建可视化图表
    print("\n创建可视化图表...")
    viz_files = []

    # 生成直方图
    print("  - 生成销售金额直方图...")
    hist_file = analyzer.create_visualization('sales', 'histogram', column='sales_amount')
    if hist_file:
        viz_files.append(f"直方图: {hist_file}")

    # 生成箱线图
    print("  - 生成销售金额箱线图...")
    box_file = analyzer.create_visualization('sales', 'boxplot', columns=['sales_amount'])
    if box_file:
        viz_files.append(f"箱线图: {box_file}")

    # 生成产品分布柱状图
    print("  - 生成产品分布柱状图...")
    bar_file = analyzer.create_visualization('sales', 'bar', column='product')
    if bar_file:
        viz_files.append(f"产品柱状图: {bar_file}")

    # 生成散点图（如果数据集中有两个数值列）
    if len(analyzer.datasets['sales'].select_dtypes(include=[np.number]).columns) >= 2:
        print("  - 生成产品ID vs 销售金额散点图...")
        scatter_file = analyzer.create_visualization('sales', 'scatter', x='customer_id', y='sales_amount')
        if scatter_file:
            viz_files.append(f"散点图: {scatter_file}")

    print(f"\n已创建 {len(viz_files)} 个可视化图表:")
    for viz in viz_files:
        print(f"  - {viz}")

    # 生成分析报告
    print("\n生成综合分析报告...")
    report_file = analyzer.generate_report('sales')
    print(f"分析报告已保存到: {report_file}")

    # 导出分析结果
    print("\n导出分析结果...")
    output_dir = os.path.join(analyzer.data_dir, "analysis_export")
    analyzer.export_analysis(output_dir)
    print(f"分析结果已导出到: {output_dir}")

    # 数据集比较（如果多个数据集）
    if len(analyzer.datasets) > 1:
        print("\n比较数据集...")
        comparison = analyzer.compare_datasets(['sales', 'customers'])
        print("数据集比较结果:")
        for name, comp in comparison.items():
            print(f"  {name}: {comp['shape']}, 缺失值: {comp['missing_values_total']}")

    print("\n=== 分析完成 ===")
    print("\n使用建议:")
    print("1. 将CSV文件放在 data/ 目录下，使用 analyzer.load_csv() 加载数据")
    print("2. 使用 analyzer.clean_data() 清洗数据，处理缺失值")
    print("3. 使用 analyzer.analyze_descriptive() 进行统计分析")
    print("4. 使用 analyzer.create_visualization() 创建图表")
    print("5. 使用 analyzer.generate_report() 生成完整报告")

# 命令行使用示例：
# python data_analyzer.py
# 该脚本会自动演示所有功能
#
# 实际使用时：
# from data_analyzer import DataAnalyzer
# analyzer = DataAnalyzer()
# analyzer.load_csv('your_data.csv')
# analyzer.analyze_descriptive('your_data')
# analyzer.create_visualization('your_data', 'histogram', column='your_column')

if __name__ == "__main__":
    main()