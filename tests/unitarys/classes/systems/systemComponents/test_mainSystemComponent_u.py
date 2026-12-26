"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *

class Test_mainSystemComponent_u(unittest.TestCase):
    """
        testing class of the MainSystemComponent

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

    """init methods tests"""
    def test__init_from_dict__(self):
        createdMainSystemComponent = MainSystemComponent.__init_from_dict__(self.mainSystemComponent.to_dict())
        assert isinstance(createdMainSystemComponent, MainSystemComponent)
        assert createdMainSystemComponent == self.mainSystemComponent
        assert createdMainSystemComponent.checksum == self.mainSystemComponent.checksum

        with self.assertRaises(TypeError):
            MainSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MainSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdMainSystemComponent = MainSystemComponent.__init_from_json__(self.mainSystemComponent.to_json())
        assert isinstance(createdMainSystemComponent, MainSystemComponent)
        assert createdMainSystemComponent == self.mainSystemComponent
        assert createdMainSystemComponent.checksum == self.mainSystemComponent.checksum

        with self.assertRaises(TypeError):
            MainSystemComponent.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            MainSystemComponent.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdMainSystemComponent = MainSystemComponent.__init_from_bytes__(self.mainSystemComponent.to_bytes())
        assert isinstance(createdMainSystemComponent, MainSystemComponent)
        assert createdMainSystemComponent == self.mainSystemComponent
        assert createdMainSystemComponent.checksum == self.mainSystemComponent.checksum

        with self.assertRaises(TypeError):
            MainSystemComponent.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            MainSystemComponent.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_systemId(self):
        self.mainSystemComponent.systemId = 8
        assert self.mainSystemComponent.systemId == 8

        with self.assertRaises(TypeError):
            self.mainSystemComponent.systemId = "bad"
        assert self.mainSystemComponent.systemId == 8

        self.mainSystemComponent.lock()
        with self.assertRaises(PermissionError):
            self.mainSystemComponent.systemId = 8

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
    def test_update(self):
        assert self.mainSystemComponent.update({
            "systemId": 8,
            "description": "updated"
        }) == True
        assert self.mainSystemComponent.systemId == 8
        assert self.mainSystemComponent.description == "updated"

        assert self.mainSystemComponent.update({"unknownKey": 1}) == False
        assert self.mainSystemComponent.update("not_a_dict") == False
        assert self.mainSystemComponent.update({"readOnly": True}) == True
        assert self.mainSystemComponent.update({"systemId": 99}) == False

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

    def test_from_dict(self):
        target = MainSystemComponent(readOnly=False)
        assert target.from_dict(self.mainSystemComponent.to_dict()) == True
        assert target == self.mainSystemComponent

        checksum = target.checksum
        corrupted = self.mainSystemComponent.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.mainSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.mainSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.mainSystemComponent)
        assert "componentType: mainSystemComponent" in text
        assert "systemId: 7" in text
