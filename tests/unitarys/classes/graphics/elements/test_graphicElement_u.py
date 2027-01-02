"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.graphicElement import *
from tests.commons.commonElementTests_u import *

class Test_graphicElement_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the GraphicElement

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                shared values
                get element class
                parts
                kept picture
                unchanged element
                without widget
                place
                display scale
                locked place
                gestures
    """

    coreClass = GraphicElement
    values = {"elementColumns": 2, "elementRows": 3, "elementIsVisible": True, "elementIsEnabled": True}
    badValues = {"elementName": [1, None], "elementArea": [[1, 2, 3], (0, 0, 1, 1), [0, 0, -1, 1], "a"], "elementColumns": [0, "1", True, 51], "elementRows": [0, "1", True, 51], "elementIsVisible": [1, "True"], "elementIsEnabled": [1, "True"]}

    def test_shared_values(self):
        theme = GraphicTheme(themeName="sea")
        registry = ClassRegistry(readOnly=False)
        assert (GraphicElement.set_graphic_theme(theme), GraphicElement.set_graphic_theme("sea")) == (True, False)
        assert (GraphicElement.set_class_registry(registry), GraphicElement.set_class_registry(None)) == (True, False)
        assert GraphicElement.get_graphic_theme() is theme
        assert GraphicElement.get_class_registry() is registry

    def test_get_element_class(self):
        assert GraphicElement.get_element_class("GraphicElement") is GraphicElement

        for name in ["Unknown", "File", ""]:
            with self.assertRaises(KeyError):
                GraphicElement.get_element_class(name)

    def test_parts(self):
        assert self.instance.get_parts() == {}
        part = self.instance.add_part("text", "TextPart", partText="hello")
        assert self.instance.get_part("text") is part
        assert self.instance.get_part("unknown") is None
        assert self.get_colors(self.get_picture(self.instance)) == set()

        part.elementArea = [0, 0, 200, 100]
        assert self.get_colors(self.get_picture(self.instance)) != set()
        part.elementIsVisible = False
        assert self.get_colors(self.get_picture(self.instance)) == set()

    def test_kept_picture(self):
        drawings = []
        self.instance.keepsPicture = True
        self.instance.draw_parts = lambda *values: drawings.append(values[1:])
        self.get_picture(self.instance)
        self.get_picture(self.instance)
        assert drawings == [(200, 100)]
        self.get_picture(self.instance, 50, 50)
        self.instance.redraw()
        self.get_picture(self.instance, 50, 50)
        assert drawings == [(200, 100), (50, 50), (50, 50)]

    def test_unchanged_element(self):
        drawings = []
        widget = QtTool.create_widget()
        self.instance.draw_parts = lambda *values: drawings.append(values[1:])

        # without widget, the element is drawn each time
        self.get_picture(self.instance)
        self.get_picture(self.instance)
        assert len(drawings) == 2

        # shown and unchanged: the second drawing is kept, a change or a new size removes it
        self.instance.create_widget(widget)
        drawings.clear()

        for _ in range(4):
            self.get_picture(self.instance)

        assert len(drawings) == 2
        self.instance.elementColumns = 4
        self.get_picture(self.instance)
        assert len(drawings) == 3
        self.get_picture(self.instance, 50, 50)
        assert drawings[-1] == (50, 50)
        assert self.instance.remove_widget() == True
        QtTool.delete_widget(widget)

    def test_without_widget(self):
        assert (self.instance.get_widget(), self.instance.redraw(), self.instance.remove_widget()) == (None, False, False)
        assert self.instance.place([1, 2, 3, 4]) == True
        assert self.instance.place([1, 2, 3]) == False
        assert self.instance.elementArea == [1, 2, 3, 4]

    def test_place(self):
        window = QtTool.create_window("test", 400, 300)
        widget = self.instance.create_widget(window)
        assert (widget.x(), widget.y(), widget.width(), widget.height()) == (10, 20, 200, 100)
        assert self.instance.place([1, 2, 30, 40]) == True
        assert (widget.x(), widget.y(), widget.width(), widget.height()) == (1, 2, 30, 40)

        # shown a second time: the old widget is removed
        assert self.instance.create_widget(window) is not widget
        self.instance.remove_widget()

    def test_display_scale(self):
        assert GraphicElement.get_theme_size("text") == GRAPHIC_THEME_SIZES["text"]

        for width, height, scale in [(GRAPHIC_WINDOW_WIDTH * 2, GRAPHIC_WINDOW_HEIGHT * 2, 2), (10, 10, GRAPHIC_MINIMUM_SCALE), (100000, 100000, GRAPHIC_MAXIMUM_SCALE), (100000, GRAPHIC_WINDOW_HEIGHT, 1)]:
            assert GraphicElement.set_display_scale(width, height) == True
            assert GraphicElement.set_display_scale(width, height) == False
            assert (GraphicElement.displayScale, GraphicElement.scale(10)) == (scale, 10 * scale)

        assert self.instance.move_widget((0, 0, 1, 1)) == False

    def test_locked_place(self):
        element = GraphicElement()

        for name, value in [("elementName", "a"), ("elementArea", [1, 2, 3, 4])]:
            with self.assertRaises(PermissionError):
                setattr(element, name, value)

    def test_gestures(self):
        calls = []
        assert self.instance.set_gesture_method("unknown", print) == False
        assert self.instance.set_gesture_method(TOUCH_TAP, "print") == False

        for gesture in GraphicElement.get_gestures():
            assert self.instance.receive_gesture(gesture, (1, 1)) == True
            assert self.instance.set_gesture_method(gesture, lambda element, gesture=gesture: calls.append((element.elementName, gesture))) == True
            self.instance.receive_gesture(gesture, (1, 1))

        assert calls == [("tested", gesture) for gesture in GraphicElement.get_gestures()]

        # method removed, then element hidden or disabled
        assert self.instance.set_gesture_method(TOUCH_TAP, None) == True
        self.instance.receive_gesture(TOUCH_TAP, (1, 1))
        self.instance.elementIsEnabled = False
        assert self.instance.receive_gesture(TOUCH_DRAG, (1, 1)) == False
        self.instance.elementIsEnabled = True
        self.instance.elementIsVisible = False
        assert self.instance.receive_gesture(TOUCH_DRAG, (1, 1)) == False
        assert len(calls) == len(GraphicElement.get_gestures())

    def test_get_icon_path(self):
        assert os.path.isfile(GraphicElement.get_icon_path("lock")) == True
