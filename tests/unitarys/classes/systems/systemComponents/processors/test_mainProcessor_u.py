"""extra import"""
import json
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.processors.mainProcessor import *

class Test_mainProcessor_u(unittest.TestCase):
    """
        testing class of the MainProcessor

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
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(ProcessorTool, "get_processor_informations", return_value={"name": "test processor", "maxFrequency": 4200.0, "minFrequency": 800.0, "currentFrequency": 3600.0, "usagePercentage": 12.5, "coreCount": 8, "threadCount": 16})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainProcessor = MainProcessor(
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
        assert isinstance(self.mainProcessor, MainProcessor)
        assert isinstance(self.mainProcessor, MainSystemComponent)
        assert isinstance(self.mainProcessor, Processor)
        assert isinstance(self.mainProcessor, SystemComponent)
        assert isinstance(self.mainProcessor, MainClass)

        assert self.mainProcessor.id == 1
        assert self.mainProcessor.systemId == 7
        assert self.mainProcessor.componentName == "test processor"
        assert self.mainProcessor.processorMaxFrequency == 4200.0
        assert self.mainProcessor.processorMinFrequency == 800.0
        assert self.mainProcessor.processorCurrentFrequency == 3600.0
        assert self.mainProcessor.processorUsagePercentage == 12.5
        assert self.mainProcessor.processorCoreCount == 8
        assert self.mainProcessor.processorThreadCount == 16
        assert self.mainProcessor.componentType == "mainProcessor"
        assert self.mainProcessor.isConform == True

    def test_creation(self):
        defaultMainProcessor = MainProcessor()
        assert defaultMainProcessor.readOnly == True
        assert defaultMainProcessor.classType == "MainProcessor"
        assert defaultMainProcessor.className == "MainProcessor"
        assert defaultMainProcessor.componentType == "mainProcessor"
        assert defaultMainProcessor.systemId == 0
        assert defaultMainProcessor.isConform == True

        with self.assertRaises(TypeError):
            MainProcessor(systemId="bad")
        with self.assertRaises(TypeError):
            MainProcessor(componentType=123)

    """init methods tests"""
    def test__init_from_dict__(self):
        createdMainProcessor = MainProcessor.__init_from_dict__(self.mainProcessor.to_dict())
        assert isinstance(createdMainProcessor, MainProcessor)
        assert createdMainProcessor == self.mainProcessor
        assert createdMainProcessor.checksum == self.mainProcessor.checksum

        with self.assertRaises(TypeError):
            MainProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MainProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdMainProcessor = MainProcessor.__init_from_json__(self.mainProcessor.to_json())
        assert isinstance(createdMainProcessor, MainProcessor)
        assert createdMainProcessor == self.mainProcessor
        assert createdMainProcessor.checksum == self.mainProcessor.checksum

        with self.assertRaises(TypeError):
            MainProcessor.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            MainProcessor.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdMainProcessor = MainProcessor.__init_from_bytes__(self.mainProcessor.to_bytes())
        assert isinstance(createdMainProcessor, MainProcessor)
        assert createdMainProcessor == self.mainProcessor
        assert createdMainProcessor.checksum == self.mainProcessor.checksum

        with self.assertRaises(TypeError):
            MainProcessor.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            MainProcessor.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_systemId(self):
        self.mainProcessor.systemId = 8
        assert self.mainProcessor.systemId == 8

        with self.assertRaises(TypeError):
            self.mainProcessor.systemId = "bad"
        assert self.mainProcessor.systemId == 8

        self.mainProcessor.lock()
        with self.assertRaises(PermissionError):
            self.mainProcessor.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType", "componentName", "processorMaxFrequency", "processorMinFrequency", "processorCurrentFrequency", "processorUsagePercentage", "processorCoreCount", "processorThreadCount"]:
            value = getattr(self.mainProcessor, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.mainProcessor, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.mainProcessor.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("processorMaxFrequency", "bad"),
            ("processorMinFrequency", "bad"),
            ("processorCurrentFrequency", "bad"),
            ("processorUsagePercentage", "bad"),
            ("processorCoreCount", "bad"),
            ("processorThreadCount", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.mainProcessor, f"_{attributeName}")
            setattr(self.mainProcessor, f"_{attributeName}", badValue)
            assert getattr(self.mainProcessor, f"check_{attributeName}_conformity")() == False
            assert self.mainProcessor.check_attributes_conformity() == False
            assert self.mainProcessor.to_dict() == {}
            assert str(self.mainProcessor) == NOT_CONFORM_TEXT

            setattr(self.mainProcessor, f"_{attributeName}", value)
            assert getattr(self.mainProcessor, f"check_{attributeName}_conformity")() == True
            assert self.mainProcessor.check_attributes_conformity() == True

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.mainProcessor.to_dict()
        assert self.mainProcessor.restore_component_informations(data) == True

        for key, badValue in [
            ("systemId", "bad"),
            ("componentName", 123),
            ("processorMaxFrequency", "bad"),
            ("processorMinFrequency", "bad"),
            ("processorCurrentFrequency", "bad"),
            ("processorUsagePercentage", "bad"),
            ("processorCoreCount", "bad"),
            ("processorThreadCount", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.mainProcessor.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.mainProcessor.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.mainProcessor.to_dict() == data

    """search methods tests"""
    def test_search_component_informations(self):
        informations = self.mainProcessor.search_component_informations()
        assert sorted(informations.keys()) == sorted(["componentName", "componentType", "systemId", "processorMaxFrequency", "processorMinFrequency", "processorCurrentFrequency", "processorUsagePercentage", "processorCoreCount", "processorThreadCount"])

        for key in informations.keys():
            assert informations[key] == getattr(self.mainProcessor, key)

    """refresh methods tests"""
    def test_refresh(self):
        self.toolMethod.return_value = {"name": "new processor", "maxFrequency": 5000.0, "minFrequency": 900.0, "currentFrequency": 4000.0, "usagePercentage": 50.0, "coreCount": 12, "threadCount": 24}
        assert self.mainProcessor.processorThreadCount == 16
        assert self.mainProcessor.refresh() == True
        assert self.mainProcessor.componentName == "new processor"
        assert self.mainProcessor.processorMaxFrequency == 5000.0
        assert self.mainProcessor.processorMinFrequency == 900.0
        assert self.mainProcessor.processorCurrentFrequency == 4000.0
        assert self.mainProcessor.processorUsagePercentage == 50.0
        assert self.mainProcessor.processorCoreCount == 12
        assert self.mainProcessor.processorThreadCount == 24

        self.mainProcessor.lock()
        assert self.mainProcessor.refresh() == False

    """update methods tests"""
    def test_update(self):
        assert self.mainProcessor.update({
            "systemId": 8,
            "description": "updated"
        }) == True
        assert self.mainProcessor.systemId == 8
        assert self.mainProcessor.description == "updated"

        assert self.mainProcessor.update({"unknownKey": 1}) == False
        assert self.mainProcessor.update("not_a_dict") == False
        assert self.mainProcessor.update({"readOnly": True}) == True
        assert self.mainProcessor.update({"systemId": 99}) == False

    def test_update_does_not_change_the_searched_values(self):
        value = self.mainProcessor.componentName
        assert self.mainProcessor.update({"componentName": "forged"}) == False
        assert self.mainProcessor.componentName == value

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.mainProcessor.to_dict()
        assert data["systemId"] == 7
        assert data["componentType"] == "mainProcessor"
        assert data["componentName"] == "test processor"
        assert data["processorMaxFrequency"] == 4200.0
        assert data["processorMinFrequency"] == 800.0
        assert data["processorCurrentFrequency"] == 3600.0
        assert data["processorUsagePercentage"] == 12.5
        assert data["processorCoreCount"] == 8
        assert data["processorThreadCount"] == 16
        assert data["checksum"] == self.mainProcessor.checksum
        assert "checksum" not in self.mainProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = MainProcessor(readOnly=False)
        assert target.from_dict(self.mainProcessor.to_dict()) == True
        assert target == self.mainProcessor

        checksum = target.checksum
        corrupted = self.mainProcessor.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.mainProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.mainProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.mainProcessor)
        assert "componentType: mainProcessor" in text
        assert "systemId: 7" in text
        assert "componentName: test processor" in text
        assert "processorMaxFrequency: 4200.0" in text
        assert "processorMinFrequency: 800.0" in text
        assert "processorCurrentFrequency: 3600.0" in text
        assert "processorUsagePercentage: 12.5" in text
        assert "processorCoreCount: 8" in text
        assert "processorThreadCount: 16" in text
