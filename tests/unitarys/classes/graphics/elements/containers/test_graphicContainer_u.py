"""extra import"""
import math
import unittest
from unittest import mock

"""core imports"""
from classes.graphics.elements.containers.graphicContainer import *
from tests.commons.commonElementTests_u import *

class Test_graphicContainer_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the GraphicContainer

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                elements
                containers
                get cells
                fewer columns
                place elements
                maximum row height
                locked element is placed
                restore informations
                redraw all
                replace elements
                rows of an element
                wider elements
                sections
    """

    coreClass = GraphicContainer
    values = {"containerColumns": 2, "containerSpacing": 5, "containerColumnWidth": 150, "containerRowHeight": 50, "containerMaximumRowHeight": 60}
    badValues = {"containerColumns": [-1, "1", 51], "containerSpacing": [-1, "1"], "containerColumnWidth": [-1, "1"], "containerRowHeight": [-1, "1"], "containerMaximumRowHeight": [-1, "1"]}

    def test_elements(self):
        child = GraphicElement(elementName="child", readOnly=False)
        assert self.instance.add_element(child) == True
        assert self.instance.get_elements() == {"child": child}
        assert self.instance.get_element("child") is child
        assert self.instance.contains(child) == True

        # the dict is a copy
        self.instance.get_elements().clear()
        assert self.instance.get_element("child") is child

        for badElement in [child, GraphicElement(), "child", None, self.instance]:
            assert self.instance.add_element(badElement) == False

        assert self.instance.remove_element("unknown") == False
        assert self.instance.remove_element("child") == True
        assert self.instance.get_element("child") is None
        assert self.instance.contains(child) == False

    def test_containers(self):
        inside = GraphicContainer(elementName="inside", readOnly=False)
        child = GraphicElement(elementName="child", readOnly=False)
        assert inside.add_element(child) == True
        assert self.instance.add_element(inside) == True
        assert self.instance.get_element("child") is child
        assert self.instance.contains(child) == True

        # a container can not contain itself
        assert inside.add_element(self.instance) == False

    def test_get_cells(self):
        for name, columns, rows in [("a", 1, 2), ("b", 1, 1), ("c", 1, 1), ("d", 9, 1), ("e", 1, 1)]:
            self.instance.add_element(GraphicElement(elementName=name, elementColumns=columns, elementRows=rows, readOnly=False))

        assert self.instance.get_cells(2) == {"a": (0, 0, 1, 2), "b": (1, 0, 1, 1), "c": (1, 1, 1, 1), "d": (0, 2, 2, 1), "e": (0, 3, 1, 1)}

        # a hidden element takes no place
        self.instance.get_element("a").elementIsVisible = False
        assert self.instance.get_cells(2)["b"] == (0, 0, 1, 1)
        assert self.instance.get_cells(0) == {}

    def test_fewer_columns(self):
        self.instance.update({"containerColumns": 4, "containerColumnWidth": 100, "containerSpacing": 10})

        for width, columnsCount in [(1000, 4), (430, 4), (429, 3), (320, 3), (210, 2), (50, 1), (0, 1)]:
            assert self.instance.get_columns_count(width) == columnsCount

        # the elements fill the holes on their right
        for name, columns, rows in [("a", 1, 2), ("b", 2, 1), ("c", 1, 1), ("d", 2, 1)]:
            self.instance.add_element(GraphicElement(elementName=name, elementColumns=columns, elementRows=rows, readOnly=False))

        assert self.instance.get_cells(4) == {"a": (0, 0, 1, 2), "b": (1, 0, 2, 1), "c": (3, 0, 1, 1), "d": (1, 1, 2, 1)}
        assert self.instance.get_cells(3) == {"a": (0, 0, 1, 2), "b": (1, 0, 2, 1), "c": (1, 1, 2, 1), "d": (0, 2, 3, 1)}
        assert self.instance.get_cells(1) == {"a": (0, 0, 1, 2), "b": (0, 2, 1, 1), "c": (0, 3, 1, 1), "d": (0, 4, 1, 1)}

    def test_place_elements(self):
        self.instance.update({"containerSpacing": 10, "containerRowHeight": 0, "containerMaximumRowHeight": 0, "containerColumnWidth": 0})
        self.instance.create_widget()
        a = GraphicElement(elementName="a", readOnly=False)
        b = GraphicElement(elementName="b", readOnly=False)
        self.instance.add_element(a)
        self.instance.add_element(b)

        if self.coreClass is GraphicContainer:
            assert a.get_widget().geometry().getRect() == (0, 0, 95, 100)
            assert b.get_widget().geometry().getRect() == (105, 0, 95, 100)

        # the description of the element does not depend on the screen
        assert a.elementArea == [0, 0, 0, 0]

        assert a.get_widget() is not None
        assert self.instance.remove_element("a") == True
        assert a.get_widget() is None

        # without columns, each element keeps its place
        self.instance.containerColumns = 0
        b.place([1, 2, 3, 4])
        self.instance.place_elements()
        assert b.get_widget().geometry().getRect() == (1, 2, 3, 4)

    def test_maximum_row_height(self):
        self.instance.update({"containerColumns": 1, "containerSpacing": 0, "containerRowHeight": 0, "containerMaximumRowHeight": 30})
        self.instance.create_widget()
        elements = [GraphicElement(elementName=name, readOnly=False) for name in ["a", "b"]]

        for element in elements:
            self.instance.add_element(element)

        # the rows stay at the top
        assert [element.get_widget().height() for element in elements] == [30, 30]
        assert elements[1].get_widget().y() - elements[0].get_widget().y() == 30

    def test_locked_element_is_placed(self):
        self.instance.update({"containerSpacing": 0, "containerRowHeight": 0, "containerColumnWidth": 0})
        self.instance.create_widget()
        child = GraphicElement(elementName="child")
        self.instance.add_element(child)
        assert child.get_widget().width() > 0

    def test_restore_informations(self):
        old = GraphicElement(elementName="old", readOnly=False)
        self.instance.add_element(old)
        other = self.create()
        other.add_element(GraphicElement(elementName="new", readOnly=False))
        self.instance.create_widget()
        assert self.instance.from_dict(other.to_dict()) == True
        assert list(self.instance.get_elements()) == ["new"]
        assert self.instance.get_element("new").get_widget() is not None
        assert old.get_widget() is None

        # two times the same name, or a class which is not an element: nothing changes
        data = other.to_dict()

        for elements in [data["containerElements"] * 2, [{"className": "File"}], [None], None]:
            assert self.instance.from_dict(data | {"containerElements": elements}) == False
            assert list(self.instance.get_elements()) == ["new"]

    def test_redraw_all(self):
        inside = GraphicContainer(elementName="inside", readOnly=False)
        child = GraphicElement(elementName="child", readOnly=False)
        inside.add_element(child)
        self.instance.add_element(inside)
        self.instance.create_widget()
        inside._picture = "old"
        child._picture = "old"
        self.instance.redraw_all()
        assert (inside._picture, child._picture) == (None, None)

    def test_replace_elements(self):
        kept = GraphicElement(elementName="kept", readOnly=False)
        old = GraphicElement(elementName="old", readOnly=False)
        new = GraphicElement(elementName="new", readOnly=False)
        assert self.instance.replace_elements([old, kept]) == True
        self.instance.create_widget()
        keptWidget = kept.get_widget()
        assert self.instance.replace_elements([kept, new]) == True
        assert list(self.instance.get_elements()) == ["kept", "new"]
        assert (kept.get_widget() is keptWidget, old.get_widget(), new.get_widget() is not None) == (True, None, True)

        # a bad list: nothing changes
        parent = self.create(elementName="parent")
        parent.add_element(self.instance)

        for elements in [None, [5], [new, new], [GraphicElement()], [self.instance], [parent]]:
            assert self.instance.replace_elements(elements) == False

        assert list(self.instance.get_elements()) == ["kept", "new"]
        assert self.coreClass().replace_elements([]) == False

    def test_rows_of_an_element(self):
        class HighElement(GraphicElement):
            neededHeight = 0

            def get_rows_count(self, width, rowHeight):
                return max(1, math.ceil(self.neededHeight / rowHeight))

        element = HighElement(elementName="high", readOnly=False)

        # rows of 50 pixels, spaces of 5 pixels: 3 rows give 160 pixels
        for neededHeight, rows in [(10, 1), (50, 1), (51, 2), (105, 2), (106, 3), (160, 3), (161, 4)]:
            element.neededHeight = neededHeight
            assert self.instance.get_element_rows(element, 100) == rows

    def test_wider_elements(self):
        class TextElement(GraphicElement):
            def get_rows_count(self, width, rowHeight):
                return 1 if width > 250 else 3

        # alone on its row, the element becomes wider: it needs fewer rows
        self.instance.containerColumns = 4
        self.instance.add_element(TextElement(elementName="text", elementColumns=2, readOnly=False))
        self.instance.add_element(GraphicElement(elementName="other", elementColumns=3, readOnly=False))
        assert self.instance.get_cells(3, 100) == {"text": (0, 0, 3, 1), "other": (0, 1, 3, 1)}

    def test_sections(self):
        for name, columns in [("title", 2), ("first", 1), ("secondTitle", 2), ("second", 1), ("third", 1)]:
            self.instance.add_element(GraphicElement(elementName=name, elementColumns=columns, readOnly=False))

        assert self.instance.get_cells(2)["second"] == (1, 1, 1, 1)
        self.instance.keepsSections = True
        assert [self.instance.get_cells(2)[name][:2] for name in ["first", "secondTitle", "second", "third"]] == [(0, 1), (0, 2), (0, 3), (1, 3)]

    def test_return_method(self):
        received = []
        fields = [GraphicElement.get_element_class(className)(elementName=name, readOnly=False) for name, className in [("name", "TextInput"), ("password", "PasswordInput")]]

        for element in [*fields, GraphicElement(elementName="other", readOnly=False)]:
            self.instance.add_element(element)

        QtTool.show_widget(self.instance.create_widget())
        assert (self.instance.get_text_inputs(), self.instance.set_return_method(None)) == (fields, False)
        assert self.instance.set_return_method(lambda: received.append("called")) == True

        # the other field is empty: it receives the keyboard
        fields[0].receive_text("tetrew")

        with mock.patch.object(fields[1], "give_focus") as giveFocus:
            QTest.keyClick(fields[0]._field, Qt.Key.Key_Return)

        assert (giveFocus.call_count, received) == (1, [])
        fields[1].receive_text("secret")
        QTest.keyClick(fields[1]._field, Qt.Key.Key_Enter)
        assert received == ["called"]

        # an empty field keeps the keyboard: the program says what is missing
        fields[0].receive_text("")
        fields[1].receive_text("")
        QTest.keyClick(fields[0]._field, Qt.Key.Key_Return)
        assert received == ["called", "called"]
