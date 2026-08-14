import pandas as pd


def read_csv(file_path):
    """
    Read a CSV file and return it as a Pandas DataFrame.
    """

    try:
        df = pd.read_csv(file_path)

        if df.empty:
            raise ValueError("The uploaded CSV file is empty.")

        return df

    except FileNotFoundError:
        raise FileNotFoundError("CSV file was not found.")

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file contains no data.")

    except pd.errors.ParserError:
        raise ValueError("The CSV file could not be parsed.")

    except Exception as e:
        raise Exception(f"Error reading CSV file: {e}")