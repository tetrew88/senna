"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCloned import *

class Test_processorCloned_u(unittest.TestCase):
    """
        testing class of the ProcessorCloned

            attribute:
                processorCloned: class to test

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
                set_clone_from_instance
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorCloned(self, readOnly: bool = False):
        return ProcessorCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="processorCloned",
            event="processor cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorCloned",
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
            self.processorCloned = self.build_processorCloned()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorCloned, ProcessorCloned)
        assert isinstance(self.processorCloned, ProcessorLifeCycleEvent)
        assert isinstance(self.processorCloned, ProcessorEvent)
        assert isinstance(self.processorCloned, SystemComponentCloned)
        assert isinstance(self.processorCloned, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorCloned, SystemComponentEvent)
        assert isinstance(self.processorCloned, ClassLifeCycleEvent)
        assert isinstance(self.processorCloned, ClassEvent)
        assert isinstance(self.processorCloned, Event)
        assert isinstance(self.processorCloned, MainClass)
        assert isinstance(self.processorCloned, Exception)

        assert self.processorCloned.id == 1
        assert self.processorCloned.cloneId == 60
        assert self.processorCloned.cloneUuid == "test-clone-uuid"
        assert self.processorCloned.targetProcessorCurrentFrequency == 3600.0
        assert self.processorCloned.targetProcessorUsagePercentage == 12.5
        assert self.processorCloned.targetComponentName == "test component"
        assert self.processorCloned.targetComponentType == "graphicCard"
        assert self.processorCloned.targetSystemId == 7
        assert self.processorCloned.targetId == 42
        assert self.processorCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.processorCloned.targetClassName == "TestTarget"
        assert self.processorCloned.targetClassId == 10
        assert self.processorCloned.targetClassCode == 256
        assert self.processorCloned.eventType == "processorCloned"
        assert self.processorCloned.event == "processor cloned"
        assert self.processorCloned.classType == "ProcessorCloned"
        assert self.processorCloned.className == "ProcessorCloned"
        assert self.processorCloned.isConform == True

    def test_creation(self):
        defaultProcessorCloned = ProcessorCloned()
        assert defaultProcessorCloned.id == 0
        assert defaultProcessorCloned.readOnly == True
        assert defaultProcessorCloned.cloneId == 0
        assert defaultProcessorCloned.cloneUuid == ""
        assert defaultProcessorCloned.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorCloned.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorCloned.targetComponentName == ""
        assert defaultProcessorCloned.targetComponentType == ""
        assert defaultProcessorCloned.targetSystemId == 0
        assert defaultProcessorCloned.targetId == 0
        assert defaultProcessorCloned.targetClassUuid == ""
        assert defaultProcessorCloned.targetClassName == ""
        assert defaultProcessorCloned.targetClassId == 0
        assert defaultProcessorCloned.targetClassCode == 0
        assert defaultProcessorCloned.eventType == "processorLifeCycleEvent"
        assert defaultProcessorCloned.event == "processor cloned"
        assert defaultProcessorCloned.eventCode == 0
        assert defaultProcessorCloned.eventLevel == 0
        assert defaultProcessorCloned.classType == "ProcessorCloned"
        assert defaultProcessorCloned.className == "ProcessorCloned"
        assert defaultProcessorCloned.isConform == True

        with self.assertRaises(ProcessorCloned):
            raise defaultProcessorCloned
        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorCloned
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorCloned
        with self.assertRaises(SystemComponentCloned):
            raise defaultProcessorCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorCloned
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorCloned
        with self.assertRaises(ClassEvent):
            raise defaultProcessorCloned
        with self.assertRaises(Event):
            raise defaultProcessorCloned

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
                ProcessorCloned(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorCloned.to_dict()
        createdProcessorCloned = ProcessorCloned.__init_from_dict__(validDict)
        assert isinstance(createdProcessorCloned, ProcessorCloned)
        assert createdProcessorCloned == self.processorCloned
        assert createdProcessorCloned.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorCloned.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorCloned = ProcessorCloned.__init_from_json__(self.processorCloned.to_json())
        assert isinstance(createdProcessorCloned, ProcessorCloned)
        assert createdProcessorCloned == self.processorCloned

        with self.assertRaises(TypeError):
            ProcessorCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorCloned.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorCloned = ProcessorCloned.__init_from_bytes__(self.processorCloned.to_bytes())
        assert isinstance(createdProcessorCloned, ProcessorCloned)
        assert createdProcessorCloned == self.processorCloned

        with self.assertRaises(TypeError):
            ProcessorCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorCloned.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("cloneId", 61, "bad_int"),
            ("cloneUuid", "new-clone-uuid", 123),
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
            setattr(self.processorCloned, attributeName, newValue)
            assert getattr(self.processorCloned, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorCloned, attributeName, badValue)
            assert getattr(self.processorCloned, attributeName) == newValue

            self.processorCloned.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorCloned, attributeName, newValue)
            self.processorCloned.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorCloned.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
            value = getattr(self.processorCloned, attributeName)
            setattr(self.processorCloned, f"_{attributeName}", badValue)
            assert getattr(self.processorCloned, f"check_{attributeName}_conformity")() == False
            assert self.processorCloned.check_attributes_conformity() == False
            assert self.processorCloned.isConform == False
            assert str(self.processorCloned) == NOT_CONFORM_TEXT

            setattr(self.processorCloned, f"_{attributeName}", value)
            assert getattr(self.processorCloned, f"check_{attributeName}_conformity")() == True
            assert self.processorCloned.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorCloned.set_target_from_instance(source) == True
        assert self.processorCloned.targetId == 55
        assert self.processorCloned.targetClassUuid == source.uuid
        assert self.processorCloned.targetClassName == source.className
        assert self.processorCloned.targetClassId == 12
        assert self.processorCloned.targetClassCode == 0x120
        assert self.processorCloned.targetComponentName == source.componentName
        assert self.processorCloned.targetComponentType == source.componentType
        assert self.processorCloned.targetSystemId == source.systemId
        assert self.processorCloned.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorCloned.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorCloned.set_target_from_instance(badSource) == False
        assert self.processorCloned.targetId == 55

        source._componentName = 123
        assert self.processorCloned.set_target_from_instance(source) == False

        self.processorCloned.lock()
        assert self.processorCloned.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorCloned.set_target_from_component(source) == True
        assert self.processorCloned.targetId == 55
        assert self.processorCloned.targetClassUuid == source.uuid
        assert self.processorCloned.targetClassName == source.className
        assert self.processorCloned.targetClassId == 12
        assert self.processorCloned.targetClassCode == 0x120
        assert self.processorCloned.targetComponentName == source.componentName
        assert self.processorCloned.targetComponentType == source.componentType
        assert self.processorCloned.targetSystemId == source.systemId
        assert self.processorCloned.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorCloned.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorCloned.set_target_from_component(badSource) == False
        assert self.processorCloned.targetId == 55

        source._componentName = 123
        assert self.processorCloned.set_target_from_component(source) == False

        self.processorCloned.lock()
        assert self.processorCloned.set_target_from_component(self.build_source()) == False

    def test_set_clone_from_instance(self):
        source = self.build_source()
        assert self.processorCloned.set_clone_from_instance(source) == True
        assert self.processorCloned.cloneId == 55
        assert self.processorCloned.cloneUuid == source.uuid
        assert self.processorCloned.set_clone_from_instance(SystemComponent()) == False

        source._componentName = 123
        assert self.processorCloned.set_clone_from_instance(source) == False

        self.processorCloned.lock()
        assert self.processorCloned.set_clone_from_instance(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorCloned.update({
            "cloneId": 61,
            "cloneUuid": "new-clone-uuid",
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
        assert self.processorCloned.cloneId == 61
        assert self.processorCloned.cloneUuid == "new-clone-uuid"
        assert self.processorCloned.targetProcessorCurrentFrequency == 4200.5
        assert self.processorCloned.targetProcessorUsagePercentage == 95.5
        assert self.processorCloned.targetComponentName == "new component"
        assert self.processorCloned.targetComponentType == "soundCard"
        assert self.processorCloned.targetSystemId == 8
        assert self.processorCloned.targetId == 43
        assert self.processorCloned.targetClassUuid == "new-target-uuid"
        assert self.processorCloned.targetClassName == "NewTarget"
        assert self.processorCloned.targetClassId == 11
        assert self.processorCloned.targetClassCode == 257
        assert self.processorCloned.description == "updated"

        assert self.processorCloned.update({"unknownKey": 1}) == False
        assert self.processorCloned.update("not_a_dict") == False
        assert self.processorCloned.update({"readOnly": True}) == True
        assert self.processorCloned.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorCloned.to_dict()
        assert data["cloneId"] == 60
        assert data["cloneUuid"] == "test-clone-uuid"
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
        assert data["checksum"] == self.processorCloned.checksum
        assert "checksum" not in self.processorCloned.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorCloned(readOnly=False)
        assert target.from_dict(self.processorCloned.to_dict()) == True
        assert target == self.processorCloned

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorCloned.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorCloned.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorCloned)
        assert "cloneId: 60" in text
        assert "cloneUuid: test-clone-uuid" in text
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
        assert self.processorCloned.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorCloned.uuid == "restored-uuid"
        assert self.processorCloned.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorCloned.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorCloned.checksum
        assert self.processorCloned.restore_identity({}) == False
        assert self.processorCloned.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorCloned.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorCloned.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorCloned.clone()
            assert clone.uuid != self.processorCloned.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorCloned.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorCloned = self.build_processorCloned(readOnly=True)
        assert lockedProcessorCloned.unlock() == True
        assert lockedProcessorCloned.instanceVersion == 2
        assert lockedProcessorCloned.unlock() == False
        assert lockedProcessorCloned.instanceVersion == 2
