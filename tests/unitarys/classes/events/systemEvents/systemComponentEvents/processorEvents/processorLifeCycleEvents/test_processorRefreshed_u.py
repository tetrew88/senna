"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorRefreshed import *

class Test_processorRefreshed_u(unittest.TestCase):
    """
        testing class of the ProcessorRefreshed

            attribute:
                processorRefreshed: class to test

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

    def build_processorRefreshed(self, readOnly: bool = False):
        return ProcessorRefreshed(
            id=1,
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
            eventType="processorRefreshed",
            event="processor refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorRefreshed",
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
            self.processorRefreshed = self.build_processorRefreshed()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorRefreshed, ProcessorRefreshed)
        assert isinstance(self.processorRefreshed, ProcessorLifeCycleEvent)
        assert isinstance(self.processorRefreshed, ProcessorEvent)
        assert isinstance(self.processorRefreshed, SystemComponentRefreshed)
        assert isinstance(self.processorRefreshed, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorRefreshed, SystemComponentEvent)
        assert isinstance(self.processorRefreshed, ClassLifeCycleEvent)
        assert isinstance(self.processorRefreshed, ClassEvent)
        assert isinstance(self.processorRefreshed, Event)
        assert isinstance(self.processorRefreshed, MainClass)
        assert isinstance(self.processorRefreshed, Exception)

        assert self.processorRefreshed.id == 1
        assert self.processorRefreshed.targetProcessorCurrentFrequency == 3600.0
        assert self.processorRefreshed.targetProcessorUsagePercentage == 12.5
        assert self.processorRefreshed.targetComponentName == "test component"
        assert self.processorRefreshed.targetComponentType == "graphicCard"
        assert self.processorRefreshed.targetSystemId == 7
        assert self.processorRefreshed.targetId == 42
        assert self.processorRefreshed.targetClassUuid == "test-target-uuid-1234"
        assert self.processorRefreshed.targetClassName == "TestTarget"
        assert self.processorRefreshed.targetClassId == 10
        assert self.processorRefreshed.targetClassCode == 256
        assert self.processorRefreshed.eventType == "processorRefreshed"
        assert self.processorRefreshed.event == "processor refreshed"
        assert self.processorRefreshed.classType == "ProcessorRefreshed"
        assert self.processorRefreshed.className == "ProcessorRefreshed"
        assert self.processorRefreshed.isConform == True

    def test_creation(self):
        defaultProcessorRefreshed = ProcessorRefreshed()
        assert defaultProcessorRefreshed.id == 0
        assert defaultProcessorRefreshed.readOnly == True
        assert defaultProcessorRefreshed.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorRefreshed.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorRefreshed.targetComponentName == ""
        assert defaultProcessorRefreshed.targetComponentType == ""
        assert defaultProcessorRefreshed.targetSystemId == 0
        assert defaultProcessorRefreshed.targetId == 0
        assert defaultProcessorRefreshed.targetClassUuid == ""
        assert defaultProcessorRefreshed.targetClassName == ""
        assert defaultProcessorRefreshed.targetClassId == 0
        assert defaultProcessorRefreshed.targetClassCode == 0
        assert defaultProcessorRefreshed.eventType == "processorLifeCycleEvent"
        assert defaultProcessorRefreshed.event == "processor refreshed"
        assert defaultProcessorRefreshed.eventCode == 0
        assert defaultProcessorRefreshed.eventLevel == 0
        assert defaultProcessorRefreshed.classType == "ProcessorRefreshed"
        assert defaultProcessorRefreshed.className == "ProcessorRefreshed"
        assert defaultProcessorRefreshed.isConform == True

        with self.assertRaises(ProcessorRefreshed):
            raise defaultProcessorRefreshed
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorRefreshed
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise defaultProcessorRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorRefreshed
        with self.assertRaises(ClassEvent):
            raise defaultProcessorRefreshed
        with self.assertRaises(Event):
            raise defaultProcessorRefreshed

        for attributeName, badValue in [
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
                ProcessorRefreshed(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorRefreshed.to_dict()
        createdProcessorRefreshed = ProcessorRefreshed.__init_from_dict__(validDict)
        assert isinstance(createdProcessorRefreshed, ProcessorRefreshed)
        assert createdProcessorRefreshed == self.processorRefreshed
        assert createdProcessorRefreshed.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorRefreshed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorRefreshed.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorRefreshed = ProcessorRefreshed.__init_from_json__(self.processorRefreshed.to_json())
        assert isinstance(createdProcessorRefreshed, ProcessorRefreshed)
        assert createdProcessorRefreshed == self.processorRefreshed

        with self.assertRaises(TypeError):
            ProcessorRefreshed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorRefreshed.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorRefreshed = ProcessorRefreshed.__init_from_bytes__(self.processorRefreshed.to_bytes())
        assert isinstance(createdProcessorRefreshed, ProcessorRefreshed)
        assert createdProcessorRefreshed == self.processorRefreshed

        with self.assertRaises(TypeError):
            ProcessorRefreshed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorRefreshed.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.processorRefreshed, attributeName, newValue)
            assert getattr(self.processorRefreshed, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorRefreshed, attributeName, badValue)
            assert getattr(self.processorRefreshed, attributeName) == newValue

            self.processorRefreshed.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorRefreshed, attributeName, newValue)
            self.processorRefreshed.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorRefreshed.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.processorRefreshed, attributeName)
            setattr(self.processorRefreshed, f"_{attributeName}", badValue)
            assert getattr(self.processorRefreshed, f"check_{attributeName}_conformity")() == False
            assert self.processorRefreshed.check_attributes_conformity() == False
            assert self.processorRefreshed.isConform == False
            assert str(self.processorRefreshed) == NOT_CONFORM_TEXT

            setattr(self.processorRefreshed, f"_{attributeName}", value)
            assert getattr(self.processorRefreshed, f"check_{attributeName}_conformity")() == True
            assert self.processorRefreshed.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorRefreshed.set_target_from_instance(source) == True
        assert self.processorRefreshed.targetId == 55
        assert self.processorRefreshed.targetClassUuid == source.uuid
        assert self.processorRefreshed.targetClassName == source.className
        assert self.processorRefreshed.targetClassId == 12
        assert self.processorRefreshed.targetClassCode == 0x120
        assert self.processorRefreshed.targetComponentName == source.componentName
        assert self.processorRefreshed.targetComponentType == source.componentType
        assert self.processorRefreshed.targetSystemId == source.systemId
        assert self.processorRefreshed.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorRefreshed.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorRefreshed.set_target_from_instance(badSource) == False
        assert self.processorRefreshed.targetId == 55

        source._componentName = 123
        assert self.processorRefreshed.set_target_from_instance(source) == False

        self.processorRefreshed.lock()
        assert self.processorRefreshed.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorRefreshed.set_target_from_component(source) == True
        assert self.processorRefreshed.targetId == 55
        assert self.processorRefreshed.targetClassUuid == source.uuid
        assert self.processorRefreshed.targetClassName == source.className
        assert self.processorRefreshed.targetClassId == 12
        assert self.processorRefreshed.targetClassCode == 0x120
        assert self.processorRefreshed.targetComponentName == source.componentName
        assert self.processorRefreshed.targetComponentType == source.componentType
        assert self.processorRefreshed.targetSystemId == source.systemId
        assert self.processorRefreshed.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorRefreshed.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorRefreshed.set_target_from_component(badSource) == False
        assert self.processorRefreshed.targetId == 55

        source._componentName = 123
        assert self.processorRefreshed.set_target_from_component(source) == False

        self.processorRefreshed.lock()
        assert self.processorRefreshed.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorRefreshed.update({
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
        assert self.processorRefreshed.targetProcessorCurrentFrequency == 4200.5
        assert self.processorRefreshed.targetProcessorUsagePercentage == 95.5
        assert self.processorRefreshed.targetComponentName == "new component"
        assert self.processorRefreshed.targetComponentType == "soundCard"
        assert self.processorRefreshed.targetSystemId == 8
        assert self.processorRefreshed.targetId == 43
        assert self.processorRefreshed.targetClassUuid == "new-target-uuid"
        assert self.processorRefreshed.targetClassName == "NewTarget"
        assert self.processorRefreshed.targetClassId == 11
        assert self.processorRefreshed.targetClassCode == 257
        assert self.processorRefreshed.description == "updated"

        assert self.processorRefreshed.update({"unknownKey": 1}) == False
        assert self.processorRefreshed.update("not_a_dict") == False
        assert self.processorRefreshed.update({"readOnly": True}) == True
        assert self.processorRefreshed.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorRefreshed.to_dict()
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
        assert data["checksum"] == self.processorRefreshed.checksum
        assert "checksum" not in self.processorRefreshed.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorRefreshed(readOnly=False)
        assert target.from_dict(self.processorRefreshed.to_dict()) == True
        assert target == self.processorRefreshed

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorRefreshed.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorRefreshed.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorRefreshed)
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
        assert self.processorRefreshed.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorRefreshed.uuid == "restored-uuid"
        assert self.processorRefreshed.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorRefreshed.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorRefreshed.checksum
        assert self.processorRefreshed.restore_identity({}) == False
        assert self.processorRefreshed.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorRefreshed.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorRefreshed.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorRefreshed.clone()
            assert clone.uuid != self.processorRefreshed.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorRefreshed.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorRefreshed = self.build_processorRefreshed(readOnly=True)
        assert lockedProcessorRefreshed.unlock() == True
        assert lockedProcessorRefreshed.instanceVersion == 2
        assert lockedProcessorRefreshed.unlock() == False
        assert lockedProcessorRefreshed.instanceVersion == 2
