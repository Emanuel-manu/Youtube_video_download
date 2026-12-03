from pytubefix import YouTube
import requests


class Menu:
    """
    Classe que representa o menu do programa.
    """
    def __init__(self):
        self.lista_url = []
        self.url = ""
        self.error = ""

    def clear_error(self):
        self.error = ""
        return

    def input_url(self, url):
        """
        Adiciona a url do vídeo na lista de urls
        """
        self.lista_url.append(url)
        self.url = ""

    def download_audio_only(self, progress_callback=None):
        """
        Baixa os vídeos e os converte para arquivo de áudio
        """
        self.download("audio", progress_callback)

    def download_video(self, progress_callback=None):
        """
        Baixa os vídeos e os converte para arquivo de vídeo
        """
        self.download("video", progress_callback)

    def clear_list(self):
        """
        Limpa a lista de urls e retorna ao menu principal
        """
        self.lista_url.clear()

    def download(self, tipo, progress_callback=None):
        """
        Baixa os vídeos da lista de urls e os converte para o tipo especificado
        """
        if not self.lista_url:  # Verifica se a lista esta vázia
            self.error = "Lista vazia"
            return

        if tipo not in ("audio", "video"):
            self.error = "Tipo inválido."
            return

        for url in self.lista_url:
            def update_progress(stream, chunk, bytes_remaining):
                total_size = stream.filesize

                if total_size:
                    progress = (
                        (total_size - bytes_remaining)
                        / total_size
                    ) * 100

                    if progress_callback:
                        progress_callback(progress)

            try:
                yt = YouTube(url, on_progress_callback=update_progress)

                if tipo == "audio":
                    stream = yt.streams.get_audio_only()
                    print()

                elif tipo == "video":
                    stream = yt.streams.get_highest_resolution()
                    print()

                if stream:
                    if progress_callback:
                        progress_callback(0)

                    stream.download()

                    if progress_callback:
                        progress_callback(100)

                else:
                    self.error = "Fluxo não encontrado."

            except Exception as erro:
                self.error = f"Erro ao baixar: {erro}."

    def check_url(self, url) -> bool:
        try:
            requests.get(url, timeout=5)
            return True
        except requests.exceptions.MissingSchema:
            self.error = "Url inválida."
            return False
