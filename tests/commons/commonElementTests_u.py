"""extra import"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testGraphics import *

"""core imports"""
from globalValues import *
from classes.graphics.elements.graphicElement import GraphicElement

class ElementTests(GraphicTests):
    """
        mother of the tests of the graphic elements: each test has a new theme and a new registry

            each test class gives:
                coreClass: class to test
                values: a conform value for each attribute added by the class
    """
    coreClass = None
    values = {}

    def setUp(self):
        GraphicTests.setUp(self)
        GraphicElement.graphicTheme = None
        GraphicElement.classRegistry = None
        GraphicElement.displayScale = 1.0
        self.instance = self.create()

    def tearDown(self):
        self.instance.remove_widget()
        GraphicElement.graphicTheme = None
        GraphicElement.classRegistry = None
        GraphicElement.displayScale = 1.0
        # a method of an element which raises an error is not seen by the test without this list
        errors = self.receivedErrors
        GraphicTests.tearDown(self)
        assert errors == [], errors

    def create(self, **values):
        """
            method used for create an element of the tested class, which can be modified

                return:
                    GraphicElement
        """
        return self.coreClass(**({"elementName": "tested", "elementArea": [10, 20, 200, 100], "readOnly": False} | self.values | values))

    def get_picture(self, element, width: int = 200, height: int = 100):
        """
            method used for draw an element in memory

                return:
                    QImage
        """
        return self.draw_in_picture(element.draw, width, height)

    def get_colors(self, picture):
        """
            method used for get the names of all the colors of a picture

                return:
                    set
        """
        return {picture.pixelColor(x, y).name() for x in range(picture.width()) for y in range(picture.height()) if picture.pixelColor(x, y).alpha() == 255}

class CommonElementTests_u(ElementTests, CommonClassTests_u):
    """
        unitary tests shared by all the graphic elements

            each test class gives also:
                badValues: values refused by each attribute added by the class ({name: list of values})

            test list (in addition to the tests of CommonClassTests_u):
                class conformity
                creation
                bad creation
                setters
                locked class
                check methods
                update
                from_dict
                __str__
                drawing
    """
    badValues = {}

    def test_class_conformity(self):
        assert issubclass(self.coreClass, GraphicElement)
        assert self.instance.isConform == True
        assert (self.instance.classType, self.instance.className) == (self.coreClass.__name__, self.coreClass.__name__)

        basicElement = self.coreClass()
        assert basicElement.readOnly == True
        assert basicElement.isConform == True
        assert (basicElement.elementArea, basicElement.elementIsVisible, basicElement.elementIsEnabled) == ([0, 0, 0, 0], True, True)

    def test_creation(self):
        for name, value in self.values.items():
            assert getattr(self.instance, name) == value
            assert self.instance.to_dict()[name] == value

    def test_bad_creation(self):
        for name, badValues in self.badValues.items():
            for value in badValues:
                with self.assertRaises(TypeError):
                    self.coreClass(**{name: value})

    def test_setters(self):
        element = self.coreClass(readOnly=False)

        for name, value in self.values.items():
            version = element.instanceVersion
            setattr(element, name, value)
            assert getattr(element, name) == value
            assert element.instanceVersion == version + 1

        for name, badValues in self.badValues.items():
            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(element, name, value)

    def test_locked_class(self):
        element = self.coreClass()

        for name, value in self.values.items():
            with self.assertRaises(PermissionError):
                setattr(element, name, value)

        assert element.update(self.values) == False
        assert element.from_dict(self.instance.to_dict()) == False

    def test_check_methods(self):
        for name, badValues in self.badValues.items():
            assert getattr(self.instance, f"check_{name}_conformity")() == True

            for value in badValues:
                element = self.create()
                setattr(element, f"_{name}", value)
                assert getattr(element, f"check_{name}_conformity")() == False
                assert element.check_attributes_conformity() == False
                assert element.to_dict() == {}
                assert str(element) == NOT_CONFORM_TEXT

        # the attributes of the mother are checked too
        element = self.create()
        element._id = "1"
        assert element.check_attributes_conformity() == False

    def test_update(self):
        element = self.coreClass(readOnly=False)
        assert element.update(self.values | {"elementName": "updated", "unknown": 1}) == True
        assert element.elementName == "updated"

        for name, value in self.values.items():
            assert getattr(element, name) == value

        # an attribute of the mother
        assert element.update({"description": "new description"}) == True
        assert element.description == "new description"
        assert element.update({"unknown": 1}) == False
        assert element.update(False) == False

    def test_from_dict(self):
        element = self.coreClass(readOnly=False)
        assert element.from_dict(self.instance.to_dict()) == True
        assert element.elementArea == [10, 20, 200, 100]

        for name, value in self.values.items():
            assert getattr(element, name) == value

        # a bad value: nothing changes
        data = element.to_dict()

        for name, badValues in ({"elementColumns": [0]} | self.badValues).items():
            assert element.from_dict(data | {"elementName": "bad", name: badValues[0]}) == False
            assert element.to_dict() == data

        assert element.from_dict({}) == False
        assert element.from_dict(False) == False

    def test__str__(self):
        for name in self.values:
            assert f"{name}: " in str(self.instance)

    def test_drawing(self):
        # all the sizes are possible, also an empty one
        for width, height in [(200, 100), (1, 1), (5, 300), (300, 5)]:
            assert self.get_picture(self.instance, width, height) is not None

        self.instance.draw_parts(None, 0, 0)

        # a disabled element is drawn too
        self.instance.elementIsEnabled = False
        assert self.get_picture(self.instance) is not None
