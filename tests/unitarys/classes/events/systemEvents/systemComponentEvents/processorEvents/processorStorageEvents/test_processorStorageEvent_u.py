"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorStorageEvent import *

class Test_processorStorageEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorStorageEvent

            attribute:
                processorStorageEvent: class to test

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

    def build_processorStorageEvent(self, readOnly: bool = False):
        return ProcessorStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="processorStorageEvent",
            event="processor storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStorageEvent",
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
            self.processorStorageEvent = self.build_processorStorageEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorStorageEvent, ProcessorStorageEvent)
        assert isinstance(self.processorStorageEvent, ProcessorEvent)
        assert isinstance(self.processorStorageEvent, SystemComponentStorageEvent)
        assert isinstance(self.processorStorageEvent, SystemComponentEvent)
        assert isinstance(self.processorStorageEvent, ClassStorageEvent)
        assert isinstance(self.processorStorageEvent, ClassEvent)
        assert isinstance(self.processorStorageEvent, Event)
        assert isinstance(self.processorStorageEvent, MainClass)
        assert isinstance(self.processorStorageEvent, Exception)

        assert self.processorStorageEvent.id == 1
        assert self.processorStorageEvent.storageName == "test storage"
        assert self.processorStorageEvent.storageAction == "saved"
        assert self.processorStorageEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorStorageEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorStorageEvent.targetComponentName == "test component"
        assert self.processorStorageEvent.targetComponentType == "graphicCard"
        assert self.processorStorageEvent.targetSystemId == 7
        assert self.processorStorageEvent.targetId == 42
        assert self.processorStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorStorageEvent.targetClassName == "TestTarget"
        assert self.processorStorageEvent.targetClassId == 10
        assert self.processorStorageEvent.targetClassCode == 256
        assert self.processorStorageEvent.eventType == "processorStorageEvent"
        assert self.processorStorageEvent.event == "processor storage event"
        assert self.processorStorageEvent.classType == "ProcessorStorageEvent"
        assert self.processorStorageEvent.className == "ProcessorStorageEvent"
        assert self.processorStorageEvent.isConform == True

    def test_creation(self):
        defaultProcessorStorageEvent = ProcessorStorageEvent()
        assert defaultProcessorStorageEvent.id == 0
        assert defaultProcessorStorageEvent.readOnly == True
        assert defaultProcessorStorageEvent.storageName == ""
        assert defaultProcessorStorageEvent.storageAction == ""
        assert defaultProcessorStorageEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorStorageEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorStorageEvent.targetComponentName == ""
        assert defaultProcessorStorageEvent.targetComponentType == ""
        assert defaultProcessorStorageEvent.targetSystemId == 0
        assert defaultProcessorStorageEvent.targetId == 0
        assert defaultProcessorStorageEvent.targetClassUuid == ""
        assert defaultProcessorStorageEvent.targetClassName == ""
        assert defaultProcessorStorageEvent.targetClassId == 0
        assert defaultProcessorStorageEvent.targetClassCode == 0
        assert defaultProcessorStorageEvent.eventType == "processorStorageEvent"
        assert defaultProcessorStorageEvent.event == "processor storage event"
        assert defaultProcessorStorageEvent.eventCode == 0
        assert defaultProcessorStorageEvent.eventLevel == 0
        assert defaultProcessorStorageEvent.classType == "ProcessorStorageEvent"
        assert defaultProcessorStorageEvent.className == "ProcessorStorageEvent"
        assert defaultProcessorStorageEvent.isConform == True

        with self.assertRaises(ProcessorStorageEvent):
            raise defaultProcessorStorageEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultProcessorStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultProcessorStorageEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorStorageEvent
        with self.assertRaises(Event):
            raise defaultProcessorStorageEvent

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                ProcessorStorageEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorStorageEvent.to_dict()
        createdProcessorStorageEvent = ProcessorStorageEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorStorageEvent, ProcessorStorageEvent)
        assert createdProcessorStorageEvent == self.processorStorageEvent
        assert createdProcessorStorageEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorStorageEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorStorageEvent = ProcessorStorageEvent.__init_from_json__(self.processorStorageEvent.to_json())
        assert isinstance(createdProcessorStorageEvent, ProcessorStorageEvent)
        assert createdProcessorStorageEvent == self.processorStorageEvent

        with self.assertRaises(TypeError):
            ProcessorStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorStorageEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorStorageEvent = ProcessorStorageEvent.__init_from_bytes__(self.processorStorageEvent.to_bytes())
        assert isinstance(createdProcessorStorageEvent, ProcessorStorageEvent)
        assert createdProcessorStorageEvent == self.processorStorageEvent

        with self.assertRaises(TypeError):
            ProcessorStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorStorageEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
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
            setattr(self.processorStorageEvent, attributeName, newValue)
            assert getattr(self.processorStorageEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorStorageEvent, attributeName, badValue)
            assert getattr(self.processorStorageEvent, attributeName) == newValue

            self.processorStorageEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorStorageEvent, attributeName, newValue)
            self.processorStorageEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorStorageEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
            value = getattr(self.processorStorageEvent, attributeName)
            setattr(self.processorStorageEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorStorageEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorStorageEvent.check_attributes_conformity() == False
            assert self.processorStorageEvent.isConform == False
            assert str(self.processorStorageEvent) == NOT_CONFORM_TEXT

            setattr(self.processorStorageEvent, f"_{attributeName}", value)
            assert getattr(self.processorStorageEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorStorageEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorStorageEvent.set_target_from_instance(source) == True
        assert self.processorStorageEvent.targetId == 55
        assert self.processorStorageEvent.targetClassUuid == source.uuid
        assert self.processorStorageEvent.targetClassName == source.className
        assert self.processorStorageEvent.targetClassId == 12
        assert self.processorStorageEvent.targetClassCode == 0x120
        assert self.processorStorageEvent.targetComponentName == source.componentName
        assert self.processorStorageEvent.targetComponentType == source.componentType
        assert self.processorStorageEvent.targetSystemId == source.systemId
        assert self.processorStorageEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStorageEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStorageEvent.set_target_from_instance(badSource) == False
        assert self.processorStorageEvent.targetId == 55

        source._componentName = 123
        assert self.processorStorageEvent.set_target_from_instance(source) == False

        self.processorStorageEvent.lock()
        assert self.processorStorageEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorStorageEvent.set_target_from_component(source) == True
        assert self.processorStorageEvent.targetId == 55
        assert self.processorStorageEvent.targetClassUuid == source.uuid
        assert self.processorStorageEvent.targetClassName == source.className
        assert self.processorStorageEvent.targetClassId == 12
        assert self.processorStorageEvent.targetClassCode == 0x120
        assert self.processorStorageEvent.targetComponentName == source.componentName
        assert self.processorStorageEvent.targetComponentType == source.componentType
        assert self.processorStorageEvent.targetSystemId == source.systemId
        assert self.processorStorageEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStorageEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStorageEvent.set_target_from_component(badSource) == False
        assert self.processorStorageEvent.targetId == 55

        source._componentName = 123
        assert self.processorStorageEvent.set_target_from_component(source) == False

        self.processorStorageEvent.lock()
        assert self.processorStorageEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorStorageEvent.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.processorStorageEvent.storageName == "new storage"
        assert self.processorStorageEvent.storageAction == "loaded"
        assert self.processorStorageEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorStorageEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorStorageEvent.targetComponentName == "new component"
        assert self.processorStorageEvent.targetComponentType == "soundCard"
        assert self.processorStorageEvent.targetSystemId == 8
        assert self.processorStorageEvent.targetId == 43
        assert self.processorStorageEvent.targetClassUuid == "new-target-uuid"
        assert self.processorStorageEvent.targetClassName == "NewTarget"
        assert self.processorStorageEvent.targetClassId == 11
        assert self.processorStorageEvent.targetClassCode == 257
        assert self.processorStorageEvent.description == "updated"

        assert self.processorStorageEvent.update({"unknownKey": 1}) == False
        assert self.processorStorageEvent.update("not_a_dict") == False
        assert self.processorStorageEvent.update({"readOnly": True}) == True
        assert self.processorStorageEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorStorageEvent.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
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
        assert data["checksum"] == self.processorStorageEvent.checksum
        assert "checksum" not in self.processorStorageEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorStorageEvent(readOnly=False)
        assert target.from_dict(self.processorStorageEvent.to_dict()) == True
        assert target == self.processorStorageEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorStorageEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorStorageEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorStorageEvent)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.processorStorageEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorStorageEvent.uuid == "restored-uuid"
        assert self.processorStorageEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorStorageEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorStorageEvent.checksum
        assert self.processorStorageEvent.restore_identity({}) == False
        assert self.processorStorageEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorStorageEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorStorageEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorStorageEvent.clone()
            assert clone.uuid != self.processorStorageEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorStorageEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorStorageEvent = self.build_processorStorageEvent(readOnly=True)
        assert lockedProcessorStorageEvent.unlock() == True
        assert lockedProcessorStorageEvent.instanceVersion == 2
        assert lockedProcessorStorageEvent.unlock() == False
        assert lockedProcessorStorageEvent.instanceVersion == 2
