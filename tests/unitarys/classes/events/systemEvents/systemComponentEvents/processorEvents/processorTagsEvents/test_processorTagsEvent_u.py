"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsEvent import *

class Test_processorTagsEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorTagsEvent

            attribute:
                processorTagsEvent: class to test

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

    def build_processorTagsEvent(self, readOnly: bool = False):
        return ProcessorTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="processorTagsEvent",
            event="processor tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagsEvent",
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
            self.processorTagsEvent = self.build_processorTagsEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTagsEvent, ProcessorTagsEvent)
        assert isinstance(self.processorTagsEvent, ProcessorEvent)
        assert isinstance(self.processorTagsEvent, SystemComponentTagsEvent)
        assert isinstance(self.processorTagsEvent, SystemComponentEvent)
        assert isinstance(self.processorTagsEvent, ClassTagsEvent)
        assert isinstance(self.processorTagsEvent, ClassEvent)
        assert isinstance(self.processorTagsEvent, Event)
        assert isinstance(self.processorTagsEvent, MainClass)
        assert isinstance(self.processorTagsEvent, Exception)

        assert self.processorTagsEvent.id == 1
        assert self.processorTagsEvent.tagAction == "added"
        assert self.processorTagsEvent.targetTag == "office"
        assert self.processorTagsEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTagsEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorTagsEvent.targetComponentName == "test component"
        assert self.processorTagsEvent.targetComponentType == "graphicCard"
        assert self.processorTagsEvent.targetSystemId == 7
        assert self.processorTagsEvent.targetId == 42
        assert self.processorTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTagsEvent.targetClassName == "TestTarget"
        assert self.processorTagsEvent.targetClassId == 10
        assert self.processorTagsEvent.targetClassCode == 256
        assert self.processorTagsEvent.eventType == "processorTagsEvent"
        assert self.processorTagsEvent.event == "processor tags event"
        assert self.processorTagsEvent.classType == "ProcessorTagsEvent"
        assert self.processorTagsEvent.className == "ProcessorTagsEvent"
        assert self.processorTagsEvent.isConform == True

    def test_creation(self):
        defaultProcessorTagsEvent = ProcessorTagsEvent()
        assert defaultProcessorTagsEvent.id == 0
        assert defaultProcessorTagsEvent.readOnly == True
        assert defaultProcessorTagsEvent.tagAction == ""
        assert defaultProcessorTagsEvent.targetTag == ""
        assert defaultProcessorTagsEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTagsEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTagsEvent.targetComponentName == ""
        assert defaultProcessorTagsEvent.targetComponentType == ""
        assert defaultProcessorTagsEvent.targetSystemId == 0
        assert defaultProcessorTagsEvent.targetId == 0
        assert defaultProcessorTagsEvent.targetClassUuid == ""
        assert defaultProcessorTagsEvent.targetClassName == ""
        assert defaultProcessorTagsEvent.targetClassId == 0
        assert defaultProcessorTagsEvent.targetClassCode == 0
        assert defaultProcessorTagsEvent.eventType == "processorTagsEvent"
        assert defaultProcessorTagsEvent.event == "processor tags event"
        assert defaultProcessorTagsEvent.eventCode == 0
        assert defaultProcessorTagsEvent.eventLevel == 0
        assert defaultProcessorTagsEvent.classType == "ProcessorTagsEvent"
        assert defaultProcessorTagsEvent.className == "ProcessorTagsEvent"
        assert defaultProcessorTagsEvent.isConform == True

        with self.assertRaises(ProcessorTagsEvent):
            raise defaultProcessorTagsEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultProcessorTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise defaultProcessorTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTagsEvent
        with self.assertRaises(Event):
            raise defaultProcessorTagsEvent

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                ProcessorTagsEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTagsEvent.to_dict()
        createdProcessorTagsEvent = ProcessorTagsEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTagsEvent, ProcessorTagsEvent)
        assert createdProcessorTagsEvent == self.processorTagsEvent
        assert createdProcessorTagsEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTagsEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTagsEvent = ProcessorTagsEvent.__init_from_json__(self.processorTagsEvent.to_json())
        assert isinstance(createdProcessorTagsEvent, ProcessorTagsEvent)
        assert createdProcessorTagsEvent == self.processorTagsEvent

        with self.assertRaises(TypeError):
            ProcessorTagsEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTagsEvent = ProcessorTagsEvent.__init_from_bytes__(self.processorTagsEvent.to_bytes())
        assert isinstance(createdProcessorTagsEvent, ProcessorTagsEvent)
        assert createdProcessorTagsEvent == self.processorTagsEvent

        with self.assertRaises(TypeError):
            ProcessorTagsEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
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
            setattr(self.processorTagsEvent, attributeName, newValue)
            assert getattr(self.processorTagsEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTagsEvent, attributeName, badValue)
            assert getattr(self.processorTagsEvent, attributeName) == newValue

            self.processorTagsEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTagsEvent, attributeName, newValue)
            self.processorTagsEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTagsEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
            value = getattr(self.processorTagsEvent, attributeName)
            setattr(self.processorTagsEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorTagsEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorTagsEvent.check_attributes_conformity() == False
            assert self.processorTagsEvent.isConform == False
            assert str(self.processorTagsEvent) == NOT_CONFORM_TEXT

            setattr(self.processorTagsEvent, f"_{attributeName}", value)
            assert getattr(self.processorTagsEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorTagsEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorTagsEvent.set_target_from_instance(source) == True
        assert self.processorTagsEvent.targetId == 55
        assert self.processorTagsEvent.targetClassUuid == source.uuid
        assert self.processorTagsEvent.targetClassName == source.className
        assert self.processorTagsEvent.targetClassId == 12
        assert self.processorTagsEvent.targetClassCode == 0x120
        assert self.processorTagsEvent.targetComponentName == source.componentName
        assert self.processorTagsEvent.targetComponentType == source.componentType
        assert self.processorTagsEvent.targetSystemId == source.systemId
        assert self.processorTagsEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagsEvent.set_target_from_instance(badSource) == False
        assert self.processorTagsEvent.targetId == 55

        source._componentName = 123
        assert self.processorTagsEvent.set_target_from_instance(source) == False

        self.processorTagsEvent.lock()
        assert self.processorTagsEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorTagsEvent.set_target_from_component(source) == True
        assert self.processorTagsEvent.targetId == 55
        assert self.processorTagsEvent.targetClassUuid == source.uuid
        assert self.processorTagsEvent.targetClassName == source.className
        assert self.processorTagsEvent.targetClassId == 12
        assert self.processorTagsEvent.targetClassCode == 0x120
        assert self.processorTagsEvent.targetComponentName == source.componentName
        assert self.processorTagsEvent.targetComponentType == source.componentType
        assert self.processorTagsEvent.targetSystemId == source.systemId
        assert self.processorTagsEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagsEvent.set_target_from_component(badSource) == False
        assert self.processorTagsEvent.targetId == 55

        source._componentName = 123
        assert self.processorTagsEvent.set_target_from_component(source) == False

        self.processorTagsEvent.lock()
        assert self.processorTagsEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.processorTagsEvent.tagAction == "removed"
        assert self.processorTagsEvent.targetTag == "home"
        assert self.processorTagsEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTagsEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorTagsEvent.targetComponentName == "new component"
        assert self.processorTagsEvent.targetComponentType == "soundCard"
        assert self.processorTagsEvent.targetSystemId == 8
        assert self.processorTagsEvent.targetId == 43
        assert self.processorTagsEvent.targetClassUuid == "new-target-uuid"
        assert self.processorTagsEvent.targetClassName == "NewTarget"
        assert self.processorTagsEvent.targetClassId == 11
        assert self.processorTagsEvent.targetClassCode == 257
        assert self.processorTagsEvent.description == "updated"

        assert self.processorTagsEvent.update({"unknownKey": 1}) == False
        assert self.processorTagsEvent.update("not_a_dict") == False
        assert self.processorTagsEvent.update({"readOnly": True}) == True
        assert self.processorTagsEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTagsEvent.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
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
        assert data["checksum"] == self.processorTagsEvent.checksum
        assert "checksum" not in self.processorTagsEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTagsEvent(readOnly=False)
        assert target.from_dict(self.processorTagsEvent.to_dict()) == True
        assert target == self.processorTagsEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTagsEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTagsEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTagsEvent)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.processorTagsEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTagsEvent.uuid == "restored-uuid"
        assert self.processorTagsEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTagsEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTagsEvent.checksum
        assert self.processorTagsEvent.restore_identity({}) == False
        assert self.processorTagsEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTagsEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTagsEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTagsEvent.clone()
            assert clone.uuid != self.processorTagsEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTagsEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTagsEvent = self.build_processorTagsEvent(readOnly=True)
        assert lockedProcessorTagsEvent.unlock() == True
        assert lockedProcessorTagsEvent.instanceVersion == 2
        assert lockedProcessorTagsEvent.unlock() == False
        assert lockedProcessorTagsEvent.instanceVersion == 2
