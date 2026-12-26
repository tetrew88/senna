"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveResetted import *

class Test_processorTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the ProcessorTimeToLiveResetted

            attribute:
                processorTimeToLiveResetted: class to test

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

    def build_processorTimeToLiveResetted(self, readOnly: bool = False):
        return ProcessorTimeToLiveResetted(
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
            eventType="processorTimeToLiveResetted",
            event="processor time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTimeToLiveResetted",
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
            self.processorTimeToLiveResetted = self.build_processorTimeToLiveResetted()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTimeToLiveResetted, ProcessorTimeToLiveResetted)
        assert isinstance(self.processorTimeToLiveResetted, ProcessorTimeToLiveUpdated)
        assert isinstance(self.processorTimeToLiveResetted, ProcessorLifeCycleEvent)
        assert isinstance(self.processorTimeToLiveResetted, ProcessorEvent)
        assert isinstance(self.processorTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert isinstance(self.processorTimeToLiveResetted, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.processorTimeToLiveResetted, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorTimeToLiveResetted, SystemComponentEvent)
        assert isinstance(self.processorTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.processorTimeToLiveResetted, ClassEvent)
        assert isinstance(self.processorTimeToLiveResetted, Event)
        assert isinstance(self.processorTimeToLiveResetted, MainClass)
        assert isinstance(self.processorTimeToLiveResetted, Exception)

        assert self.processorTimeToLiveResetted.id == 1
        assert self.processorTimeToLiveResetted.oldTimeToLive == 10
        assert self.processorTimeToLiveResetted.newTimeToLive == 30
        assert self.processorTimeToLiveResetted.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTimeToLiveResetted.targetProcessorUsagePercentage == 12.5
        assert self.processorTimeToLiveResetted.targetComponentName == "test component"
        assert self.processorTimeToLiveResetted.targetComponentType == "graphicCard"
        assert self.processorTimeToLiveResetted.targetSystemId == 7
        assert self.processorTimeToLiveResetted.targetId == 42
        assert self.processorTimeToLiveResetted.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTimeToLiveResetted.targetClassName == "TestTarget"
        assert self.processorTimeToLiveResetted.targetClassId == 10
        assert self.processorTimeToLiveResetted.targetClassCode == 256
        assert self.processorTimeToLiveResetted.eventType == "processorTimeToLiveResetted"
        assert self.processorTimeToLiveResetted.event == "processor time to live resetted"
        assert self.processorTimeToLiveResetted.classType == "ProcessorTimeToLiveResetted"
        assert self.processorTimeToLiveResetted.className == "ProcessorTimeToLiveResetted"
        assert self.processorTimeToLiveResetted.isConform == True

    def test_creation(self):
        defaultProcessorTimeToLiveResetted = ProcessorTimeToLiveResetted()
        assert defaultProcessorTimeToLiveResetted.id == 0
        assert defaultProcessorTimeToLiveResetted.readOnly == True
        assert defaultProcessorTimeToLiveResetted.oldTimeToLive == 0
        assert defaultProcessorTimeToLiveResetted.newTimeToLive == 0
        assert defaultProcessorTimeToLiveResetted.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTimeToLiveResetted.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTimeToLiveResetted.targetComponentName == ""
        assert defaultProcessorTimeToLiveResetted.targetComponentType == ""
        assert defaultProcessorTimeToLiveResetted.targetSystemId == 0
        assert defaultProcessorTimeToLiveResetted.targetId == 0
        assert defaultProcessorTimeToLiveResetted.targetClassUuid == ""
        assert defaultProcessorTimeToLiveResetted.targetClassName == ""
        assert defaultProcessorTimeToLiveResetted.targetClassId == 0
        assert defaultProcessorTimeToLiveResetted.targetClassCode == 0
        assert defaultProcessorTimeToLiveResetted.eventType == "processorLifeCycleEvent"
        assert defaultProcessorTimeToLiveResetted.event == "processor time to live resetted"
        assert defaultProcessorTimeToLiveResetted.eventCode == 0
        assert defaultProcessorTimeToLiveResetted.eventLevel == 0
        assert defaultProcessorTimeToLiveResetted.classType == "ProcessorTimeToLiveResetted"
        assert defaultProcessorTimeToLiveResetted.className == "ProcessorTimeToLiveResetted"
        assert defaultProcessorTimeToLiveResetted.isConform == True

        with self.assertRaises(ProcessorTimeToLiveResetted):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(ProcessorTimeToLiveUpdated):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTimeToLiveResetted
        with self.assertRaises(Event):
            raise defaultProcessorTimeToLiveResetted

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
                ProcessorTimeToLiveResetted(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTimeToLiveResetted.to_dict()
        createdProcessorTimeToLiveResetted = ProcessorTimeToLiveResetted.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTimeToLiveResetted, ProcessorTimeToLiveResetted)
        assert createdProcessorTimeToLiveResetted == self.processorTimeToLiveResetted
        assert createdProcessorTimeToLiveResetted.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTimeToLiveResetted.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTimeToLiveResetted = ProcessorTimeToLiveResetted.__init_from_json__(self.processorTimeToLiveResetted.to_json())
        assert isinstance(createdProcessorTimeToLiveResetted, ProcessorTimeToLiveResetted)
        assert createdProcessorTimeToLiveResetted == self.processorTimeToLiveResetted

        with self.assertRaises(TypeError):
            ProcessorTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTimeToLiveResetted.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTimeToLiveResetted = ProcessorTimeToLiveResetted.__init_from_bytes__(self.processorTimeToLiveResetted.to_bytes())
        assert isinstance(createdProcessorTimeToLiveResetted, ProcessorTimeToLiveResetted)
        assert createdProcessorTimeToLiveResetted == self.processorTimeToLiveResetted

        with self.assertRaises(TypeError):
            ProcessorTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTimeToLiveResetted.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorTimeToLiveResetted, attributeName, newValue)
            assert getattr(self.processorTimeToLiveResetted, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTimeToLiveResetted, attributeName, badValue)
            assert getattr(self.processorTimeToLiveResetted, attributeName) == newValue

            self.processorTimeToLiveResetted.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTimeToLiveResetted, attributeName, newValue)
            self.processorTimeToLiveResetted.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTimeToLiveResetted.check_attributes_conformity() == True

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
            value = getattr(self.processorTimeToLiveResetted, attributeName)
            setattr(self.processorTimeToLiveResetted, f"_{attributeName}", badValue)
            assert getattr(self.processorTimeToLiveResetted, f"check_{attributeName}_conformity")() == False
            assert self.processorTimeToLiveResetted.check_attributes_conformity() == False
            assert self.processorTimeToLiveResetted.isConform == False
            assert str(self.processorTimeToLiveResetted) == NOT_CONFORM_TEXT

            setattr(self.processorTimeToLiveResetted, f"_{attributeName}", value)
            assert getattr(self.processorTimeToLiveResetted, f"check_{attributeName}_conformity")() == True
            assert self.processorTimeToLiveResetted.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.processorTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.processorTimeToLiveResetted.targetId == 55
        assert self.processorTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.processorTimeToLiveResetted.targetClassName == source.className
        assert self.processorTimeToLiveResetted.targetClassId == 12
        assert self.processorTimeToLiveResetted.targetClassCode == 0x120
        assert self.processorTimeToLiveResetted.targetComponentName == source.componentName
        assert self.processorTimeToLiveResetted.targetComponentType == source.componentType
        assert self.processorTimeToLiveResetted.targetSystemId == source.systemId
        assert self.processorTimeToLiveResetted.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTimeToLiveResetted.targetProcessorUsagePercentage == source.processorUsagePercentage
        assert self.processorTimeToLiveResetted.oldTimeToLive == 90
        assert self.processorTimeToLiveResetted.newTimeToLive == 90

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTimeToLiveResetted.set_target_from_instance(badSource) == False
        assert self.processorTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.processorTimeToLiveResetted.set_target_from_instance(source) == False

        self.processorTimeToLiveResetted.lock()
        assert self.processorTimeToLiveResetted.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.processorTimeToLiveResetted.set_target_from_component(source) == True
        assert self.processorTimeToLiveResetted.targetId == 55
        assert self.processorTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.processorTimeToLiveResetted.targetClassName == source.className
        assert self.processorTimeToLiveResetted.targetClassId == 12
        assert self.processorTimeToLiveResetted.targetClassCode == 0x120
        assert self.processorTimeToLiveResetted.targetComponentName == source.componentName
        assert self.processorTimeToLiveResetted.targetComponentType == source.componentType
        assert self.processorTimeToLiveResetted.targetSystemId == source.systemId
        assert self.processorTimeToLiveResetted.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTimeToLiveResetted.targetProcessorUsagePercentage == source.processorUsagePercentage
        assert self.processorTimeToLiveResetted.oldTimeToLive == 90
        assert self.processorTimeToLiveResetted.newTimeToLive == 90

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTimeToLiveResetted.set_target_from_component(badSource) == False
        assert self.processorTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.processorTimeToLiveResetted.set_target_from_component(source) == False

        self.processorTimeToLiveResetted.lock()
        assert self.processorTimeToLiveResetted.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTimeToLiveResetted.update({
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
        assert self.processorTimeToLiveResetted.oldTimeToLive == 20
        assert self.processorTimeToLiveResetted.newTimeToLive == 40
        assert self.processorTimeToLiveResetted.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTimeToLiveResetted.targetProcessorUsagePercentage == 95.5
        assert self.processorTimeToLiveResetted.targetComponentName == "new component"
        assert self.processorTimeToLiveResetted.targetComponentType == "soundCard"
        assert self.processorTimeToLiveResetted.targetSystemId == 8
        assert self.processorTimeToLiveResetted.targetId == 43
        assert self.processorTimeToLiveResetted.targetClassUuid == "new-target-uuid"
        assert self.processorTimeToLiveResetted.targetClassName == "NewTarget"
        assert self.processorTimeToLiveResetted.targetClassId == 11
        assert self.processorTimeToLiveResetted.targetClassCode == 257
        assert self.processorTimeToLiveResetted.description == "updated"

        assert self.processorTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.processorTimeToLiveResetted.update("not_a_dict") == False
        assert self.processorTimeToLiveResetted.update({"readOnly": True}) == True
        assert self.processorTimeToLiveResetted.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTimeToLiveResetted.to_dict()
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
        assert data["checksum"] == self.processorTimeToLiveResetted.checksum
        assert "checksum" not in self.processorTimeToLiveResetted.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTimeToLiveResetted(readOnly=False)
        assert target.from_dict(self.processorTimeToLiveResetted.to_dict()) == True
        assert target == self.processorTimeToLiveResetted

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTimeToLiveResetted.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTimeToLiveResetted.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTimeToLiveResetted)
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
        assert self.processorTimeToLiveResetted.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTimeToLiveResetted.uuid == "restored-uuid"
        assert self.processorTimeToLiveResetted.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTimeToLiveResetted.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTimeToLiveResetted.checksum
        assert self.processorTimeToLiveResetted.restore_identity({}) == False
        assert self.processorTimeToLiveResetted.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTimeToLiveResetted.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTimeToLiveResetted.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTimeToLiveResetted.clone()
            assert clone.uuid != self.processorTimeToLiveResetted.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTimeToLiveResetted.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTimeToLiveResetted = self.build_processorTimeToLiveResetted(readOnly=True)
        assert lockedProcessorTimeToLiveResetted.unlock() == True
        assert lockedProcessorTimeToLiveResetted.instanceVersion == 2
        assert lockedProcessorTimeToLiveResetted.unlock() == False
        assert lockedProcessorTimeToLiveResetted.instanceVersion == 2
