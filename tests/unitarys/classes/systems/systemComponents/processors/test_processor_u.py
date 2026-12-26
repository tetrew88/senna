"""extra import"""
import json
import unittest

"""core imports"""
from classes.systems.systemComponents.processors.processor import *

class Test_processor_u(unittest.TestCase):
    """
        testing class of the Processor

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                componentName
                processorMaxFrequency
                processorMinFrequency
                processorCurrentFrequency
                processorUsagePercentage
                processorCoreCount
                processorThreadCount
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
        self.processor = Processor(
            componentName="test processor",
            processorMaxFrequency=4200.0,
            processorMinFrequency=800.0,
            processorCurrentFrequency=3600.0,
            processorUsagePercentage=12.5,
            processorCoreCount=8,
            processorThreadCount=16,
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
        assert isinstance(self.processor, Processor)
        assert isinstance(self.processor, SystemComponent)
        assert isinstance(self.processor, MainClass)

        assert self.processor.id == 1
        assert self.processor.componentName == "test processor"
        assert self.processor.processorMaxFrequency == 4200.0
        assert self.processor.processorMinFrequency == 800.0
        assert self.processor.processorCurrentFrequency == 3600.0
        assert self.processor.processorUsagePercentage == 12.5
        assert self.processor.processorCoreCount == 8
        assert self.processor.processorThreadCount == 16
        assert self.processor.systemId == 7
        assert self.processor.componentType == "processor"
        assert self.processor.isConform == True

    def test_creation(self):
        defaultProcessor = Processor()
        assert defaultProcessor.readOnly == True
        assert defaultProcessor.classType == "Processor"
        assert defaultProcessor.className == "Processor"
        assert defaultProcessor.componentType == "processor"
        assert defaultProcessor.systemId == 0
        assert defaultProcessor.componentName == ""
        assert defaultProcessor.processorMaxFrequency == -1.0
        assert defaultProcessor.processorMinFrequency == -1.0
        assert defaultProcessor.processorCurrentFrequency == -1.0
        assert defaultProcessor.processorUsagePercentage == -1.0
        assert defaultProcessor.processorCoreCount == -1
        assert defaultProcessor.processorThreadCount == -1
        assert defaultProcessor.isConform == True

        with self.assertRaises(TypeError):
            Processor(componentName=123)
        with self.assertRaises(TypeError):
            Processor(processorMaxFrequency="bad")
        with self.assertRaises(TypeError):
            Processor(processorMinFrequency="bad")
        with self.assertRaises(TypeError):
            Processor(processorCurrentFrequency="bad")
        with self.assertRaises(TypeError):
            Processor(processorUsagePercentage="bad")
        with self.assertRaises(TypeError):
            Processor(processorCoreCount="bad")
        with self.assertRaises(TypeError):
            Processor(processorThreadCount="bad")
        with self.assertRaises(TypeError):
            Processor(systemId="bad")
        with self.assertRaises(TypeError):
            Processor(componentType=123)

    """init methods tests"""
    def test__init_from_dict__(self):
        createdProcessor = Processor.__init_from_dict__(self.processor.to_dict())
        assert isinstance(createdProcessor, Processor)
        assert createdProcessor == self.processor
        assert createdProcessor.checksum == self.processor.checksum

        with self.assertRaises(TypeError):
            Processor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            Processor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessor = Processor.__init_from_json__(self.processor.to_json())
        assert isinstance(createdProcessor, Processor)
        assert createdProcessor == self.processor
        assert createdProcessor.checksum == self.processor.checksum

        with self.assertRaises(TypeError):
            Processor.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            Processor.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        createdProcessor = Processor.__init_from_bytes__(self.processor.to_bytes())
        assert isinstance(createdProcessor, Processor)
        assert createdProcessor == self.processor
        assert createdProcessor.checksum == self.processor.checksum

        with self.assertRaises(TypeError):
            Processor.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            Processor.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_componentName(self):
        self.processor.componentName = "new processor"
        assert self.processor.componentName == "new processor"

        with self.assertRaises(TypeError):
            self.processor.componentName = 123
        assert self.processor.componentName == "new processor"

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.componentName = "new processor"

    def test_processorMaxFrequency(self):
        self.processor.processorMaxFrequency = 5000.0
        assert self.processor.processorMaxFrequency == 5000.0

        with self.assertRaises(TypeError):
            self.processor.processorMaxFrequency = "bad"
        assert self.processor.processorMaxFrequency == 5000.0

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.processorMaxFrequency = 5000.0

    def test_processorMinFrequency(self):
        self.processor.processorMinFrequency = 900.0
        assert self.processor.processorMinFrequency == 900.0

        with self.assertRaises(TypeError):
            self.processor.processorMinFrequency = "bad"
        assert self.processor.processorMinFrequency == 900.0

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.processorMinFrequency = 900.0

    def test_processorCurrentFrequency(self):
        self.processor.processorCurrentFrequency = 4000.0
        assert self.processor.processorCurrentFrequency == 4000.0

        with self.assertRaises(TypeError):
            self.processor.processorCurrentFrequency = "bad"
        assert self.processor.processorCurrentFrequency == 4000.0

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.processorCurrentFrequency = 4000.0

    def test_processorUsagePercentage(self):
        self.processor.processorUsagePercentage = 50.0
        assert self.processor.processorUsagePercentage == 50.0

        with self.assertRaises(TypeError):
            self.processor.processorUsagePercentage = "bad"
        assert self.processor.processorUsagePercentage == 50.0

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.processorUsagePercentage = 50.0

    def test_processorCoreCount(self):
        self.processor.processorCoreCount = 12
        assert self.processor.processorCoreCount == 12

        with self.assertRaises(TypeError):
            self.processor.processorCoreCount = "bad"
        assert self.processor.processorCoreCount == 12

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.processorCoreCount = 12

    def test_processorThreadCount(self):
        self.processor.processorThreadCount = 24
        assert self.processor.processorThreadCount == 24

        with self.assertRaises(TypeError):
            self.processor.processorThreadCount = "bad"
        assert self.processor.processorThreadCount == 24

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.processorThreadCount = 24

    def test_systemId(self):
        self.processor.systemId = 8
        assert self.processor.systemId == 8

        with self.assertRaises(TypeError):
            self.processor.systemId = "bad"
        assert self.processor.systemId == 8

        self.processor.lock()
        with self.assertRaises(PermissionError):
            self.processor.systemId = 8

    def test_readonly_attributes(self):
        for attributeName in ["componentType"]:
            value = getattr(self.processor, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.processor, attributeName, value)

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processor.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("componentName", 123),
            ("processorMaxFrequency", "bad"),
            ("processorMinFrequency", "bad"),
            ("processorCurrentFrequency", "bad"),
            ("processorUsagePercentage", "bad"),
            ("processorCoreCount", "bad"),
            ("processorThreadCount", "bad"),
            ("systemId", "bad"),
            ("componentType", 123)
        ]:
            value = getattr(self.processor, f"_{attributeName}")
            setattr(self.processor, f"_{attributeName}", badValue)
            assert getattr(self.processor, f"check_{attributeName}_conformity")() == False
            assert self.processor.check_attributes_conformity() == False
            assert self.processor.to_dict() == {}
            assert str(self.processor) == NOT_CONFORM_TEXT

            setattr(self.processor, f"_{attributeName}", value)
            assert getattr(self.processor, f"check_{attributeName}_conformity")() == True
            assert self.processor.check_attributes_conformity() == True

    """restore methods tests"""
    def test_restore_component_informations(self):
        data = self.processor.to_dict()
        assert self.processor.restore_component_informations(data) == True

        for key, badValue in [
            ("componentName", 123),
            ("processorMaxFrequency", "bad"),
            ("processorMinFrequency", "bad"),
            ("processorCurrentFrequency", "bad"),
            ("processorUsagePercentage", "bad"),
            ("processorCoreCount", "bad"),
            ("processorThreadCount", "bad"),
            ("systemId", "bad")
        ]:
            with self.assertRaises(TypeError):
                self.processor.restore_component_informations(data | {key: badValue})

        with self.assertRaises(ValueError):
            self.processor.restore_component_informations(data | {"componentType": "otherComponent"})

        assert self.processor.to_dict() == data

    """update methods tests"""
    def test_update(self):
        assert self.processor.update({
            "componentName": "new processor",
            "systemId": 8,
            "processorMaxFrequency": 5000.0,
            "processorMinFrequency": 900.0,
            "processorCurrentFrequency": 4000.0,
            "processorUsagePercentage": 50.0,
            "processorCoreCount": 12,
            "processorThreadCount": 24,
            "description": "updated"
        }) == True
        assert self.processor.componentName == "new processor"
        assert self.processor.systemId == 8
        assert self.processor.processorMaxFrequency == 5000.0
        assert self.processor.processorMinFrequency == 900.0
        assert self.processor.processorCurrentFrequency == 4000.0
        assert self.processor.processorUsagePercentage == 50.0
        assert self.processor.processorCoreCount == 12
        assert self.processor.processorThreadCount == 24
        assert self.processor.description == "updated"

        assert self.processor.update({"unknownKey": 1}) == False
        assert self.processor.update("not_a_dict") == False
        assert self.processor.update({"readOnly": True}) == True
        assert self.processor.update({"systemId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processor.to_dict()
        assert data["componentName"] == "test processor"
        assert data["processorMaxFrequency"] == 4200.0
        assert data["processorMinFrequency"] == 800.0
        assert data["processorCurrentFrequency"] == 3600.0
        assert data["processorUsagePercentage"] == 12.5
        assert data["processorCoreCount"] == 8
        assert data["processorThreadCount"] == 16
        assert data["systemId"] == 7
        assert data["componentType"] == "processor"
        assert data["checksum"] == self.processor.checksum
        assert "checksum" not in self.processor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = Processor(readOnly=False)
        assert target.from_dict(self.processor.to_dict()) == True
        assert target == self.processor

        checksum = target.checksum
        corrupted = self.processor.to_dict() | {"systemId": "bad"}
        assert target.from_dict(corrupted) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processor)
        assert "componentType: processor" in text
        assert "systemId: 7" in text
        assert "componentName: test processor" in text
        assert "processorMaxFrequency: 4200.0" in text
        assert "processorMinFrequency: 800.0" in text
        assert "processorCurrentFrequency: 3600.0" in text
        assert "processorUsagePercentage: 12.5" in text
        assert "processorCoreCount: 8" in text
        assert "processorThreadCount: 16" in text
