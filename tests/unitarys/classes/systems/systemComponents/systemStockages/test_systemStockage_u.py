"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.systemStockage import *

class Test_systemStockage_u(unittest.TestCase):
    """
        testing class of the SystemStockage

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                folderPath
                componentName
                stockageTotalMemory
                stockageUsedMemory
                stockageAvailableMemory
                stockageUsagePercentage
                systemId
                readonly_attributes
                check_attributes_conformity
                check_str_memory_conformity
                restore_component_informations
                update
                to_dict
                from_dict
                __str__
                folder_informations
                refresh
    """

    def setUp(self):
        self.directory = FolderTool.get_folder_path(str(Path(__file__).parent))

        self.systemStockage = SystemStockage(
            folderPath=self.directory,
            componentName="test disk",
            stockageTotalMemory=1000,
            stockageUsedMemory=250,
            stockageAvailableMemory=750,
            stockageUsagePercentage=25.0,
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
        assert isinstance(self.systemStockage, SystemStockage)
        assert isinstance(self.systemStockage, SystemComponent)
        assert isinstance(self.systemStockage, Folder)
        assert isinstance(self.systemStockage, MainClass)

        assert self.systemStockage.id == 1
        assert self.systemStockage.folderPath == self.directory
        assert self.systemStockage.componentName == "test disk"
        assert self.systemStockage.stockageTotalMemory == 1000
        assert self.systemStockage.stockageUsedMemory == 250
        assert self.systemStockage.stockageAvailableMemory == 750
        assert self.systemStockage.stockageUsagePercentage == 25.0
        assert self.systemStockage.systemId == 7
        assert self.systemStockage.strStockageTotalMemory == "1000 B"
        assert self.systemStockage.strStockageUsedMemory == "250 B"
        assert self.systemStockage.strStockageAvailableMemory == "750 B"
        assert self.systemStockage.componentType == "systemStockage"
        assert self.systemStockage.isConform == True

    def test_creation(self):
        defaultSystemStockage = SystemStockage()
        assert defaultSystemStockage.readOnly == True
        assert defaultSystemStockage.classType == "SystemStockage"
        assert defaultSystemStockage.className == "SystemStockage"
        assert defaultSystemStockage.componentType == "systemStockage"
        assert defaultSystemStockage.systemId == 0
        assert defaultSystemStockage.folderPath == ""
        assert defaultSystemStockage.componentName == ""
        assert defaultSystemStockage.stockageTotalMemory == -1
        assert defaultSystemStockage.stockageUsedMemory == -1
        assert defaultSystemStockage.stockageAvailableMemory == -1
        assert defaultSystemStockage.stockageUsagePercentage == -1.0
        assert defaultSystemStockage.isConform == True

        with self.assertRaises(TypeError):
            SystemStockage(folderPath=123)
        with self.assertRaises(TypeError):
            SystemStockage(componentName=123)
        with self.assertRaises(TypeError):
            SystemStockage(stockageTotalMemory="bad")
        with self.assertRaises(TypeError):
            SystemStockage(stockageUsedMemory="bad")
        with self.assertRaises(TypeError):
            SystemStockage(stockageAvailableMemory="bad")
        with self.assertRaises(TypeError):
            SystemStockage(stockageUsagePercentage="bad")
        with self.assertRaises(TypeError):
            SystemStockage(systemId="bad")
        with self.assertRaises(TypeError):
            SystemStockage(componentType=123)
        with self.assertRaises(TypeError):
            SystemStockage(includeContent="bad")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdSystemStockage = SystemStockage.__init_from_dict__(self.systemStockage.to_dict())
        assert isinstance(createdSystemStockage, SystemStockage)
        assert createdSystemStockage == self.systemStockage
        assert createdSystemStockage.checksum == self.systemStockage.checksum

        with self.assertRaises(TypeError):
            SystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockage = SystemStockage.__init_from_json__(self.systemStockage.to_json())
        assert isinstance(createdSystemStockage, SystemStockage)
        assert createdSystemStockage == self.systemStockage
        assert createdSystemStockage.checksum == self.systemStockage.checksum

        with self.assertRaises(TypeError):
            SystemStockage.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            SystemStockage.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdSystemStockage = SystemStockage.__init_from_bytes__(self.systemStockage.to_bytes())
        assert isinstance(createdSystemStockage, SystemStockage)
        assert createdSystemStockage == self.systemStockage
        assert createdSystemStockage.checksum == self.systemStockage.checksum

        with self.assertRaises(TypeError):
            SystemStockage.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            SystemStockage.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_folderPath(self):
        self.systemStockage.folderPath = str(Path(self.directory).parent)
        assert self.systemStockage.folderPath == str(Path(self.directory).parent)

        with self.assertRaises(TypeError):
            self.systemStockage.folderPath = 123
        assert self.systemStockage.folderPath == str(Path(self.directory).parent)

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.folderPath = str(Path(self.directory).parent)

    def test_componentName(self):
        self.systemStockage.componentName = "new disk"
        assert self.systemStockage.componentName == "new disk"

        with self.assertRaises(TypeError):
            self.systemStockage.componentName = 123
        assert self.systemStockage.componentName == "new disk"

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.componentName = "new disk"

    def test_stockageTotalMemory(self):
        self.systemStockage.stockageTotalMemory = 2000
        assert self.systemStockage.stockageTotalMemory == 2000

        with self.assertRaises(TypeError):
            self.systemStockage.stockageTotalMemory = "bad"
        assert self.systemStockage.stockageTotalMemory == 2000

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.stockageTotalMemory = 2000

    def test_stockageUsedMemory(self):
        self.systemStockage.stockageUsedMemory = 500
        assert self.systemStockage.stockageUsedMemory == 500

        with self.assertRaises(TypeError):
            self.systemStockage.stockageUsedMemory = "bad"
        assert self.systemStockage.stockageUsedMemory == 500

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.stockageUsedMemory = 500

    def test_stockageAvailableMemory(self):
        self.systemStockage.stockageAvailableMemory = 1500
        assert self.systemStockage.stockageAvailableMemory == 1500

        with self.assertRaises(TypeError):
            self.systemStockage.stockageAvailableMemory = "bad"
        assert self.systemStockage.stockageAvailableMemory == 1500

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.stockageAvailableMemory = 1500

    def test_stockageUsagePercentage(self):
        self.systemStockage.stockageUsagePercentage = 25.5
        assert self.systemStockage.stockageUsagePercentage == 25.5

        with self.assertRaises(TypeError):
            self.systemStockage.stockageUsagePercentage = "bad"
        assert self.systemStockage.stockageUsagePercentage == 25.5

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.stockageUsagePercentage = 25.5

    def test_systemId(self):
        self.systemStockage.systemId = 8
        assert self.systemStockage.systemId == 8

        with self.assertRaises(TypeError):
            self.systemStockage.systemId = "bad"
        assert self.systemStockage.systemId == 8

        self.systemStockage.lock()
        with self.assertRaises(PermissionError):
            self.systemStockage.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType", "strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            value = getattr(self.systemStockage, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.systemStockage, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockage.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad"),
            ("systemId", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.systemStockage, f"_{attributeName}")
            setattr(self.systemStockage, f"_{attributeName}", badValue)
            assert getattr(self.systemStockage, f"check_{attributeName}_conformity")() == False
            assert self.systemStockage.check_attributes_conformity() == False
            assert self.systemStockage.to_dict() == {}
            assert str(self.systemStockage) == NOT_CONFORM_TEXT

            setattr(self.systemStockage, f"_{attributeName}", value)
            assert getattr(self.systemStockage, f"check_{attributeName}_conformity")() == True
            assert self.systemStockage.check_attributes_conformity() == True

    def test_check_str_memory_conformity(self):
        for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            assert getattr(self.systemStockage, f"check_{attributeName}_conformity")() == True

        with mock.patch.object(SystemStockageTool, "format_memory", return_value=None):
            for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
                assert getattr(self.systemStockage, f"check_{attributeName}_conformity")() == False

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.systemStockage.to_dict()
        assert self.systemStockage.restore_component_informations(data) == True

        for key, badValue in [
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad"),
            ("systemId", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.systemStockage.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.systemStockage.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.systemStockage.to_dict() == data

    """update methods tests"""
    def test_update(self):
        assert self.systemStockage.update({
            "componentName": "new disk",
            "systemId": 8,
            "stockageTotalMemory": 2000,
            "stockageUsedMemory": 500,
            "stockageAvailableMemory": 1500,
            "stockageUsagePercentage": 25.5,
            "description": "updated"
        }) == True
        assert self.systemStockage.componentName == "new disk"
        assert self.systemStockage.systemId == 8
        assert self.systemStockage.stockageTotalMemory == 2000
        assert self.systemStockage.stockageUsedMemory == 500
        assert self.systemStockage.stockageAvailableMemory == 1500
        assert self.systemStockage.stockageUsagePercentage == 25.5
        assert self.systemStockage.description == "updated"

        assert self.systemStockage.update({"unknownKey": 1}) == False
        assert self.systemStockage.update("not_a_dict") == False
        assert self.systemStockage.update({"readOnly": True}) == True
        assert self.systemStockage.update({"systemId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockage.to_dict()
        assert data["folderPath"] == self.directory
        assert data["componentName"] == "test disk"
        assert data["stockageTotalMemory"] == 1000
        assert data["stockageUsedMemory"] == 250
        assert data["stockageAvailableMemory"] == 750
        assert data["stockageUsagePercentage"] == 25.0
        assert data["systemId"] == 7
        assert data["componentType"] == "systemStockage"
        assert data["checksum"] == self.systemStockage.checksum
        assert "checksum" not in self.systemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockage(readOnly=False)
        assert target.from_dict(self.systemStockage.to_dict()) == True
        assert target == self.systemStockage

        checksum = target.checksum
        corrupted = self.systemStockage.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockage)
        assert "componentType: systemStockage" in text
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
        assert self.systemStockage.folderExists == True
        assert self.systemStockage.folderName == Path(self.directory).name
        # a disk is not read entirely by default: it can take a lot of time
        assert self.systemStockage.includeContent == False
        assert self.systemStockage.folderSize == -1
        assert self.systemStockage.folderFileCount == -1

        assert self.systemStockage.update({"includeContent": True, "folderPath": self.directory}) == True
        assert self.systemStockage.folderSize > 0
        assert self.systemStockage.folderFileCount > 0
        assert self.systemStockage.isConform == True

    def test_refresh(self):
        self.systemStockage.includeContent = True
        assert self.systemStockage.refresh() == True
        assert self.systemStockage.folderFileCount > 0
        # the memory was given by the user: it is not searched
        assert self.systemStockage.stockageTotalMemory == 1000

        self.systemStockage.lock()
        assert self.systemStockage.refresh() == False
