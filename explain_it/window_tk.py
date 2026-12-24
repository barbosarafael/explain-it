"""The question window for Windows, and for other systems without GTK. Uses tkinter, part of Python."""
from . import WINDOWS

STAGE, INK, SOFT, ONE, TWO = "#fff6f2", "#1a1817", "#f7cfc4", "#990f3d", "#0d7680"
FONT = "Segoe UI" if WINDOWS else "sans-serif"


def new_window(title):
    import tkinter as tk

    if WINDOWS:
        import ctypes

        try:  # sharp text on high resolution screens
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except (AttributeError, OSError):
            pass
    root = tk.Tk()
    root.withdraw()
    root.title(title)
    root.configure(bg=STAGE, padx=28, pady=24)
    root.resizable(False, False)
    root.bind("<Escape>", lambda _: root.destroy())
    return tk, root


def button(tk, parent, words, action, color=TWO, ink="#ffffff"):
    return tk.Button(
        parent, text=words, command=action, bg=color, fg=ink, activebackground=INK, activeforeground=STAGE,
        font=(FONT, 11, "bold"), relief="flat", bd=0, padx=20, pady=8, cursor="hand2",
    )


def show(root, focus):
    """Centre the window, bring it to the front and wait until it closes."""
    root.update_idletasks()
    x = (root.winfo_screenwidth() - root.winfo_reqwidth()) // 2
    y = (root.winfo_screenheight() - root.winfo_reqheight()) // 3
    root.geometry(f"+{x}+{y}")
    root.attributes("-topmost", True)
    root.deiconify()
    root.lift()
    root.after(50, focus.focus_force)
    root.mainloop()


def ask_question(words):
    """Return (question, size), or () when the person gives up."""
    tk, root = new_window(words["boxTitle"])
    answer = []
    tk.Label(root, text=words["boxText"], bg=STAGE, fg=INK, font=(FONT, 17, "bold")).pack(anchor="w")
    entry = tk.Entry(
        root, width=44, font=(FONT, 14), bg="#ffffff", fg=INK, insertbackground=INK, relief="flat",
        highlightthickness=2, highlightbackground=SOFT, highlightcolor=TWO,
    )
    entry.pack(fill="x", pady=(14, 14), ipady=8)
    row, size = tk.Frame(root, bg=STAGE), tk.StringVar(root, next(iter(words["boxSizes"])))
    for value, label in words["boxSizes"].items():
        tk.Radiobutton(
            row, text=label, value=value, variable=size, bg=STAGE, fg=INK, activebackground=STAGE,
            activeforeground=ONE, selectcolor="#ffffff", font=(FONT, 11), highlightthickness=0,
        ).pack(side="left", padx=(0, 14))
    row.pack(anchor="w", pady=(0, 18))

    def send(_=None):
        question = " ".join(entry.get().split())
        if question:
            answer[:] = question, size.get()
            root.destroy()

    button(tk, root, words["boxGo"], send).pack(anchor="e")
    root.bind("<Return>", send)
    root.bind("<KP_Enter>", send)
    show(root, entry)
    return tuple(answer)


def ask_ready(words):
    """There is a lesson already: return "open", "new" or "" when the person gives up."""
    tk, root = new_window(words["boxTitle"])
    answer = [""]

    def pick(value):
        answer[0] = value
        root.destroy()

    tk.Label(root, text=words["boxExists"], bg=STAGE, fg=INK, font=(FONT, 14, "bold")).pack(anchor="w", pady=(0, 20))
    row = tk.Frame(root, bg=STAGE)
    button(tk, row, words["boxNew"], lambda: pick("new"), SOFT, INK).pack(side="left", padx=(0, 10))
    main = button(tk, row, words["boxOpen"], lambda: pick("open"))
    main.pack(side="left")
    row.pack(anchor="e")
    root.bind("<Return>", lambda _: pick("new" if root.focus_get() not in (main, root) else "open"))
    show(root, main)
    return answer[0]


def show_error(words, reason):
    tk, root = new_window(words["boxTitle"])
    tk.Label(root, text=words["failed"], bg=STAGE, fg=INK, font=(FONT, 14, "bold")).pack(anchor="w")
    tk.Label(root, text=reason, bg=STAGE, fg=INK, font=(FONT, 11), wraplength=460, justify="left").pack(anchor="w", pady=14)
    ok = button(tk, root, "OK", root.destroy)
    ok.pack(anchor="e")
    root.bind("<Return>", lambda _: root.destroy())
    show(root, ok)
