"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.systemStockages.ram import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonSystemComponentTests_u import *

class Test_ram_u(CommonSystemComponentTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Ram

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
                a_ram_has_no_folder
                restore_folder_informations
    """

    coreClass = Ram

    def setUp(self):
        self.ram = Ram(
            componentName="ram",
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
        self.instance = self.ram

    def test_class_conformity(self):
        assert isinstance(self.ram, Ram)
        assert isinstance(self.ram, SystemStockage)
        assert isinstance(self.ram, SystemComponent)
        assert isinstance(self.ram, Folder)
        assert isinstance(self.ram, MainClass)

        assert self.ram.id == 1
        assert self.ram.componentName == "ram"
        assert self.ram.stockageTotalMemory == 1000
        assert self.ram.stockageUsedMemory == 250
        assert self.ram.stockageAvailableMemory == 750
        assert self.ram.stockageUsagePercentage == 25.0
        assert self.ram.systemId == 7
        assert self.ram.strStockageTotalMemory == "1000 B"
        assert self.ram.strStockageUsedMemory == "250 B"
        assert self.ram.strStockageAvailableMemory == "750 B"
        assert self.ram.componentType == "ram"
        assert self.ram.isConform == True

    def test_creation(self):
        defaultRam = Ram()
        assert defaultRam.readOnly == True
        assert defaultRam.classType == "Ram"
        assert defaultRam.className == "Ram"
        assert defaultRam.componentType == "ram"
        assert defaultRam.systemId == 0
        assert defaultRam.componentName == "ram"
        assert defaultRam.stockageTotalMemory == -1
        assert defaultRam.stockageUsedMemory == -1
        assert defaultRam.stockageAvailableMemory == -1
        assert defaultRam.stockageUsagePercentage == -1.0
        assert defaultRam.isConform == True

        with self.assertRaises(TypeError):
            Ram(componentName=123)
        with self.assertRaises(TypeError):
            Ram(stockageTotalMemory="bad")
        with self.assertRaises(TypeError):
            Ram(stockageUsedMemory="bad")
        with self.assertRaises(TypeError):
            Ram(stockageAvailableMemory="bad")
        with self.assertRaises(TypeError):
            Ram(stockageUsagePercentage="bad")
        with self.assertRaises(TypeError):
            Ram(systemId="bad")
        with self.assertRaises(TypeError):
            Ram(componentType=123)

    """properties tests"""
    def test_componentName(self):
        self.ram.componentName = "new ram"
        assert self.ram.componentName == "new ram"

        with self.assertRaises(TypeError):
            self.ram.componentName = 123
        assert self.ram.componentName == "new ram"

        self.ram.lock()
        with self.assertRaises(PermissionError):
            self.ram.componentName = "new ram"

    def test_stockageTotalMemory(self):
        self.ram.stockageTotalMemory = 2000
        assert self.ram.stockageTotalMemory == 2000

        with self.assertRaises(TypeError):
            self.ram.stockageTotalMemory = "bad"
        assert self.ram.stockageTotalMemory == 2000

        self.ram.lock()
        with self.assertRaises(PermissionError):
            self.ram.stockageTotalMemory = 2000

    def test_stockageUsedMemory(self):
        self.ram.stockageUsedMemory = 500
        assert self.ram.stockageUsedMemory == 500

        with self.assertRaises(TypeError):
            self.ram.stockageUsedMemory = "bad"
        assert self.ram.stockageUsedMemory == 500

        self.ram.lock()
        with self.assertRaises(PermissionError):
            self.ram.stockageUsedMemory = 500

    def test_stockageAvailableMemory(self):
        self.ram.stockageAvailableMemory = 1500
        assert self.ram.stockageAvailableMemory == 1500

        with self.assertRaises(TypeError):
            self.ram.stockageAvailableMemory = "bad"
        assert self.ram.stockageAvailableMemory == 1500

        self.ram.lock()
        with self.assertRaises(PermissionError):
            self.ram.stockageAvailableMemory = 1500

    def test_stockageUsagePercentage(self):
        self.ram.stockageUsagePercentage = 25.5
        assert self.ram.stockageUsagePercentage == 25.5

        with self.assertRaises(TypeError):
            self.ram.stockageUsagePercentage = "bad"
        assert self.ram.stockageUsagePercentage == 25.5

        self.ram.lock()
        with self.assertRaises(PermissionError):
            self.ram.stockageUsagePercentage = 25.5

    def test_readonly_attributes(self):
        for attributeName in ["componentType", "strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            value = getattr(self.ram, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.ram, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ram.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad"),
            ("systemId", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.ram, f"_{attributeName}")
            setattr(self.ram, f"_{attributeName}", badValue)
            assert getattr(self.ram, f"check_{attributeName}_conformity")() == False
            assert self.ram.check_attributes_conformity() == False
            assert self.ram.to_dict() == {}
            assert str(self.ram) == NOT_CONFORM_TEXT

            setattr(self.ram, f"_{attributeName}", value)
            assert getattr(self.ram, f"check_{attributeName}_conformity")() == True
            assert self.ram.check_attributes_conformity() == True

    def test_check_str_memory_conformity(self):
        for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
            assert getattr(self.ram, f"check_{attributeName}_conformity")() == True

        with mock.patch.object(SystemStockageTool, "format_memory", return_value=None):
            for attributeName in ["strStockageTotalMemory", "strStockageUsedMemory", "strStockageAvailableMemory"]:
                assert getattr(self.ram, f"check_{attributeName}_conformity")() == False

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.ram.to_dict()
        assert self.ram.restore_component_informations(data) == True

        for key, badValue in [
            ("componentName", 123),
            ("stockageTotalMemory", "bad"),
            ("stockageUsedMemory", "bad"),
            ("stockageAvailableMemory", "bad"),
            ("stockageUsagePercentage", "bad"),
            ("systemId", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.ram.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.ram.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.ram.to_dict() == data

    """update methods tests"""
    def test_update(self):
        assert self.ram.update({
            "componentName": "new ram",
            "systemId": 8,
            "stockageTotalMemory": 2000,
            "stockageUsedMemory": 500,
            "stockageAvailableMemory": 1500,
            "stockageUsagePercentage": 25.5,
            "description": "updated"
        }) == True
        assert self.ram.componentName == "new ram"
        assert self.ram.systemId == 8
        assert self.ram.stockageTotalMemory == 2000
        assert self.ram.stockageUsedMemory == 500
        assert self.ram.stockageAvailableMemory == 1500
        assert self.ram.stockageUsagePercentage == 25.5
        assert self.ram.description == "updated"

        assert self.ram.update({"unknownKey": 1}) == False
        assert self.ram.update("not_a_dict") == False
        assert self.ram.update({"readOnly": True}) == True
        assert self.ram.update({"systemId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ram.to_dict()
        assert data["componentName"] == "ram"
        assert data["stockageTotalMemory"] == 1000
        assert data["stockageUsedMemory"] == 250
        assert data["stockageAvailableMemory"] == 750
        assert data["stockageUsagePercentage"] == 25.0
        assert data["systemId"] == 7
        assert data["componentType"] == "ram"
        assert data["checksum"] == self.ram.checksum
        assert "checksum" not in self.ram.to_dict(excludeChecksum=True).keys()

    """base methods tests"""
    def test__str__(self):
        text = str(self.ram)
        assert "componentType: ram" in text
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
        assert self.ram.folderPath == ""
        assert self.ram.folderExists == False
        assert self.ram.includeContent == False

        self.ram.folderPath = ""
        self.ram.includeContent = False

        with self.assertRaises(ValueError):
            self.ram.folderPath = "folder"
        with self.assertRaises(TypeError):
            self.ram.folderPath = 123
        with self.assertRaises(ValueError):
            self.ram.includeContent = True
        with self.assertRaises(TypeError):
            self.ram.includeContent = "bad"

        assert self.ram.folderPath == ""
        assert self.ram.isConform == True

        self.ram.lock()
        with self.assertRaises(PermissionError):
            self.ram.folderPath = ""
        with self.assertRaises(PermissionError):
            self.ram.includeContent = False

    def test_restore_folder_informations(self):
        data = self.ram.to_dict()
        assert self.ram.restore_folder_informations(data) == True

        with self.assertRaises(ValueError):
            self.ram.restore_folder_informations(data | {"folderPath": "folder"})
        with self.assertRaises(ValueError):
            self.ram.restore_folder_informations(data | {"folderExists": True})
