"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorState import *

class Test_failedChangeProcessorState_u(unittest.TestCase):
    """
        testing class of the FailedChangeProcessorState

            attribute:
                failedChangeProcessorState: class to test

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

    def build_failedChangeProcessorState(self, readOnly: bool = False):
        return FailedChangeProcessorState(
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
            eventType="failedChangeProcessorState",
            event="failed change processor state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeProcessorState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeProcessorState",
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
            self.failedChangeProcessorState = self.build_failedChangeProcessorState()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeProcessorState, FailedChangeProcessorState)
        assert isinstance(self.failedChangeProcessorState, ProcessorStateError)
        assert isinstance(self.failedChangeProcessorState, ProcessorError)
        assert isinstance(self.failedChangeProcessorState, ProcessorEvent)
        assert isinstance(self.failedChangeProcessorState, FailedChangeSystemComponentState)
        assert isinstance(self.failedChangeProcessorState, SystemComponentStateError)
        assert isinstance(self.failedChangeProcessorState, SystemComponentError)
        assert isinstance(self.failedChangeProcessorState, SystemComponentEvent)
        assert isinstance(self.failedChangeProcessorState, ClassStateError)
        assert isinstance(self.failedChangeProcessorState, ClassStateEvent)
        assert isinstance(self.failedChangeProcessorState, ClassError)
        assert isinstance(self.failedChangeProcessorState, ClassEvent)
        assert isinstance(self.failedChangeProcessorState, Error)
        assert isinstance(self.failedChangeProcessorState, Event)
        assert isinstance(self.failedChangeProcessorState, MainClass)
        assert isinstance(self.failedChangeProcessorState, Exception)

        assert self.failedChangeProcessorState.id == 1
        assert self.failedChangeProcessorState.stateName == "readOnly"
        assert self.failedChangeProcessorState.oldState == "False"
        assert self.failedChangeProcessorState.newState == "True"
        assert self.failedChangeProcessorState.targetProcessorCurrentFrequency == 3600.0
        assert self.failedChangeProcessorState.targetProcessorUsagePercentage == 12.5
        assert self.failedChangeProcessorState.targetComponentName == "test component"
        assert self.failedChangeProcessorState.targetComponentType == "graphicCard"
        assert self.failedChangeProcessorState.targetSystemId == 7
        assert self.failedChangeProcessorState.targetId == 42
        assert self.failedChangeProcessorState.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeProcessorState.targetClassName == "TestTarget"
        assert self.failedChangeProcessorState.targetClassId == 10
        assert self.failedChangeProcessorState.targetClassCode == 256
        assert self.failedChangeProcessorState.eventType == "failedChangeProcessorState"
        assert self.failedChangeProcessorState.event == "failed change processor state"
        assert self.failedChangeProcessorState.classType == "FailedChangeProcessorState"
        assert self.failedChangeProcessorState.className == "FailedChangeProcessorState"
        assert self.failedChangeProcessorState.isConform == True

    def test_creation(self):
        defaultFailedChangeProcessorState = FailedChangeProcessorState()
        assert defaultFailedChangeProcessorState.id == 0
        assert defaultFailedChangeProcessorState.readOnly == True
        assert defaultFailedChangeProcessorState.stateName == ""
        assert defaultFailedChangeProcessorState.oldState == ""
        assert defaultFailedChangeProcessorState.newState == ""
        assert defaultFailedChangeProcessorState.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedChangeProcessorState.targetProcessorUsagePercentage == -1.0
        assert defaultFailedChangeProcessorState.targetComponentName == ""
        assert defaultFailedChangeProcessorState.targetComponentType == ""
        assert defaultFailedChangeProcessorState.targetSystemId == 0
        assert defaultFailedChangeProcessorState.targetId == 0
        assert defaultFailedChangeProcessorState.targetClassUuid == ""
        assert defaultFailedChangeProcessorState.targetClassName == ""
        assert defaultFailedChangeProcessorState.targetClassId == 0
        assert defaultFailedChangeProcessorState.targetClassCode == 0
        assert defaultFailedChangeProcessorState.eventType == "processorStateError"
        assert defaultFailedChangeProcessorState.event == "failed change processor state"
        assert defaultFailedChangeProcessorState.eventCode == 500
        assert defaultFailedChangeProcessorState.eventLevel == 2
        assert defaultFailedChangeProcessorState.classType == "FailedChangeProcessorState"
        assert defaultFailedChangeProcessorState.className == "FailedChangeProcessorState"
        assert defaultFailedChangeProcessorState.isConform == True

        with self.assertRaises(FailedChangeProcessorState):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ProcessorError):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ClassError):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(Error):
            raise defaultFailedChangeProcessorState
        with self.assertRaises(Event):
            raise defaultFailedChangeProcessorState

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
                FailedChangeProcessorState(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeProcessorState.to_dict()
        createdFailedChangeProcessorState = FailedChangeProcessorState.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeProcessorState, FailedChangeProcessorState)
        assert createdFailedChangeProcessorState == self.failedChangeProcessorState
        assert createdFailedChangeProcessorState.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeProcessorState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeProcessorState.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeProcessorState = FailedChangeProcessorState.__init_from_json__(self.failedChangeProcessorState.to_json())
        assert isinstance(createdFailedChangeProcessorState, FailedChangeProcessorState)
        assert createdFailedChangeProcessorState == self.failedChangeProcessorState

        with self.assertRaises(TypeError):
            FailedChangeProcessorState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeProcessorState.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeProcessorState = FailedChangeProcessorState.__init_from_bytes__(self.failedChangeProcessorState.to_bytes())
        assert isinstance(createdFailedChangeProcessorState, FailedChangeProcessorState)
        assert createdFailedChangeProcessorState == self.failedChangeProcessorState

        with self.assertRaises(TypeError):
            FailedChangeProcessorState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeProcessorState.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeProcessorState, attributeName, newValue)
            assert getattr(self.failedChangeProcessorState, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeProcessorState, attributeName, badValue)
            assert getattr(self.failedChangeProcessorState, attributeName) == newValue

            self.failedChangeProcessorState.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeProcessorState, attributeName, newValue)
            self.failedChangeProcessorState.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeProcessorState.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeProcessorState, attributeName)
            setattr(self.failedChangeProcessorState, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeProcessorState, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeProcessorState.check_attributes_conformity() == False
            assert self.failedChangeProcessorState.isConform == False
            assert str(self.failedChangeProcessorState) == NOT_CONFORM_TEXT

            setattr(self.failedChangeProcessorState, f"_{attributeName}", value)
            assert getattr(self.failedChangeProcessorState, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeProcessorState.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeProcessorState.set_target_from_instance(source) == True
        assert self.failedChangeProcessorState.targetId == 55
        assert self.failedChangeProcessorState.targetClassUuid == source.uuid
        assert self.failedChangeProcessorState.targetClassName == source.className
        assert self.failedChangeProcessorState.targetClassId == 12
        assert self.failedChangeProcessorState.targetClassCode == 0x120
        assert self.failedChangeProcessorState.targetComponentName == source.componentName
        assert self.failedChangeProcessorState.targetComponentType == source.componentType
        assert self.failedChangeProcessorState.targetSystemId == source.systemId
        assert self.failedChangeProcessorState.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedChangeProcessorState.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedChangeProcessorState.set_target_from_instance(badSource) == False
        assert self.failedChangeProcessorState.targetId == 55

        source._componentName = 123
        assert self.failedChangeProcessorState.set_target_from_instance(source) == False

        self.failedChangeProcessorState.lock()
        assert self.failedChangeProcessorState.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeProcessorState.set_target_from_component(source) == True
        assert self.failedChangeProcessorState.targetId == 55
        assert self.failedChangeProcessorState.targetClassUuid == source.uuid
        assert self.failedChangeProcessorState.targetClassName == source.className
        assert self.failedChangeProcessorState.targetClassId == 12
        assert self.failedChangeProcessorState.targetClassCode == 0x120
        assert self.failedChangeProcessorState.targetComponentName == source.componentName
        assert self.failedChangeProcessorState.targetComponentType == source.componentType
        assert self.failedChangeProcessorState.targetSystemId == source.systemId
        assert self.failedChangeProcessorState.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedChangeProcessorState.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedChangeProcessorState.set_target_from_component(badSource) == False
        assert self.failedChangeProcessorState.targetId == 55

        source._componentName = 123
        assert self.failedChangeProcessorState.set_target_from_component(source) == False

        self.failedChangeProcessorState.lock()
        assert self.failedChangeProcessorState.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeProcessorState.update({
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
        assert self.failedChangeProcessorState.stateName == "isActive"
        assert self.failedChangeProcessorState.oldState == "old"
        assert self.failedChangeProcessorState.newState == "new"
        assert self.failedChangeProcessorState.targetProcessorCurrentFrequency == 4200.5
        assert self.failedChangeProcessorState.targetProcessorUsagePercentage == 95.5
        assert self.failedChangeProcessorState.targetComponentName == "new component"
        assert self.failedChangeProcessorState.targetComponentType == "soundCard"
        assert self.failedChangeProcessorState.targetSystemId == 8
        assert self.failedChangeProcessorState.targetId == 43
        assert self.failedChangeProcessorState.targetClassUuid == "new-target-uuid"
        assert self.failedChangeProcessorState.targetClassName == "NewTarget"
        assert self.failedChangeProcessorState.targetClassId == 11
        assert self.failedChangeProcessorState.targetClassCode == 257
        assert self.failedChangeProcessorState.description == "updated"

        assert self.failedChangeProcessorState.update({"unknownKey": 1}) == False
        assert self.failedChangeProcessorState.update("not_a_dict") == False
        assert self.failedChangeProcessorState.update({"readOnly": True}) == True
        assert self.failedChangeProcessorState.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeProcessorState.to_dict()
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
        assert data["checksum"] == self.failedChangeProcessorState.checksum
        assert "checksum" not in self.failedChangeProcessorState.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeProcessorState(readOnly=False)
        assert target.from_dict(self.failedChangeProcessorState.to_dict()) == True
        assert target == self.failedChangeProcessorState

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeProcessorState.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeProcessorState.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeProcessorState)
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
        assert self.failedChangeProcessorState.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeProcessorState.uuid == "restored-uuid"
        assert self.failedChangeProcessorState.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeProcessorState.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeProcessorState.checksum
        assert self.failedChangeProcessorState.restore_identity({}) == False
        assert self.failedChangeProcessorState.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeProcessorState.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeProcessorState.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeProcessorState.clone()
            assert clone.uuid != self.failedChangeProcessorState.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeProcessorState.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeProcessorState = self.build_failedChangeProcessorState(readOnly=True)
        assert lockedFailedChangeProcessorState.unlock() == True
        assert lockedFailedChangeProcessorState.instanceVersion == 2
        assert lockedFailedChangeProcessorState.unlock() == False
        assert lockedFailedChangeProcessorState.instanceVersion == 2
