"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorAccessEvent import *

class Test_processorAccessEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorAccessEvent

            attribute:
                processorAccessEvent: class to test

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

    def build_processorAccessEvent(self, readOnly: bool = False):
        return ProcessorAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="processorAccessEvent",
            event="processor access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAccessEvent",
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
            self.processorAccessEvent = self.build_processorAccessEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorAccessEvent, ProcessorAccessEvent)
        assert isinstance(self.processorAccessEvent, ProcessorEvent)
        assert isinstance(self.processorAccessEvent, SystemComponentAccessEvent)
        assert isinstance(self.processorAccessEvent, SystemComponentEvent)
        assert isinstance(self.processorAccessEvent, ClassAccessEvent)
        assert isinstance(self.processorAccessEvent, ClassEvent)
        assert isinstance(self.processorAccessEvent, Event)
        assert isinstance(self.processorAccessEvent, MainClass)
        assert isinstance(self.processorAccessEvent, Exception)

        assert self.processorAccessEvent.id == 1
        assert self.processorAccessEvent.accessorName == "test user"
        assert self.processorAccessEvent.accessType == "read"
        assert self.processorAccessEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorAccessEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorAccessEvent.targetComponentName == "test component"
        assert self.processorAccessEvent.targetComponentType == "graphicCard"
        assert self.processorAccessEvent.targetSystemId == 7
        assert self.processorAccessEvent.targetId == 42
        assert self.processorAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorAccessEvent.targetClassName == "TestTarget"
        assert self.processorAccessEvent.targetClassId == 10
        assert self.processorAccessEvent.targetClassCode == 256
        assert self.processorAccessEvent.eventType == "processorAccessEvent"
        assert self.processorAccessEvent.event == "processor access event"
        assert self.processorAccessEvent.classType == "ProcessorAccessEvent"
        assert self.processorAccessEvent.className == "ProcessorAccessEvent"
        assert self.processorAccessEvent.isConform == True

    def test_creation(self):
        defaultProcessorAccessEvent = ProcessorAccessEvent()
        assert defaultProcessorAccessEvent.id == 0
        assert defaultProcessorAccessEvent.readOnly == True
        assert defaultProcessorAccessEvent.accessorName == ""
        assert defaultProcessorAccessEvent.accessType == "read"
        assert defaultProcessorAccessEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorAccessEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorAccessEvent.targetComponentName == ""
        assert defaultProcessorAccessEvent.targetComponentType == ""
        assert defaultProcessorAccessEvent.targetSystemId == 0
        assert defaultProcessorAccessEvent.targetId == 0
        assert defaultProcessorAccessEvent.targetClassUuid == ""
        assert defaultProcessorAccessEvent.targetClassName == ""
        assert defaultProcessorAccessEvent.targetClassId == 0
        assert defaultProcessorAccessEvent.targetClassCode == 0
        assert defaultProcessorAccessEvent.eventType == "processorAccessEvent"
        assert defaultProcessorAccessEvent.event == "processor access event"
        assert defaultProcessorAccessEvent.eventCode == 0
        assert defaultProcessorAccessEvent.eventLevel == 0
        assert defaultProcessorAccessEvent.classType == "ProcessorAccessEvent"
        assert defaultProcessorAccessEvent.className == "ProcessorAccessEvent"
        assert defaultProcessorAccessEvent.isConform == True

        with self.assertRaises(ProcessorAccessEvent):
            raise defaultProcessorAccessEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultProcessorAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultProcessorAccessEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorAccessEvent
        with self.assertRaises(Event):
            raise defaultProcessorAccessEvent

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                ProcessorAccessEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorAccessEvent.to_dict()
        createdProcessorAccessEvent = ProcessorAccessEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorAccessEvent, ProcessorAccessEvent)
        assert createdProcessorAccessEvent == self.processorAccessEvent
        assert createdProcessorAccessEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorAccessEvent = ProcessorAccessEvent.__init_from_json__(self.processorAccessEvent.to_json())
        assert isinstance(createdProcessorAccessEvent, ProcessorAccessEvent)
        assert createdProcessorAccessEvent == self.processorAccessEvent

        with self.assertRaises(TypeError):
            ProcessorAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorAccessEvent = ProcessorAccessEvent.__init_from_bytes__(self.processorAccessEvent.to_bytes())
        assert isinstance(createdProcessorAccessEvent, ProcessorAccessEvent)
        assert createdProcessorAccessEvent == self.processorAccessEvent

        with self.assertRaises(TypeError):
            ProcessorAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.processorAccessEvent, attributeName, newValue)
            assert getattr(self.processorAccessEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorAccessEvent, attributeName, badValue)
            assert getattr(self.processorAccessEvent, attributeName) == newValue

            self.processorAccessEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorAccessEvent, attributeName, newValue)
            self.processorAccessEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorAccessEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.processorAccessEvent, attributeName)
            setattr(self.processorAccessEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorAccessEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorAccessEvent.check_attributes_conformity() == False
            assert self.processorAccessEvent.isConform == False
            assert str(self.processorAccessEvent) == NOT_CONFORM_TEXT

            setattr(self.processorAccessEvent, f"_{attributeName}", value)
            assert getattr(self.processorAccessEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorAccessEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorAccessEvent.set_target_from_instance(source) == True
        assert self.processorAccessEvent.targetId == 55
        assert self.processorAccessEvent.targetClassUuid == source.uuid
        assert self.processorAccessEvent.targetClassName == source.className
        assert self.processorAccessEvent.targetClassId == 12
        assert self.processorAccessEvent.targetClassCode == 0x120
        assert self.processorAccessEvent.targetComponentName == source.componentName
        assert self.processorAccessEvent.targetComponentType == source.componentType
        assert self.processorAccessEvent.targetSystemId == source.systemId
        assert self.processorAccessEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAccessEvent.set_target_from_instance(badSource) == False
        assert self.processorAccessEvent.targetId == 55

        source._componentName = 123
        assert self.processorAccessEvent.set_target_from_instance(source) == False

        self.processorAccessEvent.lock()
        assert self.processorAccessEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorAccessEvent.set_target_from_component(source) == True
        assert self.processorAccessEvent.targetId == 55
        assert self.processorAccessEvent.targetClassUuid == source.uuid
        assert self.processorAccessEvent.targetClassName == source.className
        assert self.processorAccessEvent.targetClassId == 12
        assert self.processorAccessEvent.targetClassCode == 0x120
        assert self.processorAccessEvent.targetComponentName == source.componentName
        assert self.processorAccessEvent.targetComponentType == source.componentType
        assert self.processorAccessEvent.targetSystemId == source.systemId
        assert self.processorAccessEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAccessEvent.set_target_from_component(badSource) == False
        assert self.processorAccessEvent.targetId == 55

        source._componentName = 123
        assert self.processorAccessEvent.set_target_from_component(source) == False

        self.processorAccessEvent.lock()
        assert self.processorAccessEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorAccessEvent.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.processorAccessEvent.accessorName == "new user"
        assert self.processorAccessEvent.accessType == "write"
        assert self.processorAccessEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorAccessEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorAccessEvent.targetComponentName == "new component"
        assert self.processorAccessEvent.targetComponentType == "soundCard"
        assert self.processorAccessEvent.targetSystemId == 8
        assert self.processorAccessEvent.targetId == 43
        assert self.processorAccessEvent.targetClassUuid == "new-target-uuid"
        assert self.processorAccessEvent.targetClassName == "NewTarget"
        assert self.processorAccessEvent.targetClassId == 11
        assert self.processorAccessEvent.targetClassCode == 257
        assert self.processorAccessEvent.description == "updated"

        assert self.processorAccessEvent.update({"unknownKey": 1}) == False
        assert self.processorAccessEvent.update("not_a_dict") == False
        assert self.processorAccessEvent.update({"readOnly": True}) == True
        assert self.processorAccessEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorAccessEvent.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.processorAccessEvent.checksum
        assert "checksum" not in self.processorAccessEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorAccessEvent(readOnly=False)
        assert target.from_dict(self.processorAccessEvent.to_dict()) == True
        assert target == self.processorAccessEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorAccessEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorAccessEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorAccessEvent)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.processorAccessEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorAccessEvent.uuid == "restored-uuid"
        assert self.processorAccessEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorAccessEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorAccessEvent.checksum
        assert self.processorAccessEvent.restore_identity({}) == False
        assert self.processorAccessEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorAccessEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorAccessEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorAccessEvent.clone()
            assert clone.uuid != self.processorAccessEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorAccessEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorAccessEvent = self.build_processorAccessEvent(readOnly=True)
        assert lockedProcessorAccessEvent.unlock() == True
        assert lockedProcessorAccessEvent.instanceVersion == 2
        assert lockedProcessorAccessEvent.unlock() == False
        assert lockedProcessorAccessEvent.instanceVersion == 2
