"""extra import"""
import json
import unittest

"""core imports"""
from classes.systems.systemComponents.operatingSystems.operatingSystem import *

class Test_operatingSystem_u(unittest.TestCase):
    """
        testing class of the OperatingSystem

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                componentName
                operatingSystemRelease
                operatingSystemVersion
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
        self.operatingSystem = OperatingSystem(
            componentName="Windows",
            operatingSystemRelease="11",
            operatingSystemVersion="10.0.26100",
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
        assert isinstance(self.operatingSystem, OperatingSystem)
        assert isinstance(self.operatingSystem, SystemComponent)
        assert isinstance(self.operatingSystem, MainClass)

        assert self.operatingSystem.id == 1
        assert self.operatingSystem.componentName == "Windows"
        assert self.operatingSystem.operatingSystemRelease == "11"
        assert self.operatingSystem.operatingSystemVersion == "10.0.26100"
        assert self.operatingSystem.systemId == 7
        assert self.operatingSystem.componentType == "operatingSystem"
        assert self.operatingSystem.isConform == True

    def test_creation(self):
        defaultOperatingSystem = OperatingSystem()
        assert defaultOperatingSystem.readOnly == True
        assert defaultOperatingSystem.classType == "OperatingSystem"
        assert defaultOperatingSystem.className == "OperatingSystem"
        assert defaultOperatingSystem.componentType == "operatingSystem"
        assert defaultOperatingSystem.systemId == 0
        assert defaultOperatingSystem.componentName == ""
        assert defaultOperatingSystem.operatingSystemRelease == ""
        assert defaultOperatingSystem.operatingSystemVersion == ""
        assert defaultOperatingSystem.isConform == True

        with self.assertRaises(TypeError):
            OperatingSystem(componentName=123)
        with self.assertRaises(TypeError):
            OperatingSystem(operatingSystemRelease=123)
        with self.assertRaises(TypeError):
            OperatingSystem(operatingSystemVersion=123)
        with self.assertRaises(TypeError):
            OperatingSystem(systemId="bad")
        with self.assertRaises(TypeError):
            OperatingSystem(componentType=123)

    """init methods tests"""
    def test__init_from_dict__(self):
        createdOperatingSystem = OperatingSystem.__init_from_dict__(self.operatingSystem.to_dict())
        assert isinstance(createdOperatingSystem, OperatingSystem)
        assert createdOperatingSystem == self.operatingSystem
        assert createdOperatingSystem.checksum == self.operatingSystem.checksum

        with self.assertRaises(TypeError):
            OperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystem = OperatingSystem.__init_from_json__(self.operatingSystem.to_json())
        assert isinstance(createdOperatingSystem, OperatingSystem)
        assert createdOperatingSystem == self.operatingSystem
        assert createdOperatingSystem.checksum == self.operatingSystem.checksum

        with self.assertRaises(TypeError):
            OperatingSystem.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            OperatingSystem.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdOperatingSystem = OperatingSystem.__init_from_bytes__(self.operatingSystem.to_bytes())
        assert isinstance(createdOperatingSystem, OperatingSystem)
        assert createdOperatingSystem == self.operatingSystem
        assert createdOperatingSystem.checksum == self.operatingSystem.checksum

        with self.assertRaises(TypeError):
            OperatingSystem.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            OperatingSystem.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_componentName(self):
        self.operatingSystem.componentName = "Linux"
        assert self.operatingSystem.componentName == "Linux"

        with self.assertRaises(TypeError):
            self.operatingSystem.componentName = 123
        assert self.operatingSystem.componentName == "Linux"

        self.operatingSystem.lock()
        with self.assertRaises(PermissionError):
            self.operatingSystem.componentName = "Linux"

    def test_operatingSystemRelease(self):
        self.operatingSystem.operatingSystemRelease = "12"
        assert self.operatingSystem.operatingSystemRelease == "12"

        with self.assertRaises(TypeError):
            self.operatingSystem.operatingSystemRelease = 123
        assert self.operatingSystem.operatingSystemRelease == "12"

        self.operatingSystem.lock()
        with self.assertRaises(PermissionError):
            self.operatingSystem.operatingSystemRelease = "12"

    def test_operatingSystemVersion(self):
        self.operatingSystem.operatingSystemVersion = "12.0.1"
        assert self.operatingSystem.operatingSystemVersion == "12.0.1"

        with self.assertRaises(TypeError):
            self.operatingSystem.operatingSystemVersion = 123
        assert self.operatingSystem.operatingSystemVersion == "12.0.1"

        self.operatingSystem.lock()
        with self.assertRaises(PermissionError):
            self.operatingSystem.operatingSystemVersion = "12.0.1"

    def test_systemId(self):
        self.operatingSystem.systemId = 8
        assert self.operatingSystem.systemId == 8

        with self.assertRaises(TypeError):
            self.operatingSystem.systemId = "bad"
        assert self.operatingSystem.systemId == 8

        self.operatingSystem.lock()
        with self.assertRaises(PermissionError):
            self.operatingSystem.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType"]:
            value = getattr(self.operatingSystem, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.operatingSystem, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("componentName", 123),
            ("operatingSystemRelease", 123),
            ("operatingSystemVersion", 123),
            ("systemId", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.operatingSystem, f"_{attributeName}")
            setattr(self.operatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystem.check_attributes_conformity() == False
            assert self.operatingSystem.to_dict() == {}
            assert str(self.operatingSystem) == NOT_CONFORM_TEXT

            setattr(self.operatingSystem, f"_{attributeName}", value)
            assert getattr(self.operatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystem.check_attributes_conformity() == True

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.operatingSystem.to_dict()
        assert self.operatingSystem.restore_component_informations(data) == True

        for key, badValue in [
            ("componentName", 123),
            ("operatingSystemRelease", 123),
            ("operatingSystemVersion", 123),
            ("systemId", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.operatingSystem.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.operatingSystem.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.operatingSystem.to_dict() == data

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystem.update({
            "componentName": "Linux",
            "systemId": 8,
            "operatingSystemRelease": "12",
            "operatingSystemVersion": "12.0.1",
            "description": "updated"
        }) == True
        assert self.operatingSystem.componentName == "Linux"
        assert self.operatingSystem.systemId == 8
        assert self.operatingSystem.operatingSystemRelease == "12"
        assert self.operatingSystem.operatingSystemVersion == "12.0.1"
        assert self.operatingSystem.description == "updated"

        assert self.operatingSystem.update({"unknownKey": 1}) == False
        assert self.operatingSystem.update("not_a_dict") == False
        assert self.operatingSystem.update({"readOnly": True}) == True
        assert self.operatingSystem.update({"systemId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystem.to_dict()
        assert data["componentName"] == "Windows"
        assert data["operatingSystemRelease"] == "11"
        assert data["operatingSystemVersion"] == "10.0.26100"
        assert data["systemId"] == 7
        assert data["componentType"] == "operatingSystem"
        assert data["checksum"] == self.operatingSystem.checksum
        assert "checksum" not in self.operatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystem(readOnly=False)
        assert target.from_dict(self.operatingSystem.to_dict()) == True
        assert target == self.operatingSystem

        checksum = target.checksum
        corrupted = self.operatingSystem.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystem)
        assert "componentType: operatingSystem" in text
        assert "systemId: 7" in text
        assert "componentName: Windows" in text
        assert "operatingSystemRelease: 11" in text
        assert "operatingSystemVersion: 10.0.26100" in text
