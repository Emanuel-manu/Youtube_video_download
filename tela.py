import threading
from queue import Queue, Empty
from tkinter import ttk, Tk, StringVar, Listbox, N, W, E, S, END, VERTICAL
from baixar import Menu


progress_queue = Queue()


def add_url():
    endereco = url.get().strip()

    if endereco:
        menu.input_url(endereco)
        url.set("")
        list_display.insert(END, endereco)


def download_worker():
    tipo = type_selector.get()
    if tipo not in ("audio", "video"):
        return

    menu.download(tipo, progress_queue.put)


def download_start():
    threading.Thread(
        target=download_worker,
        daemon=True
    ).start()


def update_progress():
    try:
        while True:
            progress = progress_queue.get_nowait()
            progress_bar["value"] = progress

    except Empty:
        pass

    root.after(100, update_progress)


root = Tk()
root.title("Downloader")

menu = Menu()

mainframe = ttk.Frame(root, padding=(12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

url = StringVar()

url_entry = ttk.Entry(
    mainframe,
    width=40,
    textvariable=url
)
url_entry.grid(column=0, row=0, padx=5, pady=5)


url_add_button = ttk.Button(
    mainframe,
    text="Adicionar",
    command=add_url
)
url_add_button.grid(column=1, row=0, padx=5, pady=5)

type_selector = ttk.Combobox(
    mainframe,
    values=["audio", "video"],
    state="readonly"
)
type_selector.grid(column=0, row=1, padx=5, pady=5)

download_button = ttk.Button(
    mainframe,
    text="Download",
    command=download_start
)
download_button.grid(column=2, row=0, padx=5, pady=5)

clear_button = ttk.Button(
    mainframe,
    text="Limpar",
    command=menu.clear_list
)
clear_button.grid(column=2, row=2, padx=5, pady=5)

list_display = Listbox(
    mainframe,
    width=50,
    height=10
)
list_display.grid(column=0, row=2, padx=5, pady=5)


scroll = ttk.Scrollbar(
    mainframe,
    orient=VERTICAL,
    command=list_display.yview
)
scroll.grid(column=1, row=2, sticky=(N, S))

list_display.configure(yscrollcommand=scroll.set)

progress_bar = ttk.Progressbar(
    mainframe,
    orient="horizontal",
    length=300,
    mode="determinate",
    maximum=100,
    value=0
)

progress_bar.grid(
    column=0,
    row=3,
    columnspan=2,
    padx=5,
    pady=10
)

end_button = ttk.Button(
    mainframe,
    text="Fechar",
    command=root.quit
)
end_button.grid(column=2, row=3, padx=5, pady=5)

root.after(100, update_progress)

root.mainloop()
