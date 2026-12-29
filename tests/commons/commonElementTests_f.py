"""extra import"""
import threading

"""core imports"""
from tests.commons.commonElementTests_u import *

class CommonElementTests_f(ElementTests):
    """
        functional tests shared by all the graphic elements

            test scenarios:
                1. An element is saved, then another program creates it again and draws the same picture
                2. An element is shown in a window, hidden, shown again, then removed
                3. Another thread changes the element shown in a window
                4. The user changes the theme: the element is drawn with the new colors
    """

    def test_scenario_other_program(self):
        received = GraphicElement.get_class_registry().create_instance_from_dict(self.instance.to_dict(), awaitedClass=GraphicElement)
        assert type(received) is self.coreClass
        assert received == self.instance
        assert self.get_picture(received) == self.get_picture(self.instance)

    def test_scenario_window(self):
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = self.instance.create_widget(window)
        assert self.instance.get_widget() is widget
        assert widget.isVisible() == True

        self.instance.elementIsVisible = False
        assert widget.isVisible() == False
        self.instance.elementIsVisible = True
        assert widget.isVisible() == True

        assert self.instance.remove_widget() == True
        assert self.instance.get_widget() is None
        QtTool.close_widget(window)

    def test_scenario_thread(self):
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = self.instance.create_widget(window)

        thread = threading.Thread(target=lambda: self.instance.update({"elementIsVisible": False}))
        thread.start()
        thread.join()
        assert self.wait_for(lambda: widget.isVisible() == False) == True
        QtTool.close_widget(window)

    def test_scenario_theme(self):
        firstColors = self.get_colors(self.get_picture(self.instance))
        theme = GraphicElement.get_graphic_theme()
        theme.themeColors = {name: "#00ff00" for name in theme.themeColors}
        self.instance.redraw()

        for part in self.instance.get_parts().values():
            assert part.get_theme_color("accent") == "#00ff00"

        if firstColors != set():
            assert self.get_colors(self.get_picture(self.instance)) != firstColors
