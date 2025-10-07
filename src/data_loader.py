from multiprocessing import Value
from numpy import column_stack
import pandas as pd
from pathlib import Path
from typing import Optional, List

class DataLoader:
    """
    Class responsible for upload and organize the data of EA FC 26
    """

    _instance: Optional['DataLoader'] = None # garante que só vai existir uma instância da classe (Singleton)
    _data: Optional[pd.DataFrame] = None    # armazena os dados carregados para uso compartilhado e eficaz


    def __new__(cls):
        """ Implement the singleton pattern """
        if cls._instance is None:
            cls._instance = super(DataLoader, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        self.data_path: Optional[Path] = None

    def load_data(self, file_path: str, encoding: str = 'utf-8') -> pd.DataFrame:
        """
        Load CSV data.

        Args:
            file_path: file path of the csv 
            encoding: archive coding (standard: utf-8)
        
        Returns:
            Dataframe with csv data 
        
        Raises:
            FileNotFoundError: archive wasn't found
            pd.errors.EmptyDataError: csv file empty
        """

        try:
            self.data_path = Path(file_path)

            if not self.data_path.exists():
                raise FileNotFoundError(f"Arquivo não encontrado no diretório: {file_path}")
            
            print(f"📂 Carregando dados de: {file_path}")
            self._data = pd.read_csv(file_path, encoding=encoding)
            print(f"✅ Dados carregados: {len(self._data)} registros, {len(self._data.columns)} colunas")
            
            return self._data
        
        except Exception as e:
            print(f"Erro ao carregar os dados: {str(e)}")
            raise

    def get_data(self) -> pd.DataFrame:
        """ 
        Returns the carried data. 
        
        Returns:
            Dataframe with data
        
        Raises:
            ValueError: 
                if data wasn't carried yet

        """

        if self._data is None:
            raise ValueError("Dados não foram carregados. Execute o load_data() primeiro.")
        return self._data.copy()
    

    def get_columns(self) -> List[str]:
        """ Returns the available columns list
        
        Returns
            List with columns names
        """
        if self._data is None:
            return []
        return list(self._data.columns)
    
    def get_info(self) -> dict:
        """ Returns info about the dataset
        
        Returns:
            Dictionaries with infos about the dataset
        """

        if self._data is None:
            return {}
        
        return {
            'total_registros': len(self._data),
            'total_colunas': len(self._data.columns),
            'colunas': list(self._data.columns),
            'tipos_dados': dict(self._data.dtypes),
            'valore_nulos': dict(self._data.isnull().sum()),
            'memory_usage': f"{self._data.memory_usage(deep=True).sum() / 1024 ** 2:.2f} MB"
        }
    
    def print_info(self) -> None:
        """ Print formatted infos from dataset """
        info = self.get_info()

        if not info:
            print("Nenhum dado carregado.")
            return
        
        print("\n" + "="*60)
        print("📊 INFORMAÇÕES DO DATASET FC 26")
        print("="*60)
        print(f"Total de Registros: {info['total_registros']:,}")
        print(f"Total de Colunas: {info['total_colunas']}")
        print(f"Uso de Memória: {info['memory_usage']}")
        print("\n🔍 Colunas Disponíveis:")
        for col in info['colunas'][:10]:  # Mostra primeiras 10 colunas
            print(f"  - {col}")
        if len(info['colunas']) > 10:
            print(f"  ... e mais {len(info['colunas']) - 10} colunas")
        print("="*60 + "\n")


# Função auxiliar para uso rápido
def load_fc26_data(file_path: str = 'data/data.csv') -> pd.DataFrame:
    """
    Função auxiliar para carregar dados rapidamente.
    
    Args:
        file_path: Caminho do arquivo CSV
        
    Returns:
        DataFrame com os dados
    """
    loader = DataLoader()
    return loader.load_data(file_path)

