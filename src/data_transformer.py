import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional, Callable

class DataTransformer:
    """
    Class to transform and process data from EA FC 26
    """

    def __init__(self, data: pd.DataFrame):
        self.original_data = data.copy()
        self.data = data.copy()
        self.transformations_log: List[str] = [] 

    def clean_data(self, remove_nulls: bool = True, columns: Optional[List[str]] = None) -> 'DataTransformer':
        """ Limpa os dados removendo os valores nulos"""

        initial_rows = len(self.data)

        if remove_nulls:
            self.data = self.data.dropna(subset=columns)
        else:
            self.data = self.data.dropna()

        removed_rows = initial_rows - len(self.data)
        self.transformations_log.append(f"Limpeza: {removed_rows} linhas removidas")

        return self
    
    def filter_data(self, condition: Callable[[pd.DataFrame], pd.Series]) -> 'DataTransformer':
        """Filter data based on a condition"""
        initial_rows = len(self.data)
        self.data = self.data[condition(self.data)]
        filtered_rows = initial_rows - len(self.data)
        
        self.transformations_log.append(
            f"Filtro aplicado: {filtered_rows} linhas filtradas"
        )

        return self
    

    def group_by_aggregate(self, group_columns: List[str],
                           agg_dict: Dict[str, Any],
                           sort_by: Optional[str] = None,
                           ascending: bool = False
                           ) -> pd.DataFrame:
        """ Group data and apply agg functions. """
        result = self.data.groupby(group_columns).agg(agg_dict).reset_index()

        if sort_by and sort_by in result.columns:
            result = result.sort_values(by=sort_by, ascending=ascending)
        
        self.transformations_log.append(
            f"Agregação por: {', '.join(group_columns)}"
        )

        return result
    
    def calculate_statistics(self, column: str, 
                            group_by: Optional[str] = None) -> pd.DataFrame:
        """Calcula estatísticas descritivas."""
        if group_by:
            stats = self.data.groupby(group_by)[column].describe()
        else:
            stats = self.data[column].describe().to_frame().T
        
        return stats
    
    def create_age_groups(self, age_column: str = 'age',
                          bins: List[int] = [16, 21, 25, 30, 35, 45],
                          labels: Optional[List[str]] = None) -> 'DataTransformer':
        """ 
        Create age groups:
            16 - 20, 21 - 24, 25 - 29, 30 - 34, 35 - 44
        """
        
        if labels is None:
            labels = [f"{bins[i]} - {bins[i + 1]}" for i in range(len(bins) - 1)]

        self.data['age_group'] = pd.cut(
            self.data[age_column],
            bins = bins,
            labels = labels,
            right = False
        )

        self.transformations_log.append(
            f"Grupos etários criados: {len(labels)} categorias."
        )

        return self

    def top_n_by_column(self, n: int, column: str, 
                       ascending: bool = False) -> pd.DataFrame:
        """Retorna os top N registros."""
        return self.data.nlargest(n, column) if not ascending else self.data.nsmallest(n, column)
    
    def calculate_percentages(self, group_column: str, 
                             value_column: str) -> pd.DataFrame:
        """Calcula percentagens para gráfico de pizza."""
        totals = self.data.groupby(group_column)[value_column].sum()
        percentages = (totals / totals.sum() * 100).round(2)
        
        result = pd.DataFrame({
            group_column: percentages.index,
            value_column: totals.values,
            'percentage': percentages.values
        })
        
        return result.sort_values('percentage', ascending=False)
    
    def get_transformed_data(self) -> pd.DataFrame:
        """Retorna os dados transformados."""
        return self.data.copy()
    
    def reset_transformations(self) -> 'DataTransformer':
        """Reseta transformações."""
        self.data = self.original_data.copy()
        self.transformations_log = []
        return self
    
    def print_log(self) -> None:
        """Imprime log de transformações."""
        print("\n" + "="*60)
        print("📝 LOG DE TRANSFORMAÇÕES")
        print("="*60)
        
        if not self.transformations_log:
            print("Nenhuma transformação aplicada ainda.")
        else:
            for i, log in enumerate(self.transformations_log, 1):
                print(f"{i}. {log}")
        
        print(f"\nRegistros atuais: {len(self.data):,}")
        print("="*60 + "\n")
