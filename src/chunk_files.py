import zipfile
import tarfile
from typing import Dict
from langchain_text_splitters import RecursiveCharacterTextSplitter as rcts, Language

def extract_archive(archive_path: str) -> Dict[str, str]:
    extracted_data = {}
    if archive_path.endswith('.zip'):
        try: 
            with zipfile.ZipFile(archive_path, 'r') as archive:
                for file_info in archive.infolist():
                    filename = file_info.filename
                    if not file_info.is_dir() and filename.endswith(('.py', '.md')):
                        with archive.open(file_info) as file:
                            extracted_data[filename] = file.read().decode('utf-8')
        except FileNotFoundError:
            print(f"\n File: '{archive_path}' does not exist")
        except PermissionError: 
            print(f"\n File: '{archive_path}' not readable due to permissions")
        except Exception:
            print("Unknowed error")
                        
    elif archive_path.endswith(('.tar', '.tar.gz', '.tgz')):
        try: 
            with tarfile.open(archive_path, 'r:*') as archive:
                for member in archive.getmembers():
                    if member.isfile() and member.name.endswith(('.py', '.md')):
                        file = archive.extractfile(member)
                        if file:
                            extracted_data[member.name] = file.read().decode('utf-8')
        except FileNotFoundError:
            print(f"\n File: '{archive_path}' does not exist")
        except PermissionError: 
            print(f"\n File: '{archive_path}' not readable due to permissions")
        except Exception:
            print("Unknowed error")
                        
    else:
        print(f"Format not adapted :'{archive_path}'")
        
    return extracted_data


def butcher(extracted_data: dict[str: str], max_chunk_size: int) -> dict[str, list[dict[str, int | str]]]:
    result = {}
    for file_name, data in extracted_data.items():
        all_chunks = []
        if file_name.endswith(".py"):
            splitter = rcts.from_language(
                language=Language.PYTHON,
                chunk_size=max_chunk_size,
                chunk_overlap=0,
                add_start_index=True
            )
        else:
            splitter = rcts.from_language(
                language=Language.MARKDOWN,
                chunk_size=max_chunk_size,
                chunk_overlap=0,
                add_start_index=True
            )
        chunks = splitter.create_documents([data])
        for i, chunk in enumerate(chunks):
            content = chunk.page_content
            start_idx = chunk.metadata['start_index']
            end_idx = start_idx + len(content)

            curr_chunk = {}
            curr_chunk["id"] = i
            curr_chunk["file_start_idx"] = start_idx
            curr_chunk["content"] = content
            curr_chunk["file_end_idx"] = end_idx
            all_chunks.append(curr_chunk)
        result[file_name] = all_chunks
    return result    