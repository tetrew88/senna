"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerialized import *

class Test_processorSerialized_u(unittest.TestCase):
    """
        testing class of the ProcessorSerialized

            attribute:
                processorSerialized: class to test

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

    def build_processorSerialized(self, readOnly: bool = False):
        return ProcessorSerialized(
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
            eventType="processorSerialized",
            event="processor serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerialized",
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
            self.processorSerialized = self.build_processorSerialized()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorSerialized, ProcessorSerialized)
        assert isinstance(self.processorSerialized, ProcessorSerializationEvent)
        assert isinstance(self.processorSerialized, ProcessorEvent)
        assert isinstance(self.processorSerialized, SystemComponentSerialized)
        assert isinstance(self.processorSerialized, SystemComponentSerializationEvent)
        assert isinstance(self.processorSerialized, SystemComponentEvent)
        assert isinstance(self.processorSerialized, ClassSerializationEvent)
        assert isinstance(self.processorSerialized, ClassEvent)
        assert isinstance(self.processorSerialized, Event)
        assert isinstance(self.processorSerialized, MainClass)
        assert isinstance(self.processorSerialized, Exception)

        assert self.processorSerialized.id == 1
        assert self.processorSerialized.serializationFormat == "json"
        assert self.processorSerialized.targetProcessorCurrentFrequency == 3600.0
        assert self.processorSerialized.targetProcessorUsagePercentage == 12.5
        assert self.processorSerialized.targetComponentName == "test component"
        assert self.processorSerialized.targetComponentType == "graphicCard"
        assert self.processorSerialized.targetSystemId == 7
        assert self.processorSerialized.targetId == 42
        assert self.processorSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.processorSerialized.targetClassName == "TestTarget"
        assert self.processorSerialized.targetClassId == 10
        assert self.processorSerialized.targetClassCode == 256
        assert self.processorSerialized.eventType == "processorSerialized"
        assert self.processorSerialized.event == "processor serialized"
        assert self.processorSerialized.classType == "ProcessorSerialized"
        assert self.processorSerialized.className == "ProcessorSerialized"
        assert self.processorSerialized.isConform == True

    def test_creation(self):
        defaultProcessorSerialized = ProcessorSerialized()
        assert defaultProcessorSerialized.id == 0
        assert defaultProcessorSerialized.readOnly == True
        assert defaultProcessorSerialized.serializationFormat == "json"
        assert defaultProcessorSerialized.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorSerialized.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorSerialized.targetComponentName == ""
        assert defaultProcessorSerialized.targetComponentType == ""
        assert defaultProcessorSerialized.targetSystemId == 0
        assert defaultProcessorSerialized.targetId == 0
        assert defaultProcessorSerialized.targetClassUuid == ""
        assert defaultProcessorSerialized.targetClassName == ""
        assert defaultProcessorSerialized.targetClassId == 0
        assert defaultProcessorSerialized.targetClassCode == 0
        assert defaultProcessorSerialized.eventType == "processorSerializationEvent"
        assert defaultProcessorSerialized.event == "processor serialized"
        assert defaultProcessorSerialized.eventCode == 0
        assert defaultProcessorSerialized.eventLevel == 0
        assert defaultProcessorSerialized.classType == "ProcessorSerialized"
        assert defaultProcessorSerialized.className == "ProcessorSerialized"
        assert defaultProcessorSerialized.isConform == True

        with self.assertRaises(ProcessorSerialized):
            raise defaultProcessorSerialized
        with self.assertRaises(ProcessorSerializationEvent):
            raise defaultProcessorSerialized
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise defaultProcessorSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultProcessorSerialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultProcessorSerialized
        with self.assertRaises(ClassEvent):
            raise defaultProcessorSerialized
        with self.assertRaises(Event):
            raise defaultProcessorSerialized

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
                ProcessorSerialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorSerialized.to_dict()
        createdProcessorSerialized = ProcessorSerialized.__init_from_dict__(validDict)
        assert isinstance(createdProcessorSerialized, ProcessorSerialized)
        assert createdProcessorSerialized == self.processorSerialized
        assert createdProcessorSerialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorSerialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorSerialized = ProcessorSerialized.__init_from_json__(self.processorSerialized.to_json())
        assert isinstance(createdProcessorSerialized, ProcessorSerialized)
        assert createdProcessorSerialized == self.processorSerialized

        with self.assertRaises(TypeError):
            ProcessorSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorSerialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorSerialized = ProcessorSerialized.__init_from_bytes__(self.processorSerialized.to_bytes())
        assert isinstance(createdProcessorSerialized, ProcessorSerialized)
        assert createdProcessorSerialized == self.processorSerialized

        with self.assertRaises(TypeError):
            ProcessorSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorSerialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorSerialized, attributeName, newValue)
            assert getattr(self.processorSerialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorSerialized, attributeName, badValue)
            assert getattr(self.processorSerialized, attributeName) == newValue

            self.processorSerialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorSerialized, attributeName, newValue)
            self.processorSerialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorSerialized.check_attributes_conformity() == True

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
            value = getattr(self.processorSerialized, attributeName)
            setattr(self.processorSerialized, f"_{attributeName}", badValue)
            assert getattr(self.processorSerialized, f"check_{attributeName}_conformity")() == False
            assert self.processorSerialized.check_attributes_conformity() == False
            assert self.processorSerialized.isConform == False
            assert str(self.processorSerialized) == NOT_CONFORM_TEXT

            setattr(self.processorSerialized, f"_{attributeName}", value)
            assert getattr(self.processorSerialized, f"check_{attributeName}_conformity")() == True
            assert self.processorSerialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorSerialized.set_target_from_instance(source) == True
        assert self.processorSerialized.targetId == 55
        assert self.processorSerialized.targetClassUuid == source.uuid
        assert self.processorSerialized.targetClassName == source.className
        assert self.processorSerialized.targetClassId == 12
        assert self.processorSerialized.targetClassCode == 0x120
        assert self.processorSerialized.targetComponentName == source.componentName
        assert self.processorSerialized.targetComponentType == source.componentType
        assert self.processorSerialized.targetSystemId == source.systemId
        assert self.processorSerialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSerialized.set_target_from_instance(badSource) == False
        assert self.processorSerialized.targetId == 55

        source._componentName = 123
        assert self.processorSerialized.set_target_from_instance(source) == False

        self.processorSerialized.lock()
        assert self.processorSerialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorSerialized.set_target_from_component(source) == True
        assert self.processorSerialized.targetId == 55
        assert self.processorSerialized.targetClassUuid == source.uuid
        assert self.processorSerialized.targetClassName == source.className
        assert self.processorSerialized.targetClassId == 12
        assert self.processorSerialized.targetClassCode == 0x120
        assert self.processorSerialized.targetComponentName == source.componentName
        assert self.processorSerialized.targetComponentType == source.componentType
        assert self.processorSerialized.targetSystemId == source.systemId
        assert self.processorSerialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSerialized.set_target_from_component(badSource) == False
        assert self.processorSerialized.targetId == 55

        source._componentName = 123
        assert self.processorSerialized.set_target_from_component(source) == False

        self.processorSerialized.lock()
        assert self.processorSerialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorSerialized.update({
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
        assert self.processorSerialized.serializationFormat == "bytes"
        assert self.processorSerialized.targetProcessorCurrentFrequency == 4200.5
        assert self.processorSerialized.targetProcessorUsagePercentage == 95.5
        assert self.processorSerialized.targetComponentName == "new component"
        assert self.processorSerialized.targetComponentType == "soundCard"
        assert self.processorSerialized.targetSystemId == 8
        assert self.processorSerialized.targetId == 43
        assert self.processorSerialized.targetClassUuid == "new-target-uuid"
        assert self.processorSerialized.targetClassName == "NewTarget"
        assert self.processorSerialized.targetClassId == 11
        assert self.processorSerialized.targetClassCode == 257
        assert self.processorSerialized.description == "updated"

        assert self.processorSerialized.update({"unknownKey": 1}) == False
        assert self.processorSerialized.update("not_a_dict") == False
        assert self.processorSerialized.update({"readOnly": True}) == True
        assert self.processorSerialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorSerialized.to_dict()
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
        assert data["checksum"] == self.processorSerialized.checksum
        assert "checksum" not in self.processorSerialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorSerialized(readOnly=False)
        assert target.from_dict(self.processorSerialized.to_dict()) == True
        assert target == self.processorSerialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorSerialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorSerialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorSerialized)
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
        assert self.processorSerialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorSerialized.uuid == "restored-uuid"
        assert self.processorSerialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorSerialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorSerialized.checksum
        assert self.processorSerialized.restore_identity({}) == False
        assert self.processorSerialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorSerialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorSerialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorSerialized.clone()
            assert clone.uuid != self.processorSerialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorSerialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorSerialized = self.build_processorSerialized(readOnly=True)
        assert lockedProcessorSerialized.unlock() == True
        assert lockedProcessorSerialized.instanceVersion == 2
        assert lockedProcessorSerialized.unlock() == False
        assert lockedProcessorSerialized.instanceVersion == 2
