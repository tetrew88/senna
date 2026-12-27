"""extra import"""
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonSystemComponentTests_u import *

class Test_mainSystemComponent_u(CommonSystemComponentTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MainSystemComponent

            heritage:
                CommonSystemComponentTests_u
                CommonClassTests_u

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                systemId
                readonly_attributes
                check_attributes_conformity
                restore_component_informations
                search_component_informations
                refresh
                update
                update_does_not_change_the_searched_values
                to_dict
                from_dict
                __str__
    """

    coreClass = MainSystemComponent

    def setUp(self):
        self.mainSystemComponent = MainSystemComponent(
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
        self.instance = self.mainSystemComponent

    def test_class_conformity(self):
        assert isinstance(self.mainSystemComponent, MainSystemComponent)
        assert isinstance(self.mainSystemComponent, SystemComponent)
        assert isinstance(self.mainSystemComponent, MainClass)

        assert self.mainSystemComponent.id == 1
        assert self.mainSystemComponent.systemId == 7
        assert self.mainSystemComponent.componentName == ""
        assert self.mainSystemComponent.componentType == "mainSystemComponent"
        assert self.mainSystemComponent.isConform == True

    def test_creation(self):
        defaultMainSystemComponent = MainSystemComponent()
        assert defaultMainSystemComponent.readOnly == True
        assert defaultMainSystemComponent.classType == "MainSystemComponent"
        assert defaultMainSystemComponent.className == "MainSystemComponent"
        assert defaultMainSystemComponent.componentType == "mainSystemComponent"
        assert defaultMainSystemComponent.systemId == 0
        assert defaultMainSystemComponent.isConform == True

        with self.assertRaises(TypeError):
            MainSystemComponent(systemId="bad")
        with self.assertRaises(TypeError):
            MainSystemComponent(componentType=123)

    """properties tests"""
    def test_readonly_attributes(self):
        for attributeName in ["componentType", "componentName"]:
            value = getattr(self.mainSystemComponent, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.mainSystemComponent, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.mainSystemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("componentType", 123)
        ]:
            value = getattr(self.mainSystemComponent, f"_{attributeName}")
            setattr(self.mainSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.mainSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.mainSystemComponent.check_attributes_conformity() == False
            assert self.mainSystemComponent.to_dict() == {}
            assert str(self.mainSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.mainSystemComponent, f"_{attributeName}", value)
            assert getattr(self.mainSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.mainSystemComponent.check_attributes_conformity() == True

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.mainSystemComponent.to_dict()
        assert self.mainSystemComponent.restore_component_informations(data) == True

        for key, badValue in [
            ("systemId", "bad"),
            ("componentName", 123)
        ]:
            with self.assertRaises(TypeError):
                self.mainSystemComponent.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.mainSystemComponent.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.mainSystemComponent.to_dict() == data

    """search methods tests"""
    def test_search_component_informations(self):
        informations = self.mainSystemComponent.search_component_informations()
        assert sorted(informations.keys()) == sorted(["componentName", "componentType", "systemId"])

        for key in informations.keys():
            assert informations[key] == getattr(self.mainSystemComponent, key)

    """refresh methods tests"""
    def test_refresh(self):
        with freeze_time("2030-01-01 10:00:00"):
            assert self.mainSystemComponent.refresh() == True
            assert self.mainSystemComponent.lastModificationDatetime == datetime.now(timezone.utc)

        self.mainSystemComponent.lock()
        assert self.mainSystemComponent.refresh() == False

    """update methods tests"""
    def test_update_does_not_change_the_searched_values(self):
        value = self.mainSystemComponent.componentName
        assert self.mainSystemComponent.update({"componentName": "forged"}) == False
        assert self.mainSystemComponent.componentName == value

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.mainSystemComponent.to_dict()
        assert data["systemId"] == 7
        assert data["componentType"] == "mainSystemComponent"
        assert data["componentName"] == ""
        assert data["checksum"] == self.mainSystemComponent.checksum
        assert "checksum" not in self.mainSystemComponent.to_dict(excludeChecksum=True).keys()

    """base methods tests"""
    def test__str__(self):
        text = str(self.mainSystemComponent)
        assert "componentType: mainSystemComponent" in text
        assert "systemId: 7" in text
