"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorUpdated import *

class Test_processorUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorUpdated

            attribute:
                processorUpdated: class to test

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

    def build_processorUpdated(self, readOnly: bool = False):
        return ProcessorUpdated(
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
            eventType="processorUpdated",
            event="processor updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUpdated",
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
            self.processorUpdated = self.build_processorUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorUpdated, ProcessorUpdated)
        assert isinstance(self.processorUpdated, ProcessorLifeCycleEvent)
        assert isinstance(self.processorUpdated, ProcessorEvent)
        assert isinstance(self.processorUpdated, SystemComponentUpdated)
        assert isinstance(self.processorUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorUpdated, SystemComponentEvent)
        assert isinstance(self.processorUpdated, ClassLifeCycleEvent)
        assert isinstance(self.processorUpdated, ClassEvent)
        assert isinstance(self.processorUpdated, Event)
        assert isinstance(self.processorUpdated, MainClass)
        assert isinstance(self.processorUpdated, Exception)

        assert self.processorUpdated.id == 1
        assert self.processorUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorUpdated.targetComponentName == "test component"
        assert self.processorUpdated.targetComponentType == "graphicCard"
        assert self.processorUpdated.targetSystemId == 7
        assert self.processorUpdated.targetId == 42
        assert self.processorUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorUpdated.targetClassName == "TestTarget"
        assert self.processorUpdated.targetClassId == 10
        assert self.processorUpdated.targetClassCode == 256
        assert self.processorUpdated.eventType == "processorUpdated"
        assert self.processorUpdated.event == "processor updated"
        assert self.processorUpdated.classType == "ProcessorUpdated"
        assert self.processorUpdated.className == "ProcessorUpdated"
        assert self.processorUpdated.isConform == True

    def test_creation(self):
        defaultProcessorUpdated = ProcessorUpdated()
        assert defaultProcessorUpdated.id == 0
        assert defaultProcessorUpdated.readOnly == True
        assert defaultProcessorUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorUpdated.targetComponentName == ""
        assert defaultProcessorUpdated.targetComponentType == ""
        assert defaultProcessorUpdated.targetSystemId == 0
        assert defaultProcessorUpdated.targetId == 0
        assert defaultProcessorUpdated.targetClassUuid == ""
        assert defaultProcessorUpdated.targetClassName == ""
        assert defaultProcessorUpdated.targetClassId == 0
        assert defaultProcessorUpdated.targetClassCode == 0
        assert defaultProcessorUpdated.eventType == "processorLifeCycleEvent"
        assert defaultProcessorUpdated.event == "processor updated"
        assert defaultProcessorUpdated.eventCode == 0
        assert defaultProcessorUpdated.eventLevel == 0
        assert defaultProcessorUpdated.classType == "ProcessorUpdated"
        assert defaultProcessorUpdated.className == "ProcessorUpdated"
        assert defaultProcessorUpdated.isConform == True

        with self.assertRaises(ProcessorUpdated):
            raise defaultProcessorUpdated
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise defaultProcessorUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorUpdated
        with self.assertRaises(Event):
            raise defaultProcessorUpdated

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
                ProcessorUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorUpdated.to_dict()
        createdProcessorUpdated = ProcessorUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorUpdated, ProcessorUpdated)
        assert createdProcessorUpdated == self.processorUpdated
        assert createdProcessorUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorUpdated = ProcessorUpdated.__init_from_json__(self.processorUpdated.to_json())
        assert isinstance(createdProcessorUpdated, ProcessorUpdated)
        assert createdProcessorUpdated == self.processorUpdated

        with self.assertRaises(TypeError):
            ProcessorUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorUpdated = ProcessorUpdated.__init_from_bytes__(self.processorUpdated.to_bytes())
        assert isinstance(createdProcessorUpdated, ProcessorUpdated)
        assert createdProcessorUpdated == self.processorUpdated

        with self.assertRaises(TypeError):
            ProcessorUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorUpdated, attributeName, newValue)
            assert getattr(self.processorUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorUpdated, attributeName, badValue)
            assert getattr(self.processorUpdated, attributeName) == newValue

            self.processorUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorUpdated, attributeName, newValue)
            self.processorUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorUpdated.check_attributes_conformity() == True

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
            value = getattr(self.processorUpdated, attributeName)
            setattr(self.processorUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorUpdated.check_attributes_conformity() == False
            assert self.processorUpdated.isConform == False
            assert str(self.processorUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorUpdated, f"_{attributeName}", value)
            assert getattr(self.processorUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorUpdated.set_target_from_instance(source) == True
        assert self.processorUpdated.targetId == 55
        assert self.processorUpdated.targetClassUuid == source.uuid
        assert self.processorUpdated.targetClassName == source.className
        assert self.processorUpdated.targetClassId == 12
        assert self.processorUpdated.targetClassCode == 0x120
        assert self.processorUpdated.targetComponentName == source.componentName
        assert self.processorUpdated.targetComponentType == source.componentType
        assert self.processorUpdated.targetSystemId == source.systemId
        assert self.processorUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorUpdated.set_target_from_instance(badSource) == False
        assert self.processorUpdated.targetId == 55

        source._componentName = 123
        assert self.processorUpdated.set_target_from_instance(source) == False

        self.processorUpdated.lock()
        assert self.processorUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorUpdated.set_target_from_component(source) == True
        assert self.processorUpdated.targetId == 55
        assert self.processorUpdated.targetClassUuid == source.uuid
        assert self.processorUpdated.targetClassName == source.className
        assert self.processorUpdated.targetClassId == 12
        assert self.processorUpdated.targetClassCode == 0x120
        assert self.processorUpdated.targetComponentName == source.componentName
        assert self.processorUpdated.targetComponentType == source.componentType
        assert self.processorUpdated.targetSystemId == source.systemId
        assert self.processorUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorUpdated.set_target_from_component(badSource) == False
        assert self.processorUpdated.targetId == 55

        source._componentName = 123
        assert self.processorUpdated.set_target_from_component(source) == False

        self.processorUpdated.lock()
        assert self.processorUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorUpdated.update({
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
        assert self.processorUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorUpdated.targetComponentName == "new component"
        assert self.processorUpdated.targetComponentType == "soundCard"
        assert self.processorUpdated.targetSystemId == 8
        assert self.processorUpdated.targetId == 43
        assert self.processorUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorUpdated.targetClassName == "NewTarget"
        assert self.processorUpdated.targetClassId == 11
        assert self.processorUpdated.targetClassCode == 257
        assert self.processorUpdated.description == "updated"

        assert self.processorUpdated.update({"unknownKey": 1}) == False
        assert self.processorUpdated.update("not_a_dict") == False
        assert self.processorUpdated.update({"readOnly": True}) == True
        assert self.processorUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorUpdated.to_dict()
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
        assert data["checksum"] == self.processorUpdated.checksum
        assert "checksum" not in self.processorUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorUpdated(readOnly=False)
        assert target.from_dict(self.processorUpdated.to_dict()) == True
        assert target == self.processorUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorUpdated)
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
        assert self.processorUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorUpdated.uuid == "restored-uuid"
        assert self.processorUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorUpdated.checksum
        assert self.processorUpdated.restore_identity({}) == False
        assert self.processorUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorUpdated.clone()
            assert clone.uuid != self.processorUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorUpdated = self.build_processorUpdated(readOnly=True)
        assert lockedProcessorUpdated.unlock() == True
        assert lockedProcessorUpdated.instanceVersion == 2
        assert lockedProcessorUpdated.unlock() == False
        assert lockedProcessorUpdated.instanceVersion == 2
