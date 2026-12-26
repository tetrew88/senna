"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventState import *

class Test_failedChangeEventState_u(unittest.TestCase):
    """
        testing class of the FailedChangeEventState

            attribute:
                failedChangeEventState: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedChangeEventState = FailedChangeEventState(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetEvent",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="eventStateError",
            event="failed change event state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeEventState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeEventState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeEventStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeEventState, FailedChangeEventState)
        assert isinstance(self.failedChangeEventState, EventStateError)
        assert isinstance(self.failedChangeEventState, ClassStateError)
        assert isinstance(self.failedChangeEventState, ClassStateEvent)
        assert isinstance(self.failedChangeEventState, ClassError)
        assert isinstance(self.failedChangeEventState, EventError)
        assert isinstance(self.failedChangeEventState, EventEvent)
        assert isinstance(self.failedChangeEventState, ClassEvent)
        assert isinstance(self.failedChangeEventState, Error)
        assert isinstance(self.failedChangeEventState, Event)
        assert isinstance(self.failedChangeEventState, MainClass)
        assert isinstance(self.failedChangeEventState, Exception)

        assert self.failedChangeEventState.id == 1
        assert self.failedChangeEventState.stateName == "isActive"
        assert self.failedChangeEventState.oldState == "True"
        assert self.failedChangeEventState.newState == "False"
        assert self.failedChangeEventState.targetId == 42
        assert self.failedChangeEventState.eventType == "eventStateError"
        assert self.failedChangeEventState.event == "failed change event state"
        assert self.failedChangeEventState.eventCode == 500
        assert self.failedChangeEventState.classType == "FailedChangeEventState"
        assert self.failedChangeEventState.className == "FailedChangeEventState"
        assert self.failedChangeEventState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeEventState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "failed change event state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeEventState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeEventState):
            raise defaultErr
        with self.assertRaises(EventStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(EventEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeEventState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeEventState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeEventState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeEventState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeEventState.to_dict()
        createdError = FailedChangeEventState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeEventState)
        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeEventState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeEventState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeEventState.to_json()
        createdError = FailedChangeEventState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeEventState)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeEventState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeEventState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeEventState.to_bytes()
        createdError = FailedChangeEventState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeEventState)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeEventState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeEventState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """target event tests"""
    def test_set_target_from_event(self):
        sourceEvent = Event(
            id=55,
            className="CustomEvent",
            classId=12,
            classCode=0x120,
            eventId=77,
            eventType="customEvent",
            event="custom triggered",
            eventCode=202
        )

        for setTarget in (self.failedChangeEventState.set_target_from_event, self.failedChangeEventState.set_target_from_instance):
            self.failedChangeEventState.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedChangeEventState.targetId == 55
            assert self.failedChangeEventState.targetClassUuid == sourceEvent.uuid
            assert self.failedChangeEventState.targetClassName == "CustomEvent"
            assert self.failedChangeEventState.targetClassId == 12
            assert self.failedChangeEventState.targetClassCode == 0x120
            assert self.failedChangeEventState.targetEventId == 77
            assert self.failedChangeEventState.targetEventType == "customEvent"
            assert self.failedChangeEventState.targetEventName == "custom triggered"
            assert self.failedChangeEventState.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedChangeEventState.targetId == 55
            assert self.failedChangeEventState.targetEventId == 77

        self.failedChangeEventState.lock()
        assert self.failedChangeEventState.set_target_from_event(sourceEvent) == False
        assert self.failedChangeEventState.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedChangeEventState.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedChangeEventState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedChangeEventState.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedChangeEventState.targetEventId == 88
        assert self.failedChangeEventState.targetEventType == "updatedEvent"
        assert self.failedChangeEventState.targetEventName == "updated name"
        assert self.failedChangeEventState.targetEventCode == 204
        assert self.failedChangeEventState.targetId == 43
        assert self.failedChangeEventState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeEventState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetEventId=1,
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="eventStateError_identity",
            event="failed change event state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeEventState_identity",
            description="instance of failed change event state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeEventState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change event state error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                FailedChangeEventState.__init_from_dict__(instance.to_dict()),
                FailedChangeEventState.__init_from_json__(instance.to_json()),
                FailedChangeEventState.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
