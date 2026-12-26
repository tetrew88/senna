"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorDeserialized import *

class Test_processorDeserialized_u(unittest.TestCase):
    """
        testing class of the ProcessorDeserialized

            attribute:
                processorDeserialized: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorDeserialized(self, readOnly: bool = False):
        return ProcessorDeserialized(
            id=1,
            serializationFormat="json",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorDeserialized",
            event="processor deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.processorDeserialized = self.build_processorDeserialized()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorDeserialized, ProcessorDeserialized)
        assert isinstance(self.processorDeserialized, ProcessorSerializationEvent)
        assert isinstance(self.processorDeserialized, ProcessorEvent)
        assert isinstance(self.processorDeserialized, SystemComponentDeserialized)
        assert isinstance(self.processorDeserialized, SystemComponentSerializationEvent)
        assert isinstance(self.processorDeserialized, SystemComponentEvent)
        assert isinstance(self.processorDeserialized, ClassSerializationEvent)
        assert isinstance(self.processorDeserialized, ClassEvent)
        assert isinstance(self.processorDeserialized, Event)
        assert isinstance(self.processorDeserialized, MainClass)
        assert isinstance(self.processorDeserialized, Exception)

        assert self.processorDeserialized.id == 1
        assert self.processorDeserialized.serializationFormat == "json"
        assert self.processorDeserialized.targetProcessorCurrentFrequency == 3600.0
        assert self.processorDeserialized.targetProcessorUsagePercentage == 12.5
        assert self.processorDeserialized.targetComponentName == "test component"
        assert self.processorDeserialized.targetComponentType == "graphicCard"
        assert self.processorDeserialized.targetSystemId == 7
        assert self.processorDeserialized.targetId == 42
        assert self.processorDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.processorDeserialized.targetClassName == "TestTarget"
        assert self.processorDeserialized.targetClassId == 10
        assert self.processorDeserialized.targetClassCode == 256
        assert self.processorDeserialized.eventType == "processorDeserialized"
        assert self.processorDeserialized.event == "processor deserialized"
        assert self.processorDeserialized.classType == "ProcessorDeserialized"
        assert self.processorDeserialized.className == "ProcessorDeserialized"
        assert self.processorDeserialized.isConform == True

    def test_creation(self):
        defaultProcessorDeserialized = ProcessorDeserialized()
        assert defaultProcessorDeserialized.id == 0
        assert defaultProcessorDeserialized.readOnly == True
        assert defaultProcessorDeserialized.serializationFormat == "json"
        assert defaultProcessorDeserialized.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorDeserialized.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorDeserialized.targetComponentName == ""
        assert defaultProcessorDeserialized.targetComponentType == ""
        assert defaultProcessorDeserialized.targetSystemId == 0
        assert defaultProcessorDeserialized.targetId == 0
        assert defaultProcessorDeserialized.targetClassUuid == ""
        assert defaultProcessorDeserialized.targetClassName == ""
        assert defaultProcessorDeserialized.targetClassId == 0
        assert defaultProcessorDeserialized.targetClassCode == 0
        assert defaultProcessorDeserialized.eventType == "processorSerializationEvent"
        assert defaultProcessorDeserialized.event == "processor deserialized"
        assert defaultProcessorDeserialized.eventCode == 0
        assert defaultProcessorDeserialized.eventLevel == 0
        assert defaultProcessorDeserialized.classType == "ProcessorDeserialized"
        assert defaultProcessorDeserialized.className == "ProcessorDeserialized"
        assert defaultProcessorDeserialized.isConform == True

        with self.assertRaises(ProcessorDeserialized):
            raise defaultProcessorDeserialized
        with self.assertRaises(ProcessorSerializationEvent):
            raise defaultProcessorDeserialized
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise defaultProcessorDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultProcessorDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultProcessorDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultProcessorDeserialized
        with self.assertRaises(Event):
            raise defaultProcessorDeserialized

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                ProcessorDeserialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorDeserialized.to_dict()
        createdProcessorDeserialized = ProcessorDeserialized.__init_from_dict__(validDict)
        assert isinstance(createdProcessorDeserialized, ProcessorDeserialized)
        assert createdProcessorDeserialized == self.processorDeserialized
        assert createdProcessorDeserialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorDeserialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorDeserialized = ProcessorDeserialized.__init_from_json__(self.processorDeserialized.to_json())
        assert isinstance(createdProcessorDeserialized, ProcessorDeserialized)
        assert createdProcessorDeserialized == self.processorDeserialized

        with self.assertRaises(TypeError):
            ProcessorDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorDeserialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorDeserialized = ProcessorDeserialized.__init_from_bytes__(self.processorDeserialized.to_bytes())
        assert isinstance(createdProcessorDeserialized, ProcessorDeserialized)
        assert createdProcessorDeserialized == self.processorDeserialized

        with self.assertRaises(TypeError):
            ProcessorDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorDeserialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetProcessorCurrentFrequency", 4200.5, "bad_float"),
            ("targetProcessorUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.processorDeserialized, attributeName, newValue)
            assert getattr(self.processorDeserialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorDeserialized, attributeName, badValue)
            assert getattr(self.processorDeserialized, attributeName) == newValue

            self.processorDeserialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorDeserialized, attributeName, newValue)
            self.processorDeserialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorDeserialized.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.processorDeserialized, attributeName)
            setattr(self.processorDeserialized, f"_{attributeName}", badValue)
            assert getattr(self.processorDeserialized, f"check_{attributeName}_conformity")() == False
            assert self.processorDeserialized.check_attributes_conformity() == False
            assert self.processorDeserialized.isConform == False
            assert str(self.processorDeserialized) == NOT_CONFORM_TEXT

            setattr(self.processorDeserialized, f"_{attributeName}", value)
            assert getattr(self.processorDeserialized, f"check_{attributeName}_conformity")() == True
            assert self.processorDeserialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorDeserialized.set_target_from_instance(source) == True
        assert self.processorDeserialized.targetId == 55
        assert self.processorDeserialized.targetClassUuid == source.uuid
        assert self.processorDeserialized.targetClassName == source.className
        assert self.processorDeserialized.targetClassId == 12
        assert self.processorDeserialized.targetClassCode == 0x120
        assert self.processorDeserialized.targetComponentName == source.componentName
        assert self.processorDeserialized.targetComponentType == source.componentType
        assert self.processorDeserialized.targetSystemId == source.systemId
        assert self.processorDeserialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDeserialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDeserialized.set_target_from_instance(badSource) == False
        assert self.processorDeserialized.targetId == 55

        source._componentName = 123
        assert self.processorDeserialized.set_target_from_instance(source) == False

        self.processorDeserialized.lock()
        assert self.processorDeserialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorDeserialized.set_target_from_component(source) == True
        assert self.processorDeserialized.targetId == 55
        assert self.processorDeserialized.targetClassUuid == source.uuid
        assert self.processorDeserialized.targetClassName == source.className
        assert self.processorDeserialized.targetClassId == 12
        assert self.processorDeserialized.targetClassCode == 0x120
        assert self.processorDeserialized.targetComponentName == source.componentName
        assert self.processorDeserialized.targetComponentType == source.componentType
        assert self.processorDeserialized.targetSystemId == source.systemId
        assert self.processorDeserialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDeserialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDeserialized.set_target_from_component(badSource) == False
        assert self.processorDeserialized.targetId == 55

        source._componentName = 123
        assert self.processorDeserialized.set_target_from_component(source) == False

        self.processorDeserialized.lock()
        assert self.processorDeserialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorDeserialized.update({
            "serializationFormat": "bytes",
            "targetProcessorCurrentFrequency": 4200.5,
            "targetProcessorUsagePercentage": 95.5,
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.processorDeserialized.serializationFormat == "bytes"
        assert self.processorDeserialized.targetProcessorCurrentFrequency == 4200.5
        assert self.processorDeserialized.targetProcessorUsagePercentage == 95.5
        assert self.processorDeserialized.targetComponentName == "new component"
        assert self.processorDeserialized.targetComponentType == "soundCard"
        assert self.processorDeserialized.targetSystemId == 8
        assert self.processorDeserialized.targetId == 43
        assert self.processorDeserialized.targetClassUuid == "new-target-uuid"
        assert self.processorDeserialized.targetClassName == "NewTarget"
        assert self.processorDeserialized.targetClassId == 11
        assert self.processorDeserialized.targetClassCode == 257
        assert self.processorDeserialized.description == "updated"

        assert self.processorDeserialized.update({"unknownKey": 1}) == False
        assert self.processorDeserialized.update("not_a_dict") == False
        assert self.processorDeserialized.update({"readOnly": True}) == True
        assert self.processorDeserialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorDeserialized.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetProcessorCurrentFrequency"] == 3600.0
        assert data["targetProcessorUsagePercentage"] == 12.5
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.processorDeserialized.checksum
        assert "checksum" not in self.processorDeserialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorDeserialized(readOnly=False)
        assert target.from_dict(self.processorDeserialized.to_dict()) == True
        assert target == self.processorDeserialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorDeserialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorDeserialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorDeserialized)
        assert "serializationFormat: json" in text
        assert "targetProcessorCurrentFrequency: 3600.0" in text
        assert "targetProcessorUsagePercentage: 12.5" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.processorDeserialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorDeserialized.uuid == "restored-uuid"
        assert self.processorDeserialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorDeserialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorDeserialized.checksum
        assert self.processorDeserialized.restore_identity({}) == False
        assert self.processorDeserialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorDeserialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorDeserialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorDeserialized.clone()
            assert clone.uuid != self.processorDeserialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorDeserialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorDeserialized = self.build_processorDeserialized(readOnly=True)
        assert lockedProcessorDeserialized.unlock() == True
        assert lockedProcessorDeserialized.instanceVersion == 2
        assert lockedProcessorDeserialized.unlock() == False
        assert lockedProcessorDeserialized.instanceVersion == 2
