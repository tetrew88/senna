"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLocked import *

class Test_processorLocked_u(unittest.TestCase):
    """
        testing class of the ProcessorLocked

            attribute:
                processorLocked: class to test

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

    def build_processorLocked(self, readOnly: bool = False):
        return ProcessorLocked(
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
            eventType="processorLocked",
            event="processor locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLocked",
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
            self.processorLocked = self.build_processorLocked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorLocked, ProcessorLocked)
        assert isinstance(self.processorLocked, ProcessorStateChanged)
        assert isinstance(self.processorLocked, ProcessorStateEvent)
        assert isinstance(self.processorLocked, ProcessorEvent)
        assert isinstance(self.processorLocked, SystemComponentLocked)
        assert isinstance(self.processorLocked, SystemComponentStateChanged)
        assert isinstance(self.processorLocked, SystemComponentStateEvent)
        assert isinstance(self.processorLocked, SystemComponentEvent)
        assert isinstance(self.processorLocked, ClassStateEvent)
        assert isinstance(self.processorLocked, ClassEvent)
        assert isinstance(self.processorLocked, Event)
        assert isinstance(self.processorLocked, MainClass)
        assert isinstance(self.processorLocked, Exception)

        assert self.processorLocked.id == 1
        assert self.processorLocked.stateName == "readOnly"
        assert self.processorLocked.oldState == "False"
        assert self.processorLocked.newState == "True"
        assert self.processorLocked.targetProcessorCurrentFrequency == 3600.0
        assert self.processorLocked.targetProcessorUsagePercentage == 12.5
        assert self.processorLocked.targetComponentName == "test component"
        assert self.processorLocked.targetComponentType == "graphicCard"
        assert self.processorLocked.targetSystemId == 7
        assert self.processorLocked.targetId == 42
        assert self.processorLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.processorLocked.targetClassName == "TestTarget"
        assert self.processorLocked.targetClassId == 10
        assert self.processorLocked.targetClassCode == 256
        assert self.processorLocked.eventType == "processorLocked"
        assert self.processorLocked.event == "processor locked"
        assert self.processorLocked.classType == "ProcessorLocked"
        assert self.processorLocked.className == "ProcessorLocked"
        assert self.processorLocked.isConform == True

    def test_creation(self):
        defaultProcessorLocked = ProcessorLocked()
        assert defaultProcessorLocked.id == 0
        assert defaultProcessorLocked.readOnly == True
        assert defaultProcessorLocked.stateName == "readOnly"
        assert defaultProcessorLocked.oldState == "False"
        assert defaultProcessorLocked.newState == "True"
        assert defaultProcessorLocked.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorLocked.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorLocked.targetComponentName == ""
        assert defaultProcessorLocked.targetComponentType == ""
        assert defaultProcessorLocked.targetSystemId == 0
        assert defaultProcessorLocked.targetId == 0
        assert defaultProcessorLocked.targetClassUuid == ""
        assert defaultProcessorLocked.targetClassName == ""
        assert defaultProcessorLocked.targetClassId == 0
        assert defaultProcessorLocked.targetClassCode == 0
        assert defaultProcessorLocked.eventType == "processorStateEvent"
        assert defaultProcessorLocked.event == "processor locked"
        assert defaultProcessorLocked.eventCode == 0
        assert defaultProcessorLocked.eventLevel == 0
        assert defaultProcessorLocked.classType == "ProcessorLocked"
        assert defaultProcessorLocked.className == "ProcessorLocked"
        assert defaultProcessorLocked.isConform == True

        with self.assertRaises(ProcessorLocked):
            raise defaultProcessorLocked
        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorLocked
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorLocked
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorLocked
        with self.assertRaises(SystemComponentLocked):
            raise defaultProcessorLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorLocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorLocked
        with self.assertRaises(ClassEvent):
            raise defaultProcessorLocked
        with self.assertRaises(Event):
            raise defaultProcessorLocked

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
                ProcessorLocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorLocked.to_dict()
        createdProcessorLocked = ProcessorLocked.__init_from_dict__(validDict)
        assert isinstance(createdProcessorLocked, ProcessorLocked)
        assert createdProcessorLocked == self.processorLocked
        assert createdProcessorLocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorLocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorLocked = ProcessorLocked.__init_from_json__(self.processorLocked.to_json())
        assert isinstance(createdProcessorLocked, ProcessorLocked)
        assert createdProcessorLocked == self.processorLocked

        with self.assertRaises(TypeError):
            ProcessorLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorLocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorLocked = ProcessorLocked.__init_from_bytes__(self.processorLocked.to_bytes())
        assert isinstance(createdProcessorLocked, ProcessorLocked)
        assert createdProcessorLocked == self.processorLocked

        with self.assertRaises(TypeError):
            ProcessorLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorLocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorLocked, attributeName, newValue)
            assert getattr(self.processorLocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorLocked, attributeName, badValue)
            assert getattr(self.processorLocked, attributeName) == newValue

            self.processorLocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorLocked, attributeName, newValue)
            self.processorLocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorLocked.check_attributes_conformity() == True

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
            value = getattr(self.processorLocked, attributeName)
            setattr(self.processorLocked, f"_{attributeName}", badValue)
            assert getattr(self.processorLocked, f"check_{attributeName}_conformity")() == False
            assert self.processorLocked.check_attributes_conformity() == False
            assert self.processorLocked.isConform == False
            assert str(self.processorLocked) == NOT_CONFORM_TEXT

            setattr(self.processorLocked, f"_{attributeName}", value)
            assert getattr(self.processorLocked, f"check_{attributeName}_conformity")() == True
            assert self.processorLocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorLocked.set_target_from_instance(source) == True
        assert self.processorLocked.targetId == 55
        assert self.processorLocked.targetClassUuid == source.uuid
        assert self.processorLocked.targetClassName == source.className
        assert self.processorLocked.targetClassId == 12
        assert self.processorLocked.targetClassCode == 0x120
        assert self.processorLocked.targetComponentName == source.componentName
        assert self.processorLocked.targetComponentType == source.componentType
        assert self.processorLocked.targetSystemId == source.systemId
        assert self.processorLocked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLocked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLocked.set_target_from_instance(badSource) == False
        assert self.processorLocked.targetId == 55

        source._componentName = 123
        assert self.processorLocked.set_target_from_instance(source) == False

        self.processorLocked.lock()
        assert self.processorLocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorLocked.set_target_from_component(source) == True
        assert self.processorLocked.targetId == 55
        assert self.processorLocked.targetClassUuid == source.uuid
        assert self.processorLocked.targetClassName == source.className
        assert self.processorLocked.targetClassId == 12
        assert self.processorLocked.targetClassCode == 0x120
        assert self.processorLocked.targetComponentName == source.componentName
        assert self.processorLocked.targetComponentType == source.componentType
        assert self.processorLocked.targetSystemId == source.systemId
        assert self.processorLocked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLocked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLocked.set_target_from_component(badSource) == False
        assert self.processorLocked.targetId == 55

        source._componentName = 123
        assert self.processorLocked.set_target_from_component(source) == False

        self.processorLocked.lock()
        assert self.processorLocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorLocked.update({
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
        assert self.processorLocked.stateName == "isActive"
        assert self.processorLocked.oldState == "old"
        assert self.processorLocked.newState == "new"
        assert self.processorLocked.targetProcessorCurrentFrequency == 4200.5
        assert self.processorLocked.targetProcessorUsagePercentage == 95.5
        assert self.processorLocked.targetComponentName == "new component"
        assert self.processorLocked.targetComponentType == "soundCard"
        assert self.processorLocked.targetSystemId == 8
        assert self.processorLocked.targetId == 43
        assert self.processorLocked.targetClassUuid == "new-target-uuid"
        assert self.processorLocked.targetClassName == "NewTarget"
        assert self.processorLocked.targetClassId == 11
        assert self.processorLocked.targetClassCode == 257
        assert self.processorLocked.description == "updated"

        assert self.processorLocked.update({"unknownKey": 1}) == False
        assert self.processorLocked.update("not_a_dict") == False
        assert self.processorLocked.update({"readOnly": True}) == True
        assert self.processorLocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorLocked.to_dict()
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
        assert data["checksum"] == self.processorLocked.checksum
        assert "checksum" not in self.processorLocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorLocked(readOnly=False)
        assert target.from_dict(self.processorLocked.to_dict()) == True
        assert target == self.processorLocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorLocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorLocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorLocked)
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
        assert self.processorLocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorLocked.uuid == "restored-uuid"
        assert self.processorLocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorLocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorLocked.checksum
        assert self.processorLocked.restore_identity({}) == False
        assert self.processorLocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorLocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorLocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorLocked.clone()
            assert clone.uuid != self.processorLocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorLocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorLocked = self.build_processorLocked(readOnly=True)
        assert lockedProcessorLocked.unlock() == True
        assert lockedProcessorLocked.instanceVersion == 2
        assert lockedProcessorLocked.unlock() == False
        assert lockedProcessorLocked.instanceVersion == 2
