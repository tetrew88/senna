"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedActivateEvent import *

class Test_failedActivateEvent_u(unittest.TestCase):
    """
        testing class of the FailedActivateEvent

            attribute:
                failedActivateEvent: class to test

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
        self.failedActivateEvent = FailedActivateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            event="failed activate event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedActivateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedActivateEvent, FailedActivateEvent)
        assert isinstance(self.failedActivateEvent, EventStateError)
        assert isinstance(self.failedActivateEvent, ClassStateError)
        assert isinstance(self.failedActivateEvent, ClassStateEvent)
        assert isinstance(self.failedActivateEvent, ClassError)
        assert isinstance(self.failedActivateEvent, EventError)
        assert isinstance(self.failedActivateEvent, EventEvent)
        assert isinstance(self.failedActivateEvent, ClassEvent)
        assert isinstance(self.failedActivateEvent, Error)
        assert isinstance(self.failedActivateEvent, Event)
        assert isinstance(self.failedActivateEvent, MainClass)
        assert isinstance(self.failedActivateEvent, Exception)

        assert self.failedActivateEvent.id == 1
        assert self.failedActivateEvent.stateName == "isActive"
        assert self.failedActivateEvent.oldState == "False"
        assert self.failedActivateEvent.newState == "True"
        assert self.failedActivateEvent.targetId == 42
        assert self.failedActivateEvent.eventType == "eventStateError"
        assert self.failedActivateEvent.event == "failed activate event"
        assert self.failedActivateEvent.eventCode == 500
        assert self.failedActivateEvent.classType == "FailedActivateEvent"
        assert self.failedActivateEvent.className == "FailedActivateEvent"
        assert self.failedActivateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateEvent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "failed activate event"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateEvent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateEvent):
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
            FailedActivateEvent(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateEvent(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateEvent(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateEvent.to_dict()
        createdError = FailedActivateEvent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateEvent)
        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateEvent.to_json()
        createdError = FailedActivateEvent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateEvent)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateEvent.to_bytes()
        createdError = FailedActivateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateEvent)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedActivateEvent.set_target_from_event, self.failedActivateEvent.set_target_from_instance):
            self.failedActivateEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedActivateEvent.targetId == 55
            assert self.failedActivateEvent.targetClassUuid == sourceEvent.uuid
            assert self.failedActivateEvent.targetClassName == "CustomEvent"
            assert self.failedActivateEvent.targetClassId == 12
            assert self.failedActivateEvent.targetClassCode == 0x120
            assert self.failedActivateEvent.targetEventId == 77
            assert self.failedActivateEvent.targetEventType == "customEvent"
            assert self.failedActivateEvent.targetEventName == "custom triggered"
            assert self.failedActivateEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedActivateEvent.targetId == 55
            assert self.failedActivateEvent.targetEventId == 77

        self.failedActivateEvent.lock()
        assert self.failedActivateEvent.set_target_from_event(sourceEvent) == False
        assert self.failedActivateEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedActivateEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedActivateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedActivateEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedActivateEvent.targetEventId == 88
        assert self.failedActivateEvent.targetEventType == "updatedEvent"
        assert self.failedActivateEvent.targetEventName == "updated name"
        assert self.failedActivateEvent.targetEventCode == 204
        assert self.failedActivateEvent.targetId == 43
        assert self.failedActivateEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateEvent(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="failed activate event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedActivateEvent_identity",
            description="instance of failed activate event error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate event error_identity",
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
                FailedActivateEvent.__init_from_dict__(instance.to_dict()),
                FailedActivateEvent.__init_from_json__(instance.to_json()),
                FailedActivateEvent.__init_from_bytes__(instance.to_bytes())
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
