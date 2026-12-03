
from pathlib import Path
import pandas as pd
from src.validator import validate_data
from zipfile import BadZipFile


class ExcelProcessor:

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def load(self) -> pd.DataFrame:
        """
        Carrega uma planilha Excel e valida seus dados.

        Returns:
            pd.DataFrame: Dados validados e normalizados.

        Raises:
            FileNotFoundError: Arquivo inexistente.
            ValueError: Planilha vazia ou com dados inválidos.
            RuntimeError: Falha durante a leitura do Excel.
        """

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.file_path}"
            )

        if not self.file_path.is_file():
            raise ValueError(
                f"O caminho informado não é um arquivo: {self.file_path}"
            )

        

        try:
            df = pd.read_excel(
                self.file_path,
                engine="openpyxl"
            )

        except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
            raise ValueError(
                f"Não foi possível interpretar a planilha: {error}"
            ) from error

        except (OSError, ImportError, ValueError, BadZipFile) as error:
            raise RuntimeError(
                f"Falha ao ler o arquivo Excel: {error}"
            ) from error


        

        except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
            raise ValueError(
                f"Não foi possível interpretar a planilha: {error}"
            ) from error

        except (OSError, ImportError, ValueError) as error:
            raise RuntimeError(
                f"Falha ao ler o arquivo Excel: {error}"
            ) from error

        if df.empty:
            raise ValueError("A planilha não possui registros.")

        return validate_data(df)
