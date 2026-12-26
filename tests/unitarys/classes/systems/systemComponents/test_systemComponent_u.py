"""extra import"""
import json
import unittest

"""core imports"""
from classes.systems.systemComponents.systemComponent import *

class Test_systemComponent_u(unittest.TestCase):
    """
        testing class of the SystemComponent

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                componentName
                systemId
                readonly_attributes
                check_attributes_conformity
                restore_component_informations
                update
                to_dict
                from_dict
                __str__
    """

    def setUp(self):
        self.systemComponent = SystemComponent(
            componentName="test component",
            systemId=7,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_class_conformity(self):
        assert isinstance(self.systemComponent, SystemComponent)
        assert isinstance(self.systemComponent, MainClass)

        assert self.systemComponent.id == 1
        assert self.systemComponent.componentName == "test component"
        assert self.systemComponent.systemId == 7
        assert self.systemComponent.componentType == "systemComponent"
        assert self.systemComponent.isConform == True

    def test_creation(self):
        defaultSystemComponent = SystemComponent()
        assert defaultSystemComponent.readOnly == True
        assert defaultSystemComponent.classType == "SystemComponent"
        assert defaultSystemComponent.className == "SystemComponent"
        assert defaultSystemComponent.componentType == "systemComponent"
        assert defaultSystemComponent.systemId == 0
        assert defaultSystemComponent.componentName == ""
        assert defaultSystemComponent.isConform == True

        with self.assertRaises(TypeError):
            SystemComponent(componentName=123)
        with self.assertRaises(TypeError):
            SystemComponent(systemId="bad")
        with self.assertRaises(TypeError):
            SystemComponent(componentType=123)

    """init methods tests"""
    def test__init_from_dict__(self):
        createdSystemComponent = SystemComponent.__init_from_dict__(self.systemComponent.to_dict())
        assert isinstance(createdSystemComponent, SystemComponent)
        assert createdSystemComponent == self.systemComponent
        assert createdSystemComponent.checksum == self.systemComponent.checksum

        with self.assertRaises(TypeError):
            SystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponent = SystemComponent.__init_from_json__(self.systemComponent.to_json())
        assert isinstance(createdSystemComponent, SystemComponent)
        assert createdSystemComponent == self.systemComponent
        assert createdSystemComponent.checksum == self.systemComponent.checksum

        with self.assertRaises(TypeError):
            SystemComponent.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            SystemComponent.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdSystemComponent = SystemComponent.__init_from_bytes__(self.systemComponent.to_bytes())
        assert isinstance(createdSystemComponent, SystemComponent)
        assert createdSystemComponent == self.systemComponent
        assert createdSystemComponent.checksum == self.systemComponent.checksum

        with self.assertRaises(TypeError):
            SystemComponent.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            SystemComponent.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_componentName(self):
        self.systemComponent.componentName = "new component"
        assert self.systemComponent.componentName == "new component"

        with self.assertRaises(TypeError):
            self.systemComponent.componentName = 123
        assert self.systemComponent.componentName == "new component"

        self.systemComponent.lock()
        with self.assertRaises(PermissionError):
            self.systemComponent.componentName = "new component"

    def test_systemId(self):
        self.systemComponent.systemId = 8
        assert self.systemComponent.systemId == 8

        with self.assertRaises(TypeError):
            self.systemComponent.systemId = "bad"
        assert self.systemComponent.systemId == 8

        self.systemComponent.lock()
        with self.assertRaises(PermissionError):
            self.systemComponent.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType"]:
            value = getattr(self.systemComponent, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.systemComponent, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("componentName", 123),
            ("systemId", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.systemComponent, f"_{attributeName}")
            setattr(self.systemComponent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponent.check_attributes_conformity() == False
            assert self.systemComponent.to_dict() == {}
            assert str(self.systemComponent) == NOT_CONFORM_TEXT

            setattr(self.systemComponent, f"_{attributeName}", value)
            assert getattr(self.systemComponent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponent.check_attributes_conformity() == True

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.systemComponent.to_dict()
        assert self.systemComponent.restore_component_informations(data) == True

        for key, badValue in [
            ("componentName", 123),
            ("systemId", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.systemComponent.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.systemComponent.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.systemComponent.to_dict() == data

    """update methods tests"""
    def test_update(self):
        assert self.systemComponent.update({
            "componentName": "new component",
            "systemId": 8,
            "description": "updated"
        }) == True
        assert self.systemComponent.componentName == "new component"
        assert self.systemComponent.systemId == 8
        assert self.systemComponent.description == "updated"

        assert self.systemComponent.update({"unknownKey": 1}) == False
        assert self.systemComponent.update("not_a_dict") == False
        assert self.systemComponent.update({"readOnly": True}) == True
        assert self.systemComponent.update({"systemId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponent.to_dict()
        assert data["componentName"] == "test component"
        assert data["systemId"] == 7
        assert data["componentType"] == "systemComponent"
        assert data["checksum"] == self.systemComponent.checksum
        assert "checksum" not in self.systemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponent(readOnly=False)
        assert target.from_dict(self.systemComponent.to_dict()) == True
        assert target == self.systemComponent

        checksum = target.checksum
        corrupted = self.systemComponent.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponent)
        assert "componentType: systemComponent" in text
        assert "systemId: 7" in text
        assert "componentName: test component" in text
