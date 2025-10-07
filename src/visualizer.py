
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from typing import Optional, List, Tuple


class DataVisualizer:
    """Classe para criar visualizações de dados do FC 26."""
    
    def __init__(self, style: str = 'seaborn-v0_8-darkgrid'):
        try:
            plt.style.use(style)
        except:
            plt.style.use('default')
        
        self.default_figsize = (12, 6)
        self.default_colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E']
        
    def plot_bar_chart(self, data: pd.DataFrame, x_column: str, y_column: str,
                      title: str, xlabel: str, ylabel: str,
                      figsize: Optional[Tuple[int, int]] = None,
                      color: Optional[str] = None,
                      rotation: int = 45,
                      show_values: bool = True) -> plt.Figure:
        """Cria gráfico de barras."""
        figsize = figsize or self.default_figsize
        color = color or self.default_colors[0]
        
        fig, ax = plt.subplots(figsize=figsize)
        
        bars = ax.bar(data[x_column], data[y_column], color=color, alpha=0.8, edgecolor='black')
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        ax.tick_params(axis='x', rotation=rotation)
        
        if show_values:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}',
                       ha='center', va='bottom', fontsize=9)
        
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        return fig
    
    def plot_line_chart(self, data: pd.DataFrame, x_column: str, y_columns: List[str],
                       title: str, xlabel: str, ylabel: str,
                       figsize: Optional[Tuple[int, int]] = None,
                       colors: Optional[List[str]] = None,
                       markers: Optional[List[str]] = None,
                       legend_labels: Optional[List[str]] = None) -> plt.Figure:
        """Cria gráfico de linhas (múltiplas séries)."""
        figsize = figsize or self.default_figsize
        colors = colors or self.default_colors[:len(y_columns)]
        markers = markers or ['o', 's', '^', 'D', 'v'][:len(y_columns)]
        legend_labels = legend_labels or y_columns
        
        fig, ax = plt.subplots(figsize=figsize)
        
        for i, y_col in enumerate(y_columns):
            ax.plot(data[x_column], data[y_col], 
                   color=colors[i], marker=markers[i], 
                   linewidth=2, markersize=6, 
                   label=legend_labels[i], alpha=0.8)
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        ax.legend(fontsize=10, loc='best', framealpha=0.9)
        ax.grid(True, alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        
        return fig
    
    def plot_pie_chart(self, data: pd.DataFrame, labels_column: str, values_column: str,
                      title: str, figsize: Optional[Tuple[int, int]] = None,
                      colors: Optional[List[str]] = None,
                      autopct: str = '%1.1f%%',
                      startangle: int = 90,
                      explode_max: bool = True) -> plt.Figure:
        """Cria gráfico de pizza."""
        figsize = figsize or (10, 8)
        colors = colors or self.default_colors
        
        fig, ax = plt.subplots(figsize=figsize)
        
        explode = None
        if explode_max and len(data) > 0:
            explode = [0.1 if i == data[values_column].argmax() else 0 
                      for i in range(len(data))]
        
        wedges, texts, autotexts = ax.pie(
            data[values_column],
            labels=data[labels_column],
            autopct=autopct,
            startangle=startangle,
            colors=colors[:len(data)],
            explode=explode,
            shadow=True
        )
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        for text in texts:
            text.set_fontsize(11)
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        
        return fig
    
    def plot_histogram(self, data: pd.DataFrame, column: str,
                      title: str, xlabel: str, ylabel: str = 'Frequência',
                      bins: int = 30, figsize: Optional[Tuple[int, int]] = None,
                      color: Optional[str] = None,
                      show_stats: bool = True) -> plt.Figure:
        """Cria histograma."""
        figsize = figsize or self.default_figsize
        color = color or self.default_colors[0]
        
        fig, ax = plt.subplots(figsize=figsize)
        
        n, bins_edges, patches = ax.hist(
            data[column].dropna(), 
            bins=bins, 
            color=color, 
            alpha=0.7, 
            edgecolor='black'
        )
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        
        if show_stats:
            mean_val = data[column].mean()
            median_val = data[column].median()
            
            ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, 
                      label=f'Média: {mean_val:.2f}')
            ax.axvline(median_val, color='green', linestyle='--', linewidth=2, 
                      label=f'Mediana: {median_val:.2f}')
            ax.legend(fontsize=10)
        
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        return fig
    
    def plot_grouped_bar_chart(self, data: pd.DataFrame, x_column: str, 
                              y_columns: List[str], title: str,
                              xlabel: str, ylabel: str,
                              figsize: Optional[Tuple[int, int]] = None,
                              colors: Optional[List[str]] = None,
                              legend_labels: Optional[List[str]] = None) -> plt.Figure:
        """Cria gráfico de barras agrupadas."""
        figsize = figsize or (14, 6)
        colors = colors or self.default_colors[:len(y_columns)]
        legend_labels = legend_labels or y_columns
        
        fig, ax = plt.subplots(figsize=figsize)
        
        x = np.arange(len(data[x_column]))
        width = 0.8 / len(y_columns)
        
        for i, y_col in enumerate(y_columns):
            offset = width * i - (width * (len(y_columns) - 1) / 2)
            ax.bar(x + offset, data[y_col], width, 
                  label=legend_labels[i], color=colors[i], alpha=0.8)
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(data[x_column], rotation=45, ha='right')
        ax.legend(fontsize=10, loc='best')
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        
        return fig