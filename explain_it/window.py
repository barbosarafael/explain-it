"""The question window. Runs with the system's Python, which has GTK on GNOME desktops.

Reads the words to show as JSON from standard input. Prints the answer as JSON, or nothing when
the person gives up. Exits with 3 when GTK is not available.
"""
import json
import sys

try:
    import gi

    gi.require_version("Gtk", "3.0")
    gi.require_version("Gdk", "3.0")
    from gi.repository import Gdk, Gtk

    if not Gtk.init_check(None)[0]:
        sys.exit(3)
except (ImportError, ValueError):
    sys.exit(3)

words = json.load(sys.stdin)
window = Gtk.Window(title=words["boxTitle"], resizable=False, window_position=Gtk.WindowPosition.CENTER)
window.set_keep_above(True)
column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16, margin=24)
window.add(column)

heading = Gtk.Label(xalign=0)
heading.set_markup(f'<span size="x-large" weight="bold">{words["boxText"]}</span>')
entry = Gtk.Entry(width_chars=42, activates_default=True)
column.add(heading)
column.add(entry)

row, sizes, group = Gtk.Box(spacing=18), {}, None
for size, label in words["boxSizes"].items():
    sizes[size] = group = Gtk.RadioButton.new_with_label_from_widget(group, label)
    row.add(sizes[size])
column.add(row)

go = Gtk.Button(label=words["boxGo"], can_default=True, halign=Gtk.Align.END)
go.get_style_context().add_class("suggested-action")
column.add(go)
window.set_default(go)


def send(_):
    question = " ".join(entry.get_text().split())
    if question:
        print(json.dumps({"question": question, "size": next(s for s, b in sizes.items() if b.get_active())}))
        Gtk.main_quit()


go.connect("clicked", send)
window.connect("destroy", Gtk.main_quit)
window.connect("key-press-event", lambda _, e: Gtk.main_quit() if e.keyval == Gdk.KEY_Escape else None)
window.show_all()
window.present()
Gtk.main()
