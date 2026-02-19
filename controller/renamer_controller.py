from model.renamer_model import RenamerModel
from view.renamer_view import RenamerView


class RenamerController:
    def __init__(self):
        self.model = RenamerModel()
        self.view = RenamerView()

        # Bind events
        self.view.btn_browse.config(command=self._on_browse)
        self.view.btn_preview.config(command=self._on_preview)
        self.view.btn_rename.config(command=self._on_rename)

        # Preview em tempo real enquanto digita
        self.view.remove_var.trace_add("write", lambda *_: self._on_preview())

    def run(self):
        self.view.mainloop()

    # ─── Handlers ──────────────────────────────────────────────────────────────

    def _on_browse(self):
        path = self.view.ask_folder()
        if not path:
            return
        self.view.folder_var.set(path)
        self.model.set_folder(path)
        self.view.set_status(f"📁  {len(self.model.files)} arquivo(s) encontrado(s) em: {path}")
        self._on_preview()

    def _on_preview(self):
        if not self.model.folder_path:
            return

        text = self.view.remove_var.get()
        previews = self.model.preview_renames(text)
        self.view.update_table(previews)

        changed = sum(1 for p in previews if p["changed"])
        if not text:
            self.view.set_status(f"📁  {len(previews)} arquivo(s) carregado(s). Digite o trecho a remover.")
        else:
            self.view.set_status(
                f"👁  Prévia: {changed} de {len(previews)} arquivo(s) serão renomeados "
                f"(removendo \"{text}\")"
            )

    def _on_rename(self):
        if not self.model.folder_path:
            self.view.show_error("Atenção", "Selecione uma pasta primeiro.")
            return

        text = self.view.remove_var.get()
        if not text:
            self.view.show_error("Atenção", "Digite o trecho que deseja remover do nome.")
            return

        previews = self.model.preview_renames(text)
        changed_count = sum(1 for p in previews if p["changed"])
        if changed_count == 0:
            self.view.show_info("Sem alterações", "Nenhum arquivo contém o trecho informado.")
            return

        count, errors = self.model.apply_renames(text)

        # Recarrega a pasta após renomear
        self.model.set_folder(self.model.folder_path)
        self._on_preview()

        if errors:
            self.view.show_error(
                "Erros ao renomear",
                f"{count} arquivo(s) renomeados com sucesso.\n\nErros:\n" + "\n".join(errors)
            )
        else:
            self.view.show_info(
                "Concluído ✅",
                f"{count} arquivo(s) renomeados com sucesso!"
            )
        self.view.set_status(f"✅  {count} arquivo(s) renomeados com sucesso.")
