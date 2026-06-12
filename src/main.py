import fire
from chunk_files import extract_archive

class RACLI:
    """Bad GUI"""
    
    def index(self, max_chunk_size: int = 2000) -> None:
        pass

    def search(self, query: str, k: int = 5) -> None:
        pass

    def search_dataset(self, dataset_path: str, k: int, save_directory: str) -> None:
        pass

    def answer(self, query: str, k: int = 5) -> None:
        pass

    def answer_dataset(self, student_search_results_path: str, save_directory: str) -> None:
        pass

    def evaluate(self, student_answer_path: str, dataset_path: str, k: int, max_context_length: int) -> None:
        pass

if __name__ == '__main__':
    fire.Fire(RACLI)