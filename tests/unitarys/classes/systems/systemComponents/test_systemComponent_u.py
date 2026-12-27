"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.systemComponent import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonSystemComponentTests_u import *

class Test_systemComponent_u(CommonSystemComponentTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SystemComponent

            heritage:
                CommonSystemComponentTests_u
                CommonClassTests_u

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

    coreClass = SystemComponent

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
        self.instance = self.systemComponent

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

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponent)
        assert "componentType: systemComponent" in text
        assert "systemId: 7" in text
        assert "componentName: test component" in text
