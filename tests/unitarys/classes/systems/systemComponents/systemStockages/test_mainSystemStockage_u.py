"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.mainSystemStockage import *

class Test_mainSystemStockage_u(unittest.TestCase):
    """
        testing class of the MainSystemStockage

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                folderPath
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
                folder_informations
                change_of_folder_path_searches_the_new_stockage
    """

    def setUp(self):
        self.directory = FolderTool.get_folder_path(str(Path(__file__).parent))
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(SystemStockageTool, "get_stockage_informations", return_value={"path": "", "name": "test disk", "format": "NTFS", "totalMemory": 1000, "usedMemory": 250, "availableMemory": 750, "usagePercentage": 25.0})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainSystemStockage = MainSystemStockage(
            folderPath=self.directory,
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
        assert isinstance(self.mainSystemStockage, MainSystemStockage)
        assert isinstance(self.mainSystemStockage, MainSystemComponent)
        assert isinstance(self.mainSystemStockage, SystemStockage)
        assert isinstance(self.mainSystemStockage, SystemComponent)
        assert isinstance(self.mainSystemStockage, Folder)
        assert isinstance(self.mainSystemStockage, MainClass)

        assert self.mainSystemStockage.id == 1
        assert self.mainSystemStockage.folderPath == self.directory
        assert self.mainSystemStockage.systemId == 7
        assert self.mainSystemStockage.componentName == "test disk"
        assert self.mainSystemStockage.stockageTotalMemory == 1000
        assert self.mainSystemStockage.stockageUsedMemory == 250
        assert self.mainSystemStockage.stockageAvailableMemory == 750
        assert self.mainSystemStockage.stockageUsagePercentage == 25.0
        assert self.mainSystemStockage.strStockageTotalMemory == "1000 B"
        assert self.mainSystemStockage.strStockageUsedMemory == "250 B"
        assert self.mainSystemStockage.strStockageAvailableMemory == "750 B"
        assert self.mainSystemStockage.componentType == "mainSystemStockage"
        assert self.mainSystemStockage.isConform == True

    def test_creation(self):
        defaultMainSystemStockage = MainSystemStockage()
        assert defaultMainSystemStockage.readOnly == True
        assert defaultMainSystemStockage.classType == "MainSystemStockage"
        assert defaultMainSystemStockage.className == "MainSystemStockage"
        assert defaultMainSystemStockage.componentType == "mainSystemStockage"
        assert defaultMainSystemStockage.systemId == 0
        assert defaultMainSystemStockage.isConform == True

        with self.assertRaises(TypeError):
            MainSystemStockage(folderPath=123)
        with self.assertRaises(TypeError):
            MainSystemStockage(systemId="bad")
        with self.assertRaises(TypeError):
            MainSystemStockage(componentType=123)
        with self.assertRaises(TypeError):
            MainSystemStockage(includeContent="bad")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdMainSystemStockage = MainSystemStockage.__init_from_dict__(self.mainSystemStockage.to_dict())
        assert isinstance(createdMainSystemStockage, MainSystemStockage)
        assert createdMainSystemStockage == self.mainSystemStockage
        assert createdMainSystemStockage.checksum == self.mainSystemStockage.checksum

        with self.assertRaises(TypeError):
            MainSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MainSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdMainSystemStockage = MainSystemStockage.__init_from_json__(self.mainSystemStockage.to_json())
        assert isinstance(createdMainSystemStockage, MainSystemStockage)
        assert createdMainSystemStockage == self.mainSystemStockage
        assert createdMainSystemStockage.checksum == self.mainSystemStockage.checksum

        with self.assertRaises(TypeError):
            MainSystemStockage.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            MainSystemStockage.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdMainSystemStockage = MainSystemStockage.__init_from_bytes__(self.mainSystemStockage.to_bytes())
        assert isinstance(createdMainSystemStockage, MainSystemStockage)
        assert createdMainSystemStockage == self.mainSystemStockage
        assert createdMainSystemStockage.checksum == self.mainSystemStockage.checksum

        with self.assertRaises(TypeError):
            MainSystemStockage.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            MainSystemStockage.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_folderPath(self):
        self.mainSystemStockage.folderPath = str(Path(self.directory).parent)
        assert self.mainSystemStockage.folderPath == str(Path(self.directory).parent)

        with self.assertRaises(TypeError):
            self.mainSystemStockage.folderPath = 123
        assert self.mainSystemStockage.folderPath == str(Path(self.directory).parent)

        self.mainSystemStockage.lock()
        with self.assertRaises(PermissionError):
            self.mainSystemStockage.folderPath = str(Path(self.directory).parent)

    def test_systemId(self):
        self.mainSystemStockage.systemId = 8
        assert self.mainSystemStockage.systemId == 8

        with self.assertRaises(TypeError):
            self.mainSystemStockage.systemId = "bad"
        assert self.mainSystemStockage.systemId == 8

        self.mainSystemStockage.lock()
        with self.assertRaises(PermissionError):
            self.mainSystemStockage.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType", "componentName", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage", "strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            value = getattr(self.mainSystemStockage, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.mainSystemStockage, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.mainSystemStockage.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.mainSystemStockage, f"_{attributeName}")
            setattr(self.mainSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.mainSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.mainSystemStockage.check_attributes_conformity() == False
            assert self.mainSystemStockage.to_dict() == {}
            assert str(self.mainSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.mainSystemStockage, f"_{attributeName}", value)
            assert getattr(self.mainSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.mainSystemStockage.check_attributes_conformity() == True

    def test_check_str_memory_conformity(self):
        for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            assert getattr(self.mainSystemStockage, f"check_{attributeName}_conformity")() == True

        with mock.patch.object(SystemStockageTool, "format_memory", return_value=None):
            for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
                assert getattr(self.mainSystemStockage, f"check_{attributeName}_conformity")() == False

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.mainSystemStockage.to_dict()
        assert self.mainSystemStockage.restore_component_informations(data) == True

        for key, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.mainSystemStockage.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.mainSystemStockage.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.mainSystemStockage.to_dict() == data

    """search methods tests"""
    def test_search_component_informations(self):
        informations = self.mainSystemStockage.search_component_informations()
        assert sorted(informations.keys()) == sorted(["componentName", "componentType", "systemId", "stockageTotalMemory", "stockageUsedMemory", "stockageAvailableMemory", "stockageUsagePercentage"])

        for key in informations.keys():
            assert informations[key] == getattr(self.mainSystemStockage, key)

    """refresh methods tests"""
    def test_refresh(self):
        self.toolMethod.return_value = {"path": "", "name": "new disk", "format": "NTFS", "totalMemory": 2000, "usedMemory": 500, "availableMemory": 1500, "usagePercentage": 25.5}
        assert self.mainSystemStockage.strStockageAvailableMemory == "750 B"
        assert self.mainSystemStockage.refresh() == True
        assert self.mainSystemStockage.componentName == "new disk"
        assert self.mainSystemStockage.stockageTotalMemory == 2000
        assert self.mainSystemStockage.stockageUsedMemory == 500
        assert self.mainSystemStockage.stockageAvailableMemory == 1500
        assert self.mainSystemStockage.stockageUsagePercentage == 25.5

        self.mainSystemStockage.lock()
        assert self.mainSystemStockage.refresh() == False

    """update methods tests"""
    def test_update(self):
        assert self.mainSystemStockage.update({
            "systemId": 8,
            "description": "updated"
        }) == True
        assert self.mainSystemStockage.systemId == 8
        assert self.mainSystemStockage.description == "updated"

        assert self.mainSystemStockage.update({"unknownKey": 1}) == False
        assert self.mainSystemStockage.update("not_a_dict") == False
        assert self.mainSystemStockage.update({"readOnly": True}) == True
        assert self.mainSystemStockage.update({"systemId": 99}) == False

    def test_update_does_not_change_the_searched_values(self):
        value = self.mainSystemStockage.componentName
        assert self.mainSystemStockage.update({"componentName": "forged"}) == False
        assert self.mainSystemStockage.componentName == value

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.mainSystemStockage.to_dict()
        assert data["folderPath"] == self.directory
        assert data["systemId"] == 7
        assert data["componentType"] == "mainSystemStockage"
        assert data["componentName"] == "test disk"
        assert data["stockageTotalMemory"] == 1000
        assert data["stockageUsedMemory"] == 250
        assert data["stockageAvailableMemory"] == 750
        assert data["stockageUsagePercentage"] == 25.0
        assert data["checksum"] == self.mainSystemStockage.checksum
        assert "checksum" not in self.mainSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = MainSystemStockage(readOnly=False)
        assert target.from_dict(self.mainSystemStockage.to_dict()) == True
        assert target == self.mainSystemStockage

        checksum = target.checksum
        corrupted = self.mainSystemStockage.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.mainSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.mainSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.mainSystemStockage)
        assert "componentType: mainSystemStockage" in text
        assert "systemId: 7" in text
        assert "componentName: test disk" in text
        assert "stockageTotalMemory: 1000" in text
        assert "stockageUsedMemory: 250" in text
        assert "stockageAvailableMemory: 750" in text
        assert "stockageUsagePercentage: 25.0" in text
        assert "strStockageTotalMemory: 1000 B" in text
        assert "strStockageUsedMemory: 250 B" in text
        assert "strStockageAvailableMemory: 750 B" in text

    """folder tests"""
    def test_folder_informations(self):
        assert self.mainSystemStockage.folderExists == True
        assert self.mainSystemStockage.includeContent == False
        assert self.mainSystemStockage.folderSize == -1

        assert self.mainSystemStockage.update({"includeContent": True, "folderPath": self.directory}) == True
        assert self.mainSystemStockage.folderSize > 0

        with self.assertRaises(TypeError):
            self.mainSystemStockage.includeContent = "bad"

    def test_change_of_folder_path_searches_the_new_stockage(self):
        self.toolMethod.return_value = {"path": "", "name": "new disk", "format": "NTFS", "totalMemory": 2000, "usedMemory": 500, "availableMemory": 1500, "usagePercentage": 25.5}
        self.mainSystemStockage.folderPath = str(Path(self.directory).parent)
        assert self.mainSystemStockage.componentName == "new disk"
        assert self.mainSystemStockage.stockageTotalMemory == 2000
