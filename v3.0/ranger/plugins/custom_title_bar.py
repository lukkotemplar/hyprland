from ranger.gui.widgets.titlebar import TitleBar
from ranger.gui.bar import ColoredString

orig_get_left_part = TitleBar._get_left_part

def custom_get_left_part(self, bar):
    orig_get_left_part(self, bar)
    bar.left.insert(0, ColoredString("D ", ("in_titlebar", "directory")))

TitleBar._get_left_part = custom_get_left_part
