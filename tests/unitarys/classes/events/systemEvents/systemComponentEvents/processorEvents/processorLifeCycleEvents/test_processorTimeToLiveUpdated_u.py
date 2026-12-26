"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveUpdated import *

class Test_processorTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorTimeToLiveUpdated

            attribute:
                processorTimeToLiveUpdated: class to test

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

    def build_processorTimeToLiveUpdated(self, readOnly: bool = False):
        return ProcessorTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="processorTimeToLiveUpdated",
            event="processor time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTimeToLiveUpdated",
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
            self.processorTimeToLiveUpdated = self.build_processorTimeToLiveUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTimeToLiveUpdated, ProcessorTimeToLiveUpdated)
        assert isinstance(self.processorTimeToLiveUpdated, ProcessorLifeCycleEvent)
        assert isinstance(self.processorTimeToLiveUpdated, ProcessorEvent)
        assert isinstance(self.processorTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.processorTimeToLiveUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorTimeToLiveUpdated, SystemComponentEvent)
        assert isinstance(self.processorTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.processorTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.processorTimeToLiveUpdated, Event)
        assert isinstance(self.processorTimeToLiveUpdated, MainClass)
        assert isinstance(self.processorTimeToLiveUpdated, Exception)

        assert self.processorTimeToLiveUpdated.id == 1
        assert self.processorTimeToLiveUpdated.oldTimeToLive == 10
        assert self.processorTimeToLiveUpdated.newTimeToLive == 30
        assert self.processorTimeToLiveUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTimeToLiveUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorTimeToLiveUpdated.targetComponentName == "test component"
        assert self.processorTimeToLiveUpdated.targetComponentType == "graphicCard"
        assert self.processorTimeToLiveUpdated.targetSystemId == 7
        assert self.processorTimeToLiveUpdated.targetId == 42
        assert self.processorTimeToLiveUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTimeToLiveUpdated.targetClassName == "TestTarget"
        assert self.processorTimeToLiveUpdated.targetClassId == 10
        assert self.processorTimeToLiveUpdated.targetClassCode == 256
        assert self.processorTimeToLiveUpdated.eventType == "processorTimeToLiveUpdated"
        assert self.processorTimeToLiveUpdated.event == "processor time to live updated"
        assert self.processorTimeToLiveUpdated.classType == "ProcessorTimeToLiveUpdated"
        assert self.processorTimeToLiveUpdated.className == "ProcessorTimeToLiveUpdated"
        assert self.processorTimeToLiveUpdated.isConform == True

    def test_creation(self):
        defaultProcessorTimeToLiveUpdated = ProcessorTimeToLiveUpdated()
        assert defaultProcessorTimeToLiveUpdated.id == 0
        assert defaultProcessorTimeToLiveUpdated.readOnly == True
        assert defaultProcessorTimeToLiveUpdated.oldTimeToLive == 0
        assert defaultProcessorTimeToLiveUpdated.newTimeToLive == 0
        assert defaultProcessorTimeToLiveUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTimeToLiveUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTimeToLiveUpdated.targetComponentName == ""
        assert defaultProcessorTimeToLiveUpdated.targetComponentType == ""
        assert defaultProcessorTimeToLiveUpdated.targetSystemId == 0
        assert defaultProcessorTimeToLiveUpdated.targetId == 0
        assert defaultProcessorTimeToLiveUpdated.targetClassUuid == ""
        assert defaultProcessorTimeToLiveUpdated.targetClassName == ""
        assert defaultProcessorTimeToLiveUpdated.targetClassId == 0
        assert defaultProcessorTimeToLiveUpdated.targetClassCode == 0
        assert defaultProcessorTimeToLiveUpdated.eventType == "processorLifeCycleEvent"
        assert defaultProcessorTimeToLiveUpdated.event == "processor time to live updated"
        assert defaultProcessorTimeToLiveUpdated.eventCode == 0
        assert defaultProcessorTimeToLiveUpdated.eventLevel == 0
        assert defaultProcessorTimeToLiveUpdated.classType == "ProcessorTimeToLiveUpdated"
        assert defaultProcessorTimeToLiveUpdated.className == "ProcessorTimeToLiveUpdated"
        assert defaultProcessorTimeToLiveUpdated.isConform == True

        with self.assertRaises(ProcessorTimeToLiveUpdated):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTimeToLiveUpdated
        with self.assertRaises(Event):
            raise defaultProcessorTimeToLiveUpdated

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                ProcessorTimeToLiveUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTimeToLiveUpdated.to_dict()
        createdProcessorTimeToLiveUpdated = ProcessorTimeToLiveUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTimeToLiveUpdated, ProcessorTimeToLiveUpdated)
        assert createdProcessorTimeToLiveUpdated == self.processorTimeToLiveUpdated
        assert createdProcessorTimeToLiveUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTimeToLiveUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTimeToLiveUpdated = ProcessorTimeToLiveUpdated.__init_from_json__(self.processorTimeToLiveUpdated.to_json())
        assert isinstance(createdProcessorTimeToLiveUpdated, ProcessorTimeToLiveUpdated)
        assert createdProcessorTimeToLiveUpdated == self.processorTimeToLiveUpdated

        with self.assertRaises(TypeError):
            ProcessorTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTimeToLiveUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTimeToLiveUpdated = ProcessorTimeToLiveUpdated.__init_from_bytes__(self.processorTimeToLiveUpdated.to_bytes())
        assert isinstance(createdProcessorTimeToLiveUpdated, ProcessorTimeToLiveUpdated)
        assert createdProcessorTimeToLiveUpdated == self.processorTimeToLiveUpdated

        with self.assertRaises(TypeError):
            ProcessorTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTimeToLiveUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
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
            setattr(self.processorTimeToLiveUpdated, attributeName, newValue)
            assert getattr(self.processorTimeToLiveUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTimeToLiveUpdated, attributeName, badValue)
            assert getattr(self.processorTimeToLiveUpdated, attributeName) == newValue

            self.processorTimeToLiveUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTimeToLiveUpdated, attributeName, newValue)
            self.processorTimeToLiveUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTimeToLiveUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
            value = getattr(self.processorTimeToLiveUpdated, attributeName)
            setattr(self.processorTimeToLiveUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorTimeToLiveUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.processorTimeToLiveUpdated.isConform == False
            assert str(self.processorTimeToLiveUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorTimeToLiveUpdated, f"_{attributeName}", value)
            assert getattr(self.processorTimeToLiveUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorTimeToLiveUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.processorTimeToLiveUpdated.targetId == 55
        assert self.processorTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.processorTimeToLiveUpdated.targetClassName == source.className
        assert self.processorTimeToLiveUpdated.targetClassId == 12
        assert self.processorTimeToLiveUpdated.targetClassCode == 0x120
        assert self.processorTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.processorTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.processorTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.processorTimeToLiveUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTimeToLiveUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTimeToLiveUpdated.set_target_from_instance(badSource) == False
        assert self.processorTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.processorTimeToLiveUpdated.set_target_from_instance(source) == False

        self.processorTimeToLiveUpdated.lock()
        assert self.processorTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorTimeToLiveUpdated.set_target_from_component(source) == True
        assert self.processorTimeToLiveUpdated.targetId == 55
        assert self.processorTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.processorTimeToLiveUpdated.targetClassName == source.className
        assert self.processorTimeToLiveUpdated.targetClassId == 12
        assert self.processorTimeToLiveUpdated.targetClassCode == 0x120
        assert self.processorTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.processorTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.processorTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.processorTimeToLiveUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTimeToLiveUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTimeToLiveUpdated.set_target_from_component(badSource) == False
        assert self.processorTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.processorTimeToLiveUpdated.set_target_from_component(source) == False

        self.processorTimeToLiveUpdated.lock()
        assert self.processorTimeToLiveUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTimeToLiveUpdated.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.processorTimeToLiveUpdated.oldTimeToLive == 20
        assert self.processorTimeToLiveUpdated.newTimeToLive == 40
        assert self.processorTimeToLiveUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTimeToLiveUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorTimeToLiveUpdated.targetComponentName == "new component"
        assert self.processorTimeToLiveUpdated.targetComponentType == "soundCard"
        assert self.processorTimeToLiveUpdated.targetSystemId == 8
        assert self.processorTimeToLiveUpdated.targetId == 43
        assert self.processorTimeToLiveUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorTimeToLiveUpdated.targetClassName == "NewTarget"
        assert self.processorTimeToLiveUpdated.targetClassId == 11
        assert self.processorTimeToLiveUpdated.targetClassCode == 257
        assert self.processorTimeToLiveUpdated.description == "updated"

        assert self.processorTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.processorTimeToLiveUpdated.update("not_a_dict") == False
        assert self.processorTimeToLiveUpdated.update({"readOnly": True}) == True
        assert self.processorTimeToLiveUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTimeToLiveUpdated.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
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
        assert data["checksum"] == self.processorTimeToLiveUpdated.checksum
        assert "checksum" not in self.processorTimeToLiveUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTimeToLiveUpdated(readOnly=False)
        assert target.from_dict(self.processorTimeToLiveUpdated.to_dict()) == True
        assert target == self.processorTimeToLiveUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTimeToLiveUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTimeToLiveUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTimeToLiveUpdated)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.processorTimeToLiveUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTimeToLiveUpdated.uuid == "restored-uuid"
        assert self.processorTimeToLiveUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTimeToLiveUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTimeToLiveUpdated.checksum
        assert self.processorTimeToLiveUpdated.restore_identity({}) == False
        assert self.processorTimeToLiveUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTimeToLiveUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTimeToLiveUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTimeToLiveUpdated.clone()
            assert clone.uuid != self.processorTimeToLiveUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTimeToLiveUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTimeToLiveUpdated = self.build_processorTimeToLiveUpdated(readOnly=True)
        assert lockedProcessorTimeToLiveUpdated.unlock() == True
        assert lockedProcessorTimeToLiveUpdated.instanceVersion == 2
        assert lockedProcessorTimeToLiveUpdated.unlock() == False
        assert lockedProcessorTimeToLiveUpdated.instanceVersion == 2
