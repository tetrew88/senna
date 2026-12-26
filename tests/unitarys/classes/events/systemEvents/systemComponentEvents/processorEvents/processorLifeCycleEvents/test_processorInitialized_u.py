"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorInitialized import *

class Test_processorInitialized_u(unittest.TestCase):
    """
        testing class of the ProcessorInitialized

            attribute:
                processorInitialized: class to test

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

    def build_processorInitialized(self, readOnly: bool = False):
        return ProcessorInitialized(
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
            eventType="processorInitialized",
            event="processor initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorInitialized",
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
            self.processorInitialized = self.build_processorInitialized()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorInitialized, ProcessorInitialized)
        assert isinstance(self.processorInitialized, ProcessorLifeCycleEvent)
        assert isinstance(self.processorInitialized, ProcessorEvent)
        assert isinstance(self.processorInitialized, SystemComponentInitialized)
        assert isinstance(self.processorInitialized, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorInitialized, SystemComponentEvent)
        assert isinstance(self.processorInitialized, ClassLifeCycleEvent)
        assert isinstance(self.processorInitialized, ClassEvent)
        assert isinstance(self.processorInitialized, Event)
        assert isinstance(self.processorInitialized, MainClass)
        assert isinstance(self.processorInitialized, Exception)

        assert self.processorInitialized.id == 1
        assert self.processorInitialized.targetProcessorCurrentFrequency == 3600.0
        assert self.processorInitialized.targetProcessorUsagePercentage == 12.5
        assert self.processorInitialized.targetComponentName == "test component"
        assert self.processorInitialized.targetComponentType == "graphicCard"
        assert self.processorInitialized.targetSystemId == 7
        assert self.processorInitialized.targetId == 42
        assert self.processorInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.processorInitialized.targetClassName == "TestTarget"
        assert self.processorInitialized.targetClassId == 10
        assert self.processorInitialized.targetClassCode == 256
        assert self.processorInitialized.eventType == "processorInitialized"
        assert self.processorInitialized.event == "processor initialized"
        assert self.processorInitialized.classType == "ProcessorInitialized"
        assert self.processorInitialized.className == "ProcessorInitialized"
        assert self.processorInitialized.isConform == True

    def test_creation(self):
        defaultProcessorInitialized = ProcessorInitialized()
        assert defaultProcessorInitialized.id == 0
        assert defaultProcessorInitialized.readOnly == True
        assert defaultProcessorInitialized.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorInitialized.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorInitialized.targetComponentName == ""
        assert defaultProcessorInitialized.targetComponentType == ""
        assert defaultProcessorInitialized.targetSystemId == 0
        assert defaultProcessorInitialized.targetId == 0
        assert defaultProcessorInitialized.targetClassUuid == ""
        assert defaultProcessorInitialized.targetClassName == ""
        assert defaultProcessorInitialized.targetClassId == 0
        assert defaultProcessorInitialized.targetClassCode == 0
        assert defaultProcessorInitialized.eventType == "processorLifeCycleEvent"
        assert defaultProcessorInitialized.event == "processor initialized"
        assert defaultProcessorInitialized.eventCode == 0
        assert defaultProcessorInitialized.eventLevel == 0
        assert defaultProcessorInitialized.classType == "ProcessorInitialized"
        assert defaultProcessorInitialized.className == "ProcessorInitialized"
        assert defaultProcessorInitialized.isConform == True

        with self.assertRaises(ProcessorInitialized):
            raise defaultProcessorInitialized
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorInitialized
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise defaultProcessorInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorInitialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorInitialized
        with self.assertRaises(ClassEvent):
            raise defaultProcessorInitialized
        with self.assertRaises(Event):
            raise defaultProcessorInitialized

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
                ProcessorInitialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorInitialized.to_dict()
        createdProcessorInitialized = ProcessorInitialized.__init_from_dict__(validDict)
        assert isinstance(createdProcessorInitialized, ProcessorInitialized)
        assert createdProcessorInitialized == self.processorInitialized
        assert createdProcessorInitialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorInitialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorInitialized = ProcessorInitialized.__init_from_json__(self.processorInitialized.to_json())
        assert isinstance(createdProcessorInitialized, ProcessorInitialized)
        assert createdProcessorInitialized == self.processorInitialized

        with self.assertRaises(TypeError):
            ProcessorInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorInitialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorInitialized = ProcessorInitialized.__init_from_bytes__(self.processorInitialized.to_bytes())
        assert isinstance(createdProcessorInitialized, ProcessorInitialized)
        assert createdProcessorInitialized == self.processorInitialized

        with self.assertRaises(TypeError):
            ProcessorInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorInitialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorInitialized, attributeName, newValue)
            assert getattr(self.processorInitialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorInitialized, attributeName, badValue)
            assert getattr(self.processorInitialized, attributeName) == newValue

            self.processorInitialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorInitialized, attributeName, newValue)
            self.processorInitialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorInitialized.check_attributes_conformity() == True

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
            value = getattr(self.processorInitialized, attributeName)
            setattr(self.processorInitialized, f"_{attributeName}", badValue)
            assert getattr(self.processorInitialized, f"check_{attributeName}_conformity")() == False
            assert self.processorInitialized.check_attributes_conformity() == False
            assert self.processorInitialized.isConform == False
            assert str(self.processorInitialized) == NOT_CONFORM_TEXT

            setattr(self.processorInitialized, f"_{attributeName}", value)
            assert getattr(self.processorInitialized, f"check_{attributeName}_conformity")() == True
            assert self.processorInitialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorInitialized.set_target_from_instance(source) == True
        assert self.processorInitialized.targetId == 55
        assert self.processorInitialized.targetClassUuid == source.uuid
        assert self.processorInitialized.targetClassName == source.className
        assert self.processorInitialized.targetClassId == 12
        assert self.processorInitialized.targetClassCode == 0x120
        assert self.processorInitialized.targetComponentName == source.componentName
        assert self.processorInitialized.targetComponentType == source.componentType
        assert self.processorInitialized.targetSystemId == source.systemId
        assert self.processorInitialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorInitialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorInitialized.set_target_from_instance(badSource) == False
        assert self.processorInitialized.targetId == 55

        source._componentName = 123
        assert self.processorInitialized.set_target_from_instance(source) == False

        self.processorInitialized.lock()
        assert self.processorInitialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorInitialized.set_target_from_component(source) == True
        assert self.processorInitialized.targetId == 55
        assert self.processorInitialized.targetClassUuid == source.uuid
        assert self.processorInitialized.targetClassName == source.className
        assert self.processorInitialized.targetClassId == 12
        assert self.processorInitialized.targetClassCode == 0x120
        assert self.processorInitialized.targetComponentName == source.componentName
        assert self.processorInitialized.targetComponentType == source.componentType
        assert self.processorInitialized.targetSystemId == source.systemId
        assert self.processorInitialized.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorInitialized.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorInitialized.set_target_from_component(badSource) == False
        assert self.processorInitialized.targetId == 55

        source._componentName = 123
        assert self.processorInitialized.set_target_from_component(source) == False

        self.processorInitialized.lock()
        assert self.processorInitialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorInitialized.update({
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
        assert self.processorInitialized.targetProcessorCurrentFrequency == 4200.5
        assert self.processorInitialized.targetProcessorUsagePercentage == 95.5
        assert self.processorInitialized.targetComponentName == "new component"
        assert self.processorInitialized.targetComponentType == "soundCard"
        assert self.processorInitialized.targetSystemId == 8
        assert self.processorInitialized.targetId == 43
        assert self.processorInitialized.targetClassUuid == "new-target-uuid"
        assert self.processorInitialized.targetClassName == "NewTarget"
        assert self.processorInitialized.targetClassId == 11
        assert self.processorInitialized.targetClassCode == 257
        assert self.processorInitialized.description == "updated"

        assert self.processorInitialized.update({"unknownKey": 1}) == False
        assert self.processorInitialized.update("not_a_dict") == False
        assert self.processorInitialized.update({"readOnly": True}) == True
        assert self.processorInitialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorInitialized.to_dict()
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
        assert data["checksum"] == self.processorInitialized.checksum
        assert "checksum" not in self.processorInitialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorInitialized(readOnly=False)
        assert target.from_dict(self.processorInitialized.to_dict()) == True
        assert target == self.processorInitialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorInitialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorInitialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorInitialized)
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
        assert self.processorInitialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorInitialized.uuid == "restored-uuid"
        assert self.processorInitialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorInitialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorInitialized.checksum
        assert self.processorInitialized.restore_identity({}) == False
        assert self.processorInitialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorInitialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorInitialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorInitialized.clone()
            assert clone.uuid != self.processorInitialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorInitialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorInitialized = self.build_processorInitialized(readOnly=True)
        assert lockedProcessorInitialized.unlock() == True
        assert lockedProcessorInitialized.instanceVersion == 2
        assert lockedProcessorInitialized.unlock() == False
        assert lockedProcessorInitialized.instanceVersion == 2
