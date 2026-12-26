"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorUnlocked import *

class Test_processorUnlocked_u(unittest.TestCase):
    """
        testing class of the ProcessorUnlocked

            attribute:
                processorUnlocked: class to test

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

    def build_processorUnlocked(self, readOnly: bool = False):
        return ProcessorUnlocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="processorUnlocked",
            event="processor unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUnlocked",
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
            self.processorUnlocked = self.build_processorUnlocked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorUnlocked, ProcessorUnlocked)
        assert isinstance(self.processorUnlocked, ProcessorStateChanged)
        assert isinstance(self.processorUnlocked, ProcessorStateEvent)
        assert isinstance(self.processorUnlocked, ProcessorEvent)
        assert isinstance(self.processorUnlocked, SystemComponentUnlocked)
        assert isinstance(self.processorUnlocked, SystemComponentStateChanged)
        assert isinstance(self.processorUnlocked, SystemComponentStateEvent)
        assert isinstance(self.processorUnlocked, SystemComponentEvent)
        assert isinstance(self.processorUnlocked, ClassStateEvent)
        assert isinstance(self.processorUnlocked, ClassEvent)
        assert isinstance(self.processorUnlocked, Event)
        assert isinstance(self.processorUnlocked, MainClass)
        assert isinstance(self.processorUnlocked, Exception)

        assert self.processorUnlocked.id == 1
        assert self.processorUnlocked.stateName == "readOnly"
        assert self.processorUnlocked.oldState == "False"
        assert self.processorUnlocked.newState == "True"
        assert self.processorUnlocked.targetProcessorCurrentFrequency == 3600.0
        assert self.processorUnlocked.targetProcessorUsagePercentage == 12.5
        assert self.processorUnlocked.targetComponentName == "test component"
        assert self.processorUnlocked.targetComponentType == "graphicCard"
        assert self.processorUnlocked.targetSystemId == 7
        assert self.processorUnlocked.targetId == 42
        assert self.processorUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.processorUnlocked.targetClassName == "TestTarget"
        assert self.processorUnlocked.targetClassId == 10
        assert self.processorUnlocked.targetClassCode == 256
        assert self.processorUnlocked.eventType == "processorUnlocked"
        assert self.processorUnlocked.event == "processor unlocked"
        assert self.processorUnlocked.classType == "ProcessorUnlocked"
        assert self.processorUnlocked.className == "ProcessorUnlocked"
        assert self.processorUnlocked.isConform == True

    def test_creation(self):
        defaultProcessorUnlocked = ProcessorUnlocked()
        assert defaultProcessorUnlocked.id == 0
        assert defaultProcessorUnlocked.readOnly == True
        assert defaultProcessorUnlocked.stateName == "readOnly"
        assert defaultProcessorUnlocked.oldState == "True"
        assert defaultProcessorUnlocked.newState == "False"
        assert defaultProcessorUnlocked.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorUnlocked.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorUnlocked.targetComponentName == ""
        assert defaultProcessorUnlocked.targetComponentType == ""
        assert defaultProcessorUnlocked.targetSystemId == 0
        assert defaultProcessorUnlocked.targetId == 0
        assert defaultProcessorUnlocked.targetClassUuid == ""
        assert defaultProcessorUnlocked.targetClassName == ""
        assert defaultProcessorUnlocked.targetClassId == 0
        assert defaultProcessorUnlocked.targetClassCode == 0
        assert defaultProcessorUnlocked.eventType == "processorStateEvent"
        assert defaultProcessorUnlocked.event == "processor unlocked"
        assert defaultProcessorUnlocked.eventCode == 0
        assert defaultProcessorUnlocked.eventLevel == 0
        assert defaultProcessorUnlocked.classType == "ProcessorUnlocked"
        assert defaultProcessorUnlocked.className == "ProcessorUnlocked"
        assert defaultProcessorUnlocked.isConform == True

        with self.assertRaises(ProcessorUnlocked):
            raise defaultProcessorUnlocked
        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorUnlocked
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorUnlocked
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise defaultProcessorUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultProcessorUnlocked
        with self.assertRaises(Event):
            raise defaultProcessorUnlocked

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                ProcessorUnlocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorUnlocked.to_dict()
        createdProcessorUnlocked = ProcessorUnlocked.__init_from_dict__(validDict)
        assert isinstance(createdProcessorUnlocked, ProcessorUnlocked)
        assert createdProcessorUnlocked == self.processorUnlocked
        assert createdProcessorUnlocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorUnlocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorUnlocked = ProcessorUnlocked.__init_from_json__(self.processorUnlocked.to_json())
        assert isinstance(createdProcessorUnlocked, ProcessorUnlocked)
        assert createdProcessorUnlocked == self.processorUnlocked

        with self.assertRaises(TypeError):
            ProcessorUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorUnlocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorUnlocked = ProcessorUnlocked.__init_from_bytes__(self.processorUnlocked.to_bytes())
        assert isinstance(createdProcessorUnlocked, ProcessorUnlocked)
        assert createdProcessorUnlocked == self.processorUnlocked

        with self.assertRaises(TypeError):
            ProcessorUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorUnlocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.processorUnlocked, attributeName, newValue)
            assert getattr(self.processorUnlocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorUnlocked, attributeName, badValue)
            assert getattr(self.processorUnlocked, attributeName) == newValue

            self.processorUnlocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorUnlocked, attributeName, newValue)
            self.processorUnlocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorUnlocked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.processorUnlocked, attributeName)
            setattr(self.processorUnlocked, f"_{attributeName}", badValue)
            assert getattr(self.processorUnlocked, f"check_{attributeName}_conformity")() == False
            assert self.processorUnlocked.check_attributes_conformity() == False
            assert self.processorUnlocked.isConform == False
            assert str(self.processorUnlocked) == NOT_CONFORM_TEXT

            setattr(self.processorUnlocked, f"_{attributeName}", value)
            assert getattr(self.processorUnlocked, f"check_{attributeName}_conformity")() == True
            assert self.processorUnlocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorUnlocked.set_target_from_instance(source) == True
        assert self.processorUnlocked.targetId == 55
        assert self.processorUnlocked.targetClassUuid == source.uuid
        assert self.processorUnlocked.targetClassName == source.className
        assert self.processorUnlocked.targetClassId == 12
        assert self.processorUnlocked.targetClassCode == 0x120
        assert self.processorUnlocked.targetComponentName == source.componentName
        assert self.processorUnlocked.targetComponentType == source.componentType
        assert self.processorUnlocked.targetSystemId == source.systemId
        assert self.processorUnlocked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnlocked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorUnlocked.set_target_from_instance(badSource) == False
        assert self.processorUnlocked.targetId == 55

        source._componentName = 123
        assert self.processorUnlocked.set_target_from_instance(source) == False

        self.processorUnlocked.lock()
        assert self.processorUnlocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorUnlocked.set_target_from_component(source) == True
        assert self.processorUnlocked.targetId == 55
        assert self.processorUnlocked.targetClassUuid == source.uuid
        assert self.processorUnlocked.targetClassName == source.className
        assert self.processorUnlocked.targetClassId == 12
        assert self.processorUnlocked.targetClassCode == 0x120
        assert self.processorUnlocked.targetComponentName == source.componentName
        assert self.processorUnlocked.targetComponentType == source.componentType
        assert self.processorUnlocked.targetSystemId == source.systemId
        assert self.processorUnlocked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnlocked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorUnlocked.set_target_from_component(badSource) == False
        assert self.processorUnlocked.targetId == 55

        source._componentName = 123
        assert self.processorUnlocked.set_target_from_component(source) == False

        self.processorUnlocked.lock()
        assert self.processorUnlocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorUnlocked.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.processorUnlocked.stateName == "isActive"
        assert self.processorUnlocked.oldState == "old"
        assert self.processorUnlocked.newState == "new"
        assert self.processorUnlocked.targetProcessorCurrentFrequency == 4200.5
        assert self.processorUnlocked.targetProcessorUsagePercentage == 95.5
        assert self.processorUnlocked.targetComponentName == "new component"
        assert self.processorUnlocked.targetComponentType == "soundCard"
        assert self.processorUnlocked.targetSystemId == 8
        assert self.processorUnlocked.targetId == 43
        assert self.processorUnlocked.targetClassUuid == "new-target-uuid"
        assert self.processorUnlocked.targetClassName == "NewTarget"
        assert self.processorUnlocked.targetClassId == 11
        assert self.processorUnlocked.targetClassCode == 257
        assert self.processorUnlocked.description == "updated"

        assert self.processorUnlocked.update({"unknownKey": 1}) == False
        assert self.processorUnlocked.update("not_a_dict") == False
        assert self.processorUnlocked.update({"readOnly": True}) == True
        assert self.processorUnlocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorUnlocked.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.processorUnlocked.checksum
        assert "checksum" not in self.processorUnlocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorUnlocked(readOnly=False)
        assert target.from_dict(self.processorUnlocked.to_dict()) == True
        assert target == self.processorUnlocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorUnlocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorUnlocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorUnlocked)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.processorUnlocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorUnlocked.uuid == "restored-uuid"
        assert self.processorUnlocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorUnlocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorUnlocked.checksum
        assert self.processorUnlocked.restore_identity({}) == False
        assert self.processorUnlocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorUnlocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorUnlocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorUnlocked.clone()
            assert clone.uuid != self.processorUnlocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorUnlocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorUnlocked = self.build_processorUnlocked(readOnly=True)
        assert lockedProcessorUnlocked.unlock() == True
        assert lockedProcessorUnlocked.instanceVersion == 2
        assert lockedProcessorUnlocked.unlock() == False
        assert lockedProcessorUnlocked.instanceVersion == 2
