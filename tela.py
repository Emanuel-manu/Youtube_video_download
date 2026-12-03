import threading
from queue import Queue, Empty
from tkinter import ttk, Tk, StringVar, Listbox, N, W, E, S, END, VERTICAL
from baixar import Menu


def add_url():
    menu.clear_error()
    error.set(menu.error)
    endereco = url.get().strip()

    if endereco:
        if menu.check_url(endereco):
            menu.input_url(endereco)
            url.set("")
            list_display.insert(END, endereco)
        else:
            error.set(menu.error)
            url.set("")


def clear():
    menu.clear_error()
    error.set(menu.error)
    menu.clear_list()
    list_display.delete(0, END)


def download_worker():
    tipo = type_selector.get()
    menu.download(tipo, progress_queue.put)
    error.set(menu.error)


def download_start():
    error.set(menu.error)
    menu.clear_error()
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
error = StringVar()

progress_queue = Queue()
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Accent.TButton",
    foreground="black",
    background="white",
    font=("Arial", 10, "bold"),
)

# botões
url_add_button = ttk.Button(
    mainframe,
    text="Adicionar",
    command=add_url,
    style="Accent.TButton"
)
url_add_button.grid(column=2, row=0, padx=5, pady=5)

download_button = ttk.Button(
    mainframe,
    text="Download",
    command=download_start,
    style="Accent.TButton"
)
download_button.grid(column=0, row=1, padx=5, pady=5)

clear_button = ttk.Button(
    mainframe,
    text="Limpar",
    command=clear,
    style="Accent.TButton"
)
clear_button.grid(column=0, row=2, padx=5, pady=5)

end_button = ttk.Button(
    mainframe,
    text="Fechar",
    command=root.quit,
    style="Accent.TButton"
)
end_button.grid(column=0, row=3, padx=5, pady=5)


# Inputs
url_entry = ttk.Entry(
    mainframe,
    width=40,
    textvariable=url,
    font=("Arial", 10, "bold"),
)
url_entry.grid(column=1, row=0, padx=5, pady=5)

type_selector = ttk.Combobox(
    mainframe,
    values=["audio", "video"],
    state="readonly",
    font=("Arial", 10, "bold")
)
type_selector.grid(column=1, row=1, padx=5, pady=5)


# Displays
list_display = Listbox(
    mainframe,
    width=50,
    height=10,
    font=("Arial", 10, "bold")
)
list_display.grid(column=1, row=2, padx=5, pady=5)

scroll = ttk.Scrollbar(
    mainframe,
    orient=VERTICAL,
    command=list_display.yview
)
scroll.grid(column=2, row=2, sticky=(N, S))

list_display.configure(yscrollcommand=scroll.set)

error_display = ttk.Label(
    mainframe,
    textvariable=error,
    width=12.5,
    anchor="center",
    font=("Arial", 10, "bold")
)
error_display.grid(column=3, row=2, padx=5, pady=5)

url_label = ttk.Label(
    mainframe,
    text="Insira a url",
    width=10,
    anchor="center",
    font=("Arial", 10, "bold")
)
url_label.grid(column=0, row=0, padx=5, pady=5)


# Barra de progresso
progress_bar = ttk.Progressbar(
    mainframe,
    orient="horizontal",
    length=300,
    mode="determinate",
    maximum=100,
    value=0
)
progress_bar.grid(
    column=1,
    row=3,
    columnspan=2,
    padx=5,
    pady=10
)


root.after(100, update_progress)

root.mainloop()
