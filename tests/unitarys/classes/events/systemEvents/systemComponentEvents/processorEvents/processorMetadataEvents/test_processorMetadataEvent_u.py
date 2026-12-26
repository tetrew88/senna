"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorMetadataEvent import *

class Test_processorMetadataEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorMetadataEvent

            attribute:
                processorMetadataEvent: class to test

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

    def build_processorMetadataEvent(self, readOnly: bool = False):
        return ProcessorMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="processorMetadataEvent",
            event="processor metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorMetadataEvent",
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
            self.processorMetadataEvent = self.build_processorMetadataEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorMetadataEvent, ProcessorMetadataEvent)
        assert isinstance(self.processorMetadataEvent, ProcessorEvent)
        assert isinstance(self.processorMetadataEvent, SystemComponentMetadataEvent)
        assert isinstance(self.processorMetadataEvent, SystemComponentEvent)
        assert isinstance(self.processorMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.processorMetadataEvent, ClassEvent)
        assert isinstance(self.processorMetadataEvent, Event)
        assert isinstance(self.processorMetadataEvent, MainClass)
        assert isinstance(self.processorMetadataEvent, Exception)

        assert self.processorMetadataEvent.id == 1
        assert self.processorMetadataEvent.metadataField == "description"
        assert self.processorMetadataEvent.modifiedKeys == ["description"]
        assert self.processorMetadataEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorMetadataEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorMetadataEvent.targetComponentName == "test component"
        assert self.processorMetadataEvent.targetComponentType == "graphicCard"
        assert self.processorMetadataEvent.targetSystemId == 7
        assert self.processorMetadataEvent.targetId == 42
        assert self.processorMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorMetadataEvent.targetClassName == "TestTarget"
        assert self.processorMetadataEvent.targetClassId == 10
        assert self.processorMetadataEvent.targetClassCode == 256
        assert self.processorMetadataEvent.eventType == "processorMetadataEvent"
        assert self.processorMetadataEvent.event == "processor metadata event"
        assert self.processorMetadataEvent.classType == "ProcessorMetadataEvent"
        assert self.processorMetadataEvent.className == "ProcessorMetadataEvent"
        assert self.processorMetadataEvent.isConform == True

    def test_creation(self):
        defaultProcessorMetadataEvent = ProcessorMetadataEvent()
        assert defaultProcessorMetadataEvent.id == 0
        assert defaultProcessorMetadataEvent.readOnly == True
        assert defaultProcessorMetadataEvent.metadataField == ""
        assert defaultProcessorMetadataEvent.modifiedKeys == []
        assert defaultProcessorMetadataEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorMetadataEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorMetadataEvent.targetComponentName == ""
        assert defaultProcessorMetadataEvent.targetComponentType == ""
        assert defaultProcessorMetadataEvent.targetSystemId == 0
        assert defaultProcessorMetadataEvent.targetId == 0
        assert defaultProcessorMetadataEvent.targetClassUuid == ""
        assert defaultProcessorMetadataEvent.targetClassName == ""
        assert defaultProcessorMetadataEvent.targetClassId == 0
        assert defaultProcessorMetadataEvent.targetClassCode == 0
        assert defaultProcessorMetadataEvent.eventType == "processorMetadataEvent"
        assert defaultProcessorMetadataEvent.event == "processor metadata event"
        assert defaultProcessorMetadataEvent.eventCode == 0
        assert defaultProcessorMetadataEvent.eventLevel == 0
        assert defaultProcessorMetadataEvent.classType == "ProcessorMetadataEvent"
        assert defaultProcessorMetadataEvent.className == "ProcessorMetadataEvent"
        assert defaultProcessorMetadataEvent.isConform == True

        with self.assertRaises(ProcessorMetadataEvent):
            raise defaultProcessorMetadataEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorMetadataEvent
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultProcessorMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultProcessorMetadataEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorMetadataEvent
        with self.assertRaises(Event):
            raise defaultProcessorMetadataEvent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                ProcessorMetadataEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorMetadataEvent.to_dict()
        createdProcessorMetadataEvent = ProcessorMetadataEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorMetadataEvent, ProcessorMetadataEvent)
        assert createdProcessorMetadataEvent == self.processorMetadataEvent
        assert createdProcessorMetadataEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorMetadataEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorMetadataEvent = ProcessorMetadataEvent.__init_from_json__(self.processorMetadataEvent.to_json())
        assert isinstance(createdProcessorMetadataEvent, ProcessorMetadataEvent)
        assert createdProcessorMetadataEvent == self.processorMetadataEvent

        with self.assertRaises(TypeError):
            ProcessorMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorMetadataEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorMetadataEvent = ProcessorMetadataEvent.__init_from_bytes__(self.processorMetadataEvent.to_bytes())
        assert isinstance(createdProcessorMetadataEvent, ProcessorMetadataEvent)
        assert createdProcessorMetadataEvent == self.processorMetadataEvent

        with self.assertRaises(TypeError):
            ProcessorMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorMetadataEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.processorMetadataEvent, attributeName, newValue)
            assert getattr(self.processorMetadataEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorMetadataEvent, attributeName, badValue)
            assert getattr(self.processorMetadataEvent, attributeName) == newValue

            self.processorMetadataEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorMetadataEvent, attributeName, newValue)
            self.processorMetadataEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorMetadataEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.processorMetadataEvent, attributeName)
            setattr(self.processorMetadataEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorMetadataEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorMetadataEvent.check_attributes_conformity() == False
            assert self.processorMetadataEvent.isConform == False
            assert str(self.processorMetadataEvent) == NOT_CONFORM_TEXT

            setattr(self.processorMetadataEvent, f"_{attributeName}", value)
            assert getattr(self.processorMetadataEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorMetadataEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorMetadataEvent.set_target_from_instance(source) == True
        assert self.processorMetadataEvent.targetId == 55
        assert self.processorMetadataEvent.targetClassUuid == source.uuid
        assert self.processorMetadataEvent.targetClassName == source.className
        assert self.processorMetadataEvent.targetClassId == 12
        assert self.processorMetadataEvent.targetClassCode == 0x120
        assert self.processorMetadataEvent.targetComponentName == source.componentName
        assert self.processorMetadataEvent.targetComponentType == source.componentType
        assert self.processorMetadataEvent.targetSystemId == source.systemId
        assert self.processorMetadataEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorMetadataEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorMetadataEvent.set_target_from_instance(badSource) == False
        assert self.processorMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.processorMetadataEvent.set_target_from_instance(source) == False

        self.processorMetadataEvent.lock()
        assert self.processorMetadataEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorMetadataEvent.set_target_from_component(source) == True
        assert self.processorMetadataEvent.targetId == 55
        assert self.processorMetadataEvent.targetClassUuid == source.uuid
        assert self.processorMetadataEvent.targetClassName == source.className
        assert self.processorMetadataEvent.targetClassId == 12
        assert self.processorMetadataEvent.targetClassCode == 0x120
        assert self.processorMetadataEvent.targetComponentName == source.componentName
        assert self.processorMetadataEvent.targetComponentType == source.componentType
        assert self.processorMetadataEvent.targetSystemId == source.systemId
        assert self.processorMetadataEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorMetadataEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorMetadataEvent.set_target_from_component(badSource) == False
        assert self.processorMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.processorMetadataEvent.set_target_from_component(source) == False

        self.processorMetadataEvent.lock()
        assert self.processorMetadataEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorMetadataEvent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.processorMetadataEvent.metadataField == "tags"
        assert self.processorMetadataEvent.modifiedKeys == ["tags"]
        assert self.processorMetadataEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorMetadataEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorMetadataEvent.targetComponentName == "new component"
        assert self.processorMetadataEvent.targetComponentType == "soundCard"
        assert self.processorMetadataEvent.targetSystemId == 8
        assert self.processorMetadataEvent.targetId == 43
        assert self.processorMetadataEvent.targetClassUuid == "new-target-uuid"
        assert self.processorMetadataEvent.targetClassName == "NewTarget"
        assert self.processorMetadataEvent.targetClassId == 11
        assert self.processorMetadataEvent.targetClassCode == 257
        assert self.processorMetadataEvent.description == "updated"

        assert self.processorMetadataEvent.update({"unknownKey": 1}) == False
        assert self.processorMetadataEvent.update("not_a_dict") == False
        assert self.processorMetadataEvent.update({"readOnly": True}) == True
        assert self.processorMetadataEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorMetadataEvent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.processorMetadataEvent.checksum
        assert "checksum" not in self.processorMetadataEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorMetadataEvent(readOnly=False)
        assert target.from_dict(self.processorMetadataEvent.to_dict()) == True
        assert target == self.processorMetadataEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorMetadataEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorMetadataEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorMetadataEvent)
        assert "metadataField: description" in text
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
        assert self.processorMetadataEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorMetadataEvent.uuid == "restored-uuid"
        assert self.processorMetadataEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorMetadataEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorMetadataEvent.checksum
        assert self.processorMetadataEvent.restore_identity({}) == False
        assert self.processorMetadataEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorMetadataEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorMetadataEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorMetadataEvent.clone()
            assert clone.uuid != self.processorMetadataEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorMetadataEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorMetadataEvent = self.build_processorMetadataEvent(readOnly=True)
        assert lockedProcessorMetadataEvent.unlock() == True
        assert lockedProcessorMetadataEvent.instanceVersion == 2
        assert lockedProcessorMetadataEvent.unlock() == False
        assert lockedProcessorMetadataEvent.instanceVersion == 2
