"""core imports"""
from tests.commons.commonElementTests_u import *

class CommonElementTests_s(ElementTests):
    """
        security tests shared by all the graphic elements

            test list:
                description received with bad values
                locked element shown in a window
                the methods of the program are never saved
                the lists can not be modified from the outside
    """

    def test_bad_descriptions(self):
        data = self.instance.to_dict()
        registry = GraphicElement.get_class_registry()

        for name in data:
            for value in [None, {"a": 1}, b"1", float("nan")]:
                received = registry.create_instance_from_dict(data | {name: value}, awaitedClass=GraphicElement)
                # refused, or accepted with a conform value: never an element which is not conform
                assert received is None or received.isConform == True

        assert registry.create_instance_from_dict(data | {"className": "File", "classType": "File"}, awaitedClass=GraphicElement) is None
        assert registry.create_instance_from_dict({}, awaitedClass=GraphicElement) is None

    def test_locked_element(self):
        element = self.create(readOnly=True)
        data = element.to_dict()
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = element.create_widget(window)
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert element.to_dict() == data
        assert element.place([0, 0, 1, 1]) == False
        element.remove_widget()
        QtTool.close_widget(window)

    def test_methods_are_never_saved(self):
        self.instance.set_gesture_method(TOUCH_TAP, print)
        text = str(self.instance.to_dict()) + str(self.instance)
        assert "function" not in text
        assert "_gestureMethods" not in text

    def test_protected_area(self):
        area = [1, 2, 3, 4]
        self.instance.elementArea = area
        area[0] = "bad"
        self.instance.elementArea.append("bad")
        assert self.instance.elementArea == [1, 2, 3, 4]
