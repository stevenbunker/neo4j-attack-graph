import csv
import pandas as pd
from pathlib import Path
from pprint import pprint
import logging

logging.basicConfig(
    level=logging.WARNING
)

logger = logging.getLogger(__name__)

data_dir:Path = Path("./data")


def get_relationship_headers(file_parts, df:pd.DataFrame)->list:
    headers:pd.Series = df.dtypes
    new_headers:list = []
    for header, d_type in headers.items():
        match header:
            case "from":
                new_headers.append(f"{header}:START_ID({file_parts[2]})")
            case "to":
                new_headers.append(f"{header}:END_ID({file_parts[0]})")
            case "label" :
                new_headers.append(f"{header}:TYPE")
            case _ :
                new_headers.append(header)
    return new_headers

def get_node_headers(file_name:str, df:pd.DataFrame)->list:
    headers:pd.Series = df.dtypes
    new_headers:list = []
    for header, d_type in headers.items():
        match header, d_type:
            case "id", _ :
                new_headers.append(f"id:ID({file_name})")
            case "label", _ :
                new_headers.append(f":LABEL")
            case _ , "float64":
                new_headers.append(f"{header}:double")
            case _ , "int64":
                new_headers.append(f"{header}:int")
            case _ , "bool":
                new_headers.append(f"{header}:boolean")
            case _, "string":
                new_headers.append(header)
            case _, _:
                logger.error(
                    f"file: {file_name}\nHeader: {header}\ntype: {d_type}"
                )
                raise TypeError
    return new_headers

def main(file_path:Path=data_dir):

    nodes_path:Path = data_dir / "processed" / "nodes"
    rels_path:Path = data_dir / "processed" / "relationships"

    nodes_path.mkdir(parents=True, exist_ok=True)
    rels_path.mkdir(parents=True, exist_ok=True)

    for file in file_path.glob("*.csv"):
        file_name:str = file.stem
        logger.info(f"Starting file: {file_name}")
        file_parts:list = file_name.split("-")
        
        with open(file, 'r') as in_csv:
            data = pd.read_csv(in_csv, keep_default_na=False)

            if len(file_parts) == 3:
                new_headers = get_relationship_headers(file_parts, data)
                output_name = rels_path / file.name
                data['label'] = file_parts[1]

            elif len(file_parts) == 1:
                new_headers = get_node_headers(file_name, data)
                output_name = nodes_path / file.name

            else:
                logger.error(f"File name: {file_name}\nNot Parsed")
                output_name = None

        with open(output_name, 'w+', newline="\n") as out_csv:
            data.to_csv(
                out_csv,
                header=new_headers,
                index=False
            )

if __name__ == "__main__":
    main()