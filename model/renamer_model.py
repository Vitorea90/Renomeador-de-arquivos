import os


class RenamerModel:
    def __init__(self):
        self.folder_path = ""
        self.files = []

    def set_folder(self, path: str):
        """Define a pasta e carrega os arquivos dela."""
        self.folder_path = path
        self.files = [
            f for f in os.listdir(path)
            if os.path.isfile(os.path.join(path, f))
        ]

    def preview_renames(self, text_to_remove: str) -> list[dict]:
        """Retorna uma lista de dicts com nome original e novo nome."""
        previews = []
        for filename in self.files:
            new_name = filename.replace(text_to_remove, "")
            previews.append({
                "original": filename,
                "new": new_name,
                "changed": new_name != filename
            })
        return previews

    def apply_renames(self, text_to_remove: str) -> tuple[int, list[str]]:
        """
        Aplica a renomeação nos arquivos.
        Retorna (quantidade_renomeada, lista_de_erros).
        """
        count = 0
        errors = []
        for filename in self.files:
            new_name = filename.replace(text_to_remove, "")
            if new_name != filename:
                old_path = os.path.join(self.folder_path, filename)
                new_path = os.path.join(self.folder_path, new_name)
                try:
                    os.rename(old_path, new_path)
                    count += 1
                except Exception as e:
                    errors.append(f"{filename}: {e}")
        return count, errors
