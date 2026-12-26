"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemState import *

class Test_failedChangeOperatingSystemState_u(unittest.TestCase):
    """
        testing class of the FailedChangeOperatingSystemState

            attribute:
                failedChangeOperatingSystemState: class to test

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

    def build_failedChangeOperatingSystemState(self, readOnly: bool = False):
        return FailedChangeOperatingSystemState(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedChangeOperatingSystemState",
            event="failed change operating system state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeOperatingSystemState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeOperatingSystemState",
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
            self.failedChangeOperatingSystemState = self.build_failedChangeOperatingSystemState()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeOperatingSystemState, FailedChangeOperatingSystemState)
        assert isinstance(self.failedChangeOperatingSystemState, OperatingSystemStateError)
        assert isinstance(self.failedChangeOperatingSystemState, OperatingSystemError)
        assert isinstance(self.failedChangeOperatingSystemState, OperatingSystemEvent)
        assert isinstance(self.failedChangeOperatingSystemState, FailedChangeSystemComponentState)
        assert isinstance(self.failedChangeOperatingSystemState, SystemComponentStateError)
        assert isinstance(self.failedChangeOperatingSystemState, SystemComponentError)
        assert isinstance(self.failedChangeOperatingSystemState, SystemComponentEvent)
        assert isinstance(self.failedChangeOperatingSystemState, ClassStateError)
        assert isinstance(self.failedChangeOperatingSystemState, ClassStateEvent)
        assert isinstance(self.failedChangeOperatingSystemState, ClassError)
        assert isinstance(self.failedChangeOperatingSystemState, ClassEvent)
        assert isinstance(self.failedChangeOperatingSystemState, Error)
        assert isinstance(self.failedChangeOperatingSystemState, Event)
        assert isinstance(self.failedChangeOperatingSystemState, MainClass)
        assert isinstance(self.failedChangeOperatingSystemState, Exception)

        assert self.failedChangeOperatingSystemState.id == 1
        assert self.failedChangeOperatingSystemState.stateName == "readOnly"
        assert self.failedChangeOperatingSystemState.oldState == "False"
        assert self.failedChangeOperatingSystemState.newState == "True"
        assert self.failedChangeOperatingSystemState.targetOperatingSystemRelease == "11"
        assert self.failedChangeOperatingSystemState.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedChangeOperatingSystemState.targetComponentName == "test component"
        assert self.failedChangeOperatingSystemState.targetComponentType == "graphicCard"
        assert self.failedChangeOperatingSystemState.targetSystemId == 7
        assert self.failedChangeOperatingSystemState.targetId == 42
        assert self.failedChangeOperatingSystemState.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeOperatingSystemState.targetClassName == "TestTarget"
        assert self.failedChangeOperatingSystemState.targetClassId == 10
        assert self.failedChangeOperatingSystemState.targetClassCode == 256
        assert self.failedChangeOperatingSystemState.eventType == "failedChangeOperatingSystemState"
        assert self.failedChangeOperatingSystemState.event == "failed change operating system state"
        assert self.failedChangeOperatingSystemState.classType == "FailedChangeOperatingSystemState"
        assert self.failedChangeOperatingSystemState.className == "FailedChangeOperatingSystemState"
        assert self.failedChangeOperatingSystemState.isConform == True

    def test_creation(self):
        defaultFailedChangeOperatingSystemState = FailedChangeOperatingSystemState()
        assert defaultFailedChangeOperatingSystemState.id == 0
        assert defaultFailedChangeOperatingSystemState.readOnly == True
        assert defaultFailedChangeOperatingSystemState.stateName == ""
        assert defaultFailedChangeOperatingSystemState.oldState == ""
        assert defaultFailedChangeOperatingSystemState.newState == ""
        assert defaultFailedChangeOperatingSystemState.targetOperatingSystemRelease == ""
        assert defaultFailedChangeOperatingSystemState.targetOperatingSystemVersion == ""
        assert defaultFailedChangeOperatingSystemState.targetComponentName == ""
        assert defaultFailedChangeOperatingSystemState.targetComponentType == ""
        assert defaultFailedChangeOperatingSystemState.targetSystemId == 0
        assert defaultFailedChangeOperatingSystemState.targetId == 0
        assert defaultFailedChangeOperatingSystemState.targetClassUuid == ""
        assert defaultFailedChangeOperatingSystemState.targetClassName == ""
        assert defaultFailedChangeOperatingSystemState.targetClassId == 0
        assert defaultFailedChangeOperatingSystemState.targetClassCode == 0
        assert defaultFailedChangeOperatingSystemState.eventType == "operatingSystemStateError"
        assert defaultFailedChangeOperatingSystemState.event == "failed change operating system state"
        assert defaultFailedChangeOperatingSystemState.eventCode == 500
        assert defaultFailedChangeOperatingSystemState.eventLevel == 2
        assert defaultFailedChangeOperatingSystemState.classType == "FailedChangeOperatingSystemState"
        assert defaultFailedChangeOperatingSystemState.className == "FailedChangeOperatingSystemState"
        assert defaultFailedChangeOperatingSystemState.isConform == True

        with self.assertRaises(FailedChangeOperatingSystemState):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(ClassError):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(Error):
            raise defaultFailedChangeOperatingSystemState
        with self.assertRaises(Event):
            raise defaultFailedChangeOperatingSystemState

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                FailedChangeOperatingSystemState(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeOperatingSystemState.to_dict()
        createdFailedChangeOperatingSystemState = FailedChangeOperatingSystemState.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeOperatingSystemState, FailedChangeOperatingSystemState)
        assert createdFailedChangeOperatingSystemState == self.failedChangeOperatingSystemState
        assert createdFailedChangeOperatingSystemState.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeOperatingSystemState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeOperatingSystemState.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeOperatingSystemState = FailedChangeOperatingSystemState.__init_from_json__(self.failedChangeOperatingSystemState.to_json())
        assert isinstance(createdFailedChangeOperatingSystemState, FailedChangeOperatingSystemState)
        assert createdFailedChangeOperatingSystemState == self.failedChangeOperatingSystemState

        with self.assertRaises(TypeError):
            FailedChangeOperatingSystemState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeOperatingSystemState.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeOperatingSystemState = FailedChangeOperatingSystemState.__init_from_bytes__(self.failedChangeOperatingSystemState.to_bytes())
        assert isinstance(createdFailedChangeOperatingSystemState, FailedChangeOperatingSystemState)
        assert createdFailedChangeOperatingSystemState == self.failedChangeOperatingSystemState

        with self.assertRaises(TypeError):
            FailedChangeOperatingSystemState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeOperatingSystemState.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedChangeOperatingSystemState, attributeName, newValue)
            assert getattr(self.failedChangeOperatingSystemState, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeOperatingSystemState, attributeName, badValue)
            assert getattr(self.failedChangeOperatingSystemState, attributeName) == newValue

            self.failedChangeOperatingSystemState.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeOperatingSystemState, attributeName, newValue)
            self.failedChangeOperatingSystemState.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeOperatingSystemState.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedChangeOperatingSystemState, attributeName)
            setattr(self.failedChangeOperatingSystemState, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeOperatingSystemState, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeOperatingSystemState.check_attributes_conformity() == False
            assert self.failedChangeOperatingSystemState.isConform == False
            assert str(self.failedChangeOperatingSystemState) == NOT_CONFORM_TEXT

            setattr(self.failedChangeOperatingSystemState, f"_{attributeName}", value)
            assert getattr(self.failedChangeOperatingSystemState, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeOperatingSystemState.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeOperatingSystemState.set_target_from_instance(source) == True
        assert self.failedChangeOperatingSystemState.targetId == 55
        assert self.failedChangeOperatingSystemState.targetClassUuid == source.uuid
        assert self.failedChangeOperatingSystemState.targetClassName == source.className
        assert self.failedChangeOperatingSystemState.targetClassId == 12
        assert self.failedChangeOperatingSystemState.targetClassCode == 0x120
        assert self.failedChangeOperatingSystemState.targetComponentName == source.componentName
        assert self.failedChangeOperatingSystemState.targetComponentType == source.componentType
        assert self.failedChangeOperatingSystemState.targetSystemId == source.systemId
        assert self.failedChangeOperatingSystemState.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedChangeOperatingSystemState.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedChangeOperatingSystemState.set_target_from_instance(badSource) == False
        assert self.failedChangeOperatingSystemState.targetId == 55

        source._componentName = 123
        assert self.failedChangeOperatingSystemState.set_target_from_instance(source) == False

        self.failedChangeOperatingSystemState.lock()
        assert self.failedChangeOperatingSystemState.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeOperatingSystemState.set_target_from_component(source) == True
        assert self.failedChangeOperatingSystemState.targetId == 55
        assert self.failedChangeOperatingSystemState.targetClassUuid == source.uuid
        assert self.failedChangeOperatingSystemState.targetClassName == source.className
        assert self.failedChangeOperatingSystemState.targetClassId == 12
        assert self.failedChangeOperatingSystemState.targetClassCode == 0x120
        assert self.failedChangeOperatingSystemState.targetComponentName == source.componentName
        assert self.failedChangeOperatingSystemState.targetComponentType == source.componentType
        assert self.failedChangeOperatingSystemState.targetSystemId == source.systemId
        assert self.failedChangeOperatingSystemState.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedChangeOperatingSystemState.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedChangeOperatingSystemState.set_target_from_component(badSource) == False
        assert self.failedChangeOperatingSystemState.targetId == 55

        source._componentName = 123
        assert self.failedChangeOperatingSystemState.set_target_from_component(source) == False

        self.failedChangeOperatingSystemState.lock()
        assert self.failedChangeOperatingSystemState.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeOperatingSystemState.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.failedChangeOperatingSystemState.stateName == "isActive"
        assert self.failedChangeOperatingSystemState.oldState == "old"
        assert self.failedChangeOperatingSystemState.newState == "new"
        assert self.failedChangeOperatingSystemState.targetOperatingSystemRelease == "12"
        assert self.failedChangeOperatingSystemState.targetOperatingSystemVersion == "12.0.1"
        assert self.failedChangeOperatingSystemState.targetComponentName == "new component"
        assert self.failedChangeOperatingSystemState.targetComponentType == "soundCard"
        assert self.failedChangeOperatingSystemState.targetSystemId == 8
        assert self.failedChangeOperatingSystemState.targetId == 43
        assert self.failedChangeOperatingSystemState.targetClassUuid == "new-target-uuid"
        assert self.failedChangeOperatingSystemState.targetClassName == "NewTarget"
        assert self.failedChangeOperatingSystemState.targetClassId == 11
        assert self.failedChangeOperatingSystemState.targetClassCode == 257
        assert self.failedChangeOperatingSystemState.description == "updated"

        assert self.failedChangeOperatingSystemState.update({"unknownKey": 1}) == False
        assert self.failedChangeOperatingSystemState.update("not_a_dict") == False
        assert self.failedChangeOperatingSystemState.update({"readOnly": True}) == True
        assert self.failedChangeOperatingSystemState.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeOperatingSystemState.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedChangeOperatingSystemState.checksum
        assert "checksum" not in self.failedChangeOperatingSystemState.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeOperatingSystemState(readOnly=False)
        assert target.from_dict(self.failedChangeOperatingSystemState.to_dict()) == True
        assert target == self.failedChangeOperatingSystemState

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeOperatingSystemState.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeOperatingSystemState.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeOperatingSystemState)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.failedChangeOperatingSystemState.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeOperatingSystemState.uuid == "restored-uuid"
        assert self.failedChangeOperatingSystemState.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeOperatingSystemState.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeOperatingSystemState.checksum
        assert self.failedChangeOperatingSystemState.restore_identity({}) == False
        assert self.failedChangeOperatingSystemState.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeOperatingSystemState.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeOperatingSystemState.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeOperatingSystemState.clone()
            assert clone.uuid != self.failedChangeOperatingSystemState.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeOperatingSystemState.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeOperatingSystemState = self.build_failedChangeOperatingSystemState(readOnly=True)
        assert lockedFailedChangeOperatingSystemState.unlock() == True
        assert lockedFailedChangeOperatingSystemState.instanceVersion == 2
        assert lockedFailedChangeOperatingSystemState.unlock() == False
        assert lockedFailedChangeOperatingSystemState.instanceVersion == 2
