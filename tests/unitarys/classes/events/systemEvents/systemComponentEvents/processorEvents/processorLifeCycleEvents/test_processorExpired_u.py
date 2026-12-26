"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorExpired import *

class Test_processorExpired_u(unittest.TestCase):
    """
        testing class of the ProcessorExpired

            attribute:
                processorExpired: class to test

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

    def build_processorExpired(self, readOnly: bool = False):
        return ProcessorExpired(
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
            eventType="processorExpired",
            event="processor expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorExpired",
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
            self.processorExpired = self.build_processorExpired()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorExpired, ProcessorExpired)
        assert isinstance(self.processorExpired, ProcessorLifeCycleEvent)
        assert isinstance(self.processorExpired, ProcessorEvent)
        assert isinstance(self.processorExpired, SystemComponentExpired)
        assert isinstance(self.processorExpired, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorExpired, SystemComponentEvent)
        assert isinstance(self.processorExpired, ClassLifeCycleEvent)
        assert isinstance(self.processorExpired, ClassEvent)
        assert isinstance(self.processorExpired, Event)
        assert isinstance(self.processorExpired, MainClass)
        assert isinstance(self.processorExpired, Exception)

        assert self.processorExpired.id == 1
        assert self.processorExpired.targetProcessorCurrentFrequency == 3600.0
        assert self.processorExpired.targetProcessorUsagePercentage == 12.5
        assert self.processorExpired.targetComponentName == "test component"
        assert self.processorExpired.targetComponentType == "graphicCard"
        assert self.processorExpired.targetSystemId == 7
        assert self.processorExpired.targetId == 42
        assert self.processorExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.processorExpired.targetClassName == "TestTarget"
        assert self.processorExpired.targetClassId == 10
        assert self.processorExpired.targetClassCode == 256
        assert self.processorExpired.eventType == "processorExpired"
        assert self.processorExpired.event == "processor expired"
        assert self.processorExpired.classType == "ProcessorExpired"
        assert self.processorExpired.className == "ProcessorExpired"
        assert self.processorExpired.isConform == True

    def test_creation(self):
        defaultProcessorExpired = ProcessorExpired()
        assert defaultProcessorExpired.id == 0
        assert defaultProcessorExpired.readOnly == True
        assert defaultProcessorExpired.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorExpired.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorExpired.targetComponentName == ""
        assert defaultProcessorExpired.targetComponentType == ""
        assert defaultProcessorExpired.targetSystemId == 0
        assert defaultProcessorExpired.targetId == 0
        assert defaultProcessorExpired.targetClassUuid == ""
        assert defaultProcessorExpired.targetClassName == ""
        assert defaultProcessorExpired.targetClassId == 0
        assert defaultProcessorExpired.targetClassCode == 0
        assert defaultProcessorExpired.eventType == "processorLifeCycleEvent"
        assert defaultProcessorExpired.event == "processor expired"
        assert defaultProcessorExpired.eventCode == 0
        assert defaultProcessorExpired.eventLevel == 0
        assert defaultProcessorExpired.classType == "ProcessorExpired"
        assert defaultProcessorExpired.className == "ProcessorExpired"
        assert defaultProcessorExpired.isConform == True

        with self.assertRaises(ProcessorExpired):
            raise defaultProcessorExpired
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorExpired
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorExpired
        with self.assertRaises(SystemComponentExpired):
            raise defaultProcessorExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorExpired
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorExpired
        with self.assertRaises(ClassEvent):
            raise defaultProcessorExpired
        with self.assertRaises(Event):
            raise defaultProcessorExpired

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
                ProcessorExpired(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorExpired.to_dict()
        createdProcessorExpired = ProcessorExpired.__init_from_dict__(validDict)
        assert isinstance(createdProcessorExpired, ProcessorExpired)
        assert createdProcessorExpired == self.processorExpired
        assert createdProcessorExpired.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorExpired.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorExpired = ProcessorExpired.__init_from_json__(self.processorExpired.to_json())
        assert isinstance(createdProcessorExpired, ProcessorExpired)
        assert createdProcessorExpired == self.processorExpired

        with self.assertRaises(TypeError):
            ProcessorExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorExpired.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorExpired = ProcessorExpired.__init_from_bytes__(self.processorExpired.to_bytes())
        assert isinstance(createdProcessorExpired, ProcessorExpired)
        assert createdProcessorExpired == self.processorExpired

        with self.assertRaises(TypeError):
            ProcessorExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorExpired.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorExpired, attributeName, newValue)
            assert getattr(self.processorExpired, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorExpired, attributeName, badValue)
            assert getattr(self.processorExpired, attributeName) == newValue

            self.processorExpired.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorExpired, attributeName, newValue)
            self.processorExpired.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorExpired.check_attributes_conformity() == True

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
            value = getattr(self.processorExpired, attributeName)
            setattr(self.processorExpired, f"_{attributeName}", badValue)
            assert getattr(self.processorExpired, f"check_{attributeName}_conformity")() == False
            assert self.processorExpired.check_attributes_conformity() == False
            assert self.processorExpired.isConform == False
            assert str(self.processorExpired) == NOT_CONFORM_TEXT

            setattr(self.processorExpired, f"_{attributeName}", value)
            assert getattr(self.processorExpired, f"check_{attributeName}_conformity")() == True
            assert self.processorExpired.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorExpired.set_target_from_instance(source) == True
        assert self.processorExpired.targetId == 55
        assert self.processorExpired.targetClassUuid == source.uuid
        assert self.processorExpired.targetClassName == source.className
        assert self.processorExpired.targetClassId == 12
        assert self.processorExpired.targetClassCode == 0x120
        assert self.processorExpired.targetComponentName == source.componentName
        assert self.processorExpired.targetComponentType == source.componentType
        assert self.processorExpired.targetSystemId == source.systemId
        assert self.processorExpired.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExpired.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorExpired.set_target_from_instance(badSource) == False
        assert self.processorExpired.targetId == 55

        source._componentName = 123
        assert self.processorExpired.set_target_from_instance(source) == False

        self.processorExpired.lock()
        assert self.processorExpired.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorExpired.set_target_from_component(source) == True
        assert self.processorExpired.targetId == 55
        assert self.processorExpired.targetClassUuid == source.uuid
        assert self.processorExpired.targetClassName == source.className
        assert self.processorExpired.targetClassId == 12
        assert self.processorExpired.targetClassCode == 0x120
        assert self.processorExpired.targetComponentName == source.componentName
        assert self.processorExpired.targetComponentType == source.componentType
        assert self.processorExpired.targetSystemId == source.systemId
        assert self.processorExpired.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExpired.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorExpired.set_target_from_component(badSource) == False
        assert self.processorExpired.targetId == 55

        source._componentName = 123
        assert self.processorExpired.set_target_from_component(source) == False

        self.processorExpired.lock()
        assert self.processorExpired.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorExpired.update({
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
        assert self.processorExpired.targetProcessorCurrentFrequency == 4200.5
        assert self.processorExpired.targetProcessorUsagePercentage == 95.5
        assert self.processorExpired.targetComponentName == "new component"
        assert self.processorExpired.targetComponentType == "soundCard"
        assert self.processorExpired.targetSystemId == 8
        assert self.processorExpired.targetId == 43
        assert self.processorExpired.targetClassUuid == "new-target-uuid"
        assert self.processorExpired.targetClassName == "NewTarget"
        assert self.processorExpired.targetClassId == 11
        assert self.processorExpired.targetClassCode == 257
        assert self.processorExpired.description == "updated"

        assert self.processorExpired.update({"unknownKey": 1}) == False
        assert self.processorExpired.update("not_a_dict") == False
        assert self.processorExpired.update({"readOnly": True}) == True
        assert self.processorExpired.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorExpired.to_dict()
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
        assert data["checksum"] == self.processorExpired.checksum
        assert "checksum" not in self.processorExpired.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorExpired(readOnly=False)
        assert target.from_dict(self.processorExpired.to_dict()) == True
        assert target == self.processorExpired

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorExpired.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorExpired.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorExpired)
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
        assert self.processorExpired.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorExpired.uuid == "restored-uuid"
        assert self.processorExpired.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorExpired.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorExpired.checksum
        assert self.processorExpired.restore_identity({}) == False
        assert self.processorExpired.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorExpired.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorExpired.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorExpired.clone()
            assert clone.uuid != self.processorExpired.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorExpired.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorExpired = self.build_processorExpired(readOnly=True)
        assert lockedProcessorExpired.unlock() == True
        assert lockedProcessorExpired.instanceVersion == 2
        assert lockedProcessorExpired.unlock() == False
        assert lockedProcessorExpired.instanceVersion == 2
