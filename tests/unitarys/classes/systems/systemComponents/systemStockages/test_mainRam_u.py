"""extra import"""
import json
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainRam import *

class Test_mainRam_u(unittest.TestCase):
    """
        testing class of the MainRam

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                systemId
                readonly_attributes
                check_attributes_conformity
                check_str_memory_conformity
                restore_component_informations
                search_component_informations
                refresh
                update
                update_does_not_change_the_searched_values
                to_dict
                from_dict
                __str__
                a_ram_has_no_folder
                restore_folder_informations
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(RamTool, "get_ram_informations", return_value={"totalMemory": 1000, "usedMemory": 250, "availableMemory": 750, "usagePercentage": 25.0})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainRam = MainRam(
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
        assert isinstance(self.mainRam, MainRam)
        assert isinstance(self.mainRam, MainSystemStockage)
        assert isinstance(self.mainRam, Ram)
        assert isinstance(self.mainRam, SystemStockage)
        assert isinstance(self.mainRam, MainSystemComponent)
        assert isinstance(self.mainRam, SystemComponent)
        assert isinstance(self.mainRam, Folder)
        assert isinstance(self.mainRam, MainClass)

        assert self.mainRam.id == 1
        assert self.mainRam.systemId == 7
        assert self.mainRam.componentName == "ram"
        assert self.mainRam.stockageTotalMemory == 1000
        assert self.mainRam.stockageUsedMemory == 250
        assert self.mainRam.stockageAvailableMemory == 750
        assert self.mainRam.stockageUsagePercentage == 25.0
        assert self.mainRam.strStockageTotalMemory == "1000 B"
        assert self.mainRam.strStockageUsedMemory == "250 B"
        assert self.mainRam.strStockageAvailableMemory == "750 B"
        assert self.mainRam.componentType == "mainRam"
        assert self.mainRam.isConform == True

    def test_creation(self):
        defaultMainRam = MainRam()
        assert defaultMainRam.readOnly == True
        assert defaultMainRam.classType == "MainRam"
        assert defaultMainRam.className == "MainRam"
        assert defaultMainRam.componentType == "mainRam"
        assert defaultMainRam.systemId == 0
        assert defaultMainRam.isConform == True

        with self.assertRaises(TypeError):
            MainRam(systemId="bad")
        with self.assertRaises(TypeError):
            MainRam(componentType=123)

    """init methods tests"""
    def test__init_from_dict__(self):
        createdMainRam = MainRam.__init_from_dict__(self.mainRam.to_dict())
        assert isinstance(createdMainRam, MainRam)
        assert createdMainRam == self.mainRam
        assert createdMainRam.checksum == self.mainRam.checksum

        with self.assertRaises(TypeError):
            MainRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MainRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdMainRam = MainRam.__init_from_json__(self.mainRam.to_json())
        assert isinstance(createdMainRam, MainRam)
        assert createdMainRam == self.mainRam
        assert createdMainRam.checksum == self.mainRam.checksum

        with self.assertRaises(TypeError):
            MainRam.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            MainRam.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdMainRam = MainRam.__init_from_bytes__(self.mainRam.to_bytes())
        assert isinstance(createdMainRam, MainRam)
        assert createdMainRam == self.mainRam
        assert createdMainRam.checksum == self.mainRam.checksum

        with self.assertRaises(TypeError):
            MainRam.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            MainRam.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_systemId(self):
        self.mainRam.systemId = 8
        assert self.mainRam.systemId == 8

        with self.assertRaises(TypeError):
            self.mainRam.systemId = "bad"
        assert self.mainRam.systemId == 8

        self.mainRam.lock()
        with self.assertRaises(PermissionError):
            self.mainRam.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType", "componentName", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage", "strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            value = getattr(self.mainRam, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.mainRam, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.mainRam.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.mainRam, f"_{attributeName}")
            setattr(self.mainRam, f"_{attributeName}", badValue)
            assert getattr(self.mainRam, f"check_{attributeName}_conformity")() == False
            assert self.mainRam.check_attributes_conformity() == False
            assert self.mainRam.to_dict() == {}
            assert str(self.mainRam) == NOT_CONFORM_TEXT

            setattr(self.mainRam, f"_{attributeName}", value)
            assert getattr(self.mainRam, f"check_{attributeName}_conformity")() == True
            assert self.mainRam.check_attributes_conformity() == True

    def test_check_str_memory_conformity(self):
        for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            assert getattr(self.mainRam, f"check_{attributeName}_conformity")() == True

        with mock.patch.object(SystemStockageTool, "format_memory", return_value=None):
            for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
                assert getattr(self.mainRam, f"check_{attributeName}_conformity")() == False

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.mainRam.to_dict()
        assert self.mainRam.restore_component_informations(data) == True

        for key, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.mainRam.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.mainRam.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.mainRam.to_dict() == data

    """search methods tests"""
    def test_search_component_informations(self):
        informations = self.mainRam.search_component_informations()
        assert sorted(informations.keys()) == sorted(["componentName", "componentType", "systemId", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage"])

        for key in informations.keys():
            assert informations[key] == getattr(self.mainRam, key)

    """refresh methods tests"""
    def test_refresh(self):
        self.toolMethod.return_value = {"totalMemory": 2000, "usedMemory": 500, "availableMemory": 1500, "usagePercentage": 25.5}
        assert self.mainRam.strStockageAvailableMemory == "750 B"
        assert self.mainRam.refresh() == True
        assert self.mainRam.componentName == "ram"
        assert self.mainRam.stockageTotalMemory == 2000
        assert self.mainRam.stockageUsedMemory == 500
        assert self.mainRam.stockageAvailableMemory == 1500
        assert self.mainRam.stockageUsagePercentage == 25.5

        self.mainRam.lock()
        assert self.mainRam.refresh() == False

    """update methods tests"""
    def test_update(self):
        assert self.mainRam.update({
            "systemId": 8,
            "description": "updated"
        }) == True
        assert self.mainRam.systemId == 8
        assert self.mainRam.description == "updated"

        assert self.mainRam.update({"unknownKey": 1}) == False
        assert self.mainRam.update("not_a_dict") == False
        assert self.mainRam.update({"readOnly": True}) == True
        assert self.mainRam.update({"systemId": 99}) == False

    def test_update_does_not_change_the_searched_values(self):
        value = self.mainRam.componentName
        assert self.mainRam.update({"componentName": "forged"}) == False
        assert self.mainRam.componentName == value

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.mainRam.to_dict()
        assert data["systemId"] == 7
        assert data["componentType"] == "mainRam"
        assert data["componentName"] == "ram"
        assert data["stockageTotalMemory"] == 1000
        assert data["stockageUsedMemory"] == 250
        assert data["stockageAvailableMemory"] == 750
        assert data["stockageUsagePercentage"] == 25.0
        assert data["checksum"] == self.mainRam.checksum
        assert "checksum" not in self.mainRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = MainRam(readOnly=False)
        assert target.from_dict(self.mainRam.to_dict()) == True
        assert target == self.mainRam

        checksum = target.checksum
        corrupted = self.mainRam.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.mainRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.mainRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.mainRam)
        assert "componentType: mainRam" in text
        assert "systemId: 7" in text
        assert "componentName: ram" in text
        assert "stockageTotalMemory: 1000" in text
        assert "stockageUsedMemory: 250" in text
        assert "stockageAvailableMemory: 750" in text
        assert "stockageUsagePercentage: 25.0" in text
        assert "strStockageTotalMemory: 1000 B" in text
        assert "strStockageUsedMemory: 250 B" in text
        assert "strStockageAvailableMemory: 750 B" in text

    """folder tests"""
    def test_a_ram_has_no_folder(self):
        assert self.mainRam.folderPath == ""
        assert self.mainRam.folderExists == False
        assert self.mainRam.includeContent == False

        self.mainRam.folderPath = ""
        self.mainRam.includeContent = False

        with self.assertRaises(ValueError):
            self.mainRam.folderPath = "folder"
        with self.assertRaises(TypeError):
            self.mainRam.folderPath = 123
        with self.assertRaises(ValueError):
            self.mainRam.includeContent = True
        with self.assertRaises(TypeError):
            self.mainRam.includeContent = "bad"

        assert self.mainRam.folderPath == ""
        assert self.mainRam.isConform == True

        self.mainRam.lock()
        with self.assertRaises(PermissionError):
            self.mainRam.folderPath = ""
        with self.assertRaises(PermissionError):
            self.mainRam.includeContent = False

    def test_restore_folder_informations(self):
        data = self.mainRam.to_dict()
        assert self.mainRam.restore_folder_informations(data) == True

        with self.assertRaises(ValueError):
            self.mainRam.restore_folder_informations(data | {"folderPath": "folder"})
        with self.assertRaises(ValueError):
            self.mainRam.restore_folder_informations(data | {"folderExists": True})
