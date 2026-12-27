"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonSystemComponentTests_u import *

class Test_mainOperatingSystem_u(CommonSystemComponentTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MainOperatingSystem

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

    coreClass = MainOperatingSystem

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(OperatingSystemTool, "get_operating_system_informations", return_value={"name": "Windows", "release": "11", "version": "10.0.26100"})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainOperatingSystem = MainOperatingSystem(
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
        self.instance = self.mainOperatingSystem

    def test_class_conformity(self):
        assert isinstance(self.mainOperatingSystem, MainOperatingSystem)
        assert isinstance(self.mainOperatingSystem, MainSystemComponent)
        assert isinstance(self.mainOperatingSystem, OperatingSystem)
        assert isinstance(self.mainOperatingSystem, SystemComponent)
        assert isinstance(self.mainOperatingSystem, MainClass)

        assert self.mainOperatingSystem.id == 1
        assert self.mainOperatingSystem.systemId == 7
        assert self.mainOperatingSystem.componentName == "Windows"
        assert self.mainOperatingSystem.operatingSystemRelease == "11"
        assert self.mainOperatingSystem.operatingSystemVersion == "10.0.26100"
        assert self.mainOperatingSystem.componentType == "mainOperatingSystem"
        assert self.mainOperatingSystem.isConform == True

    def test_creation(self):
        defaultMainOperatingSystem = MainOperatingSystem()
        assert defaultMainOperatingSystem.readOnly == True
        assert defaultMainOperatingSystem.classType == "MainOperatingSystem"
        assert defaultMainOperatingSystem.className == "MainOperatingSystem"
        assert defaultMainOperatingSystem.componentType == "mainOperatingSystem"
        assert defaultMainOperatingSystem.systemId == 0
        assert defaultMainOperatingSystem.isConform == True

        with self.assertRaises(TypeError):
            MainOperatingSystem(systemId="bad")
        with self.assertRaises(TypeError):
            MainOperatingSystem(componentType=123)

    """properties tests"""
    def test_readonly_attributes(self):
        for attributeName in ["componentType", "componentName", "operatingSystemRelease", "operatingSystemVersion"]:
            value = getattr(self.mainOperatingSystem, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.mainOperatingSystem, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.mainOperatingSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("operatingSystemRelease", 123),
            ("operatingSystemVersion", 123),
            ("componentType", 123)
        ]:
            value = getattr(self.mainOperatingSystem, f"_{attributeName}")
            setattr(self.mainOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.mainOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.mainOperatingSystem.check_attributes_conformity() == False
            assert self.mainOperatingSystem.to_dict() == {}
            assert str(self.mainOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.mainOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.mainOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.mainOperatingSystem.check_attributes_conformity() == True

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.mainOperatingSystem.to_dict()
        assert self.mainOperatingSystem.restore_component_informations(data) == True

        for key, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("operatingSystemRelease", 123),
            ("operatingSystemVersion", 123)
        ]:
            with self.assertRaises(TypeError):
                self.mainOperatingSystem.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.mainOperatingSystem.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.mainOperatingSystem.to_dict() == data

    """search methods tests"""
    def test_search_component_informations(self):
        informations = self.mainOperatingSystem.search_component_informations()
        assert sorted(informations.keys()) == sorted(["componentName", "componentType", "systemId", "operatingSystemRelease", "operatingSystemVersion"])

        for key in informations.keys():
            assert informations[key] == getattr(self.mainOperatingSystem, key)

    """refresh methods tests"""
    def test_refresh(self):
        self.toolMethod.return_value = {"name": "Linux", "release": "12", "version": "12.0.1"}
        assert self.mainOperatingSystem.operatingSystemVersion == "10.0.26100"
        assert self.mainOperatingSystem.refresh() == True
        assert self.mainOperatingSystem.componentName == "Linux"
        assert self.mainOperatingSystem.operatingSystemRelease == "12"
        assert self.mainOperatingSystem.operatingSystemVersion == "12.0.1"

        self.mainOperatingSystem.lock()
        assert self.mainOperatingSystem.refresh() == False

    """update methods tests"""
    def test_update_does_not_change_the_searched_values(self):
        value = self.mainOperatingSystem.componentName
        assert self.mainOperatingSystem.update({"componentName": "forged"}) == False
        assert self.mainOperatingSystem.componentName == value

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.mainOperatingSystem.to_dict()
        assert data["systemId"] == 7
        assert data["componentType"] == "mainOperatingSystem"
        assert data["componentName"] == "Windows"
        assert data["operatingSystemRelease"] == "11"
        assert data["operatingSystemVersion"] == "10.0.26100"
        assert data["checksum"] == self.mainOperatingSystem.checksum
        assert "checksum" not in self.mainOperatingSystem.to_dict(excludeChecksum=True).keys()

    """base methods tests"""
    def test__str__(self):
        text = str(self.mainOperatingSystem)
        assert "componentType: mainOperatingSystem" in text
        assert "systemId: 7" in text
        assert "componentName: Windows" in text
        assert "operatingSystemRelease: 11" in text
        assert "operatingSystemVersion: 10.0.26100" in text
