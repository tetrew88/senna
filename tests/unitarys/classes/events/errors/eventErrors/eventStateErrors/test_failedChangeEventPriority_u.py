"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventPriority import *

class Test_failedChangeEventPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeEventPriority

            attribute:
                failedChangeEventPriority: class to test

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
        self.failedChangeEventPriority = FailedChangeEventPriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="failed change event priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeEventPriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeEventPriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeEventPriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeEventPriority, FailedChangeEventPriority)
        assert isinstance(self.failedChangeEventPriority, EventStateError)
        assert isinstance(self.failedChangeEventPriority, ClassStateError)
        assert isinstance(self.failedChangeEventPriority, ClassStateEvent)
        assert isinstance(self.failedChangeEventPriority, ClassError)
        assert isinstance(self.failedChangeEventPriority, EventError)
        assert isinstance(self.failedChangeEventPriority, EventEvent)
        assert isinstance(self.failedChangeEventPriority, ClassEvent)
        assert isinstance(self.failedChangeEventPriority, Error)
        assert isinstance(self.failedChangeEventPriority, Event)
        assert isinstance(self.failedChangeEventPriority, MainClass)
        assert isinstance(self.failedChangeEventPriority, Exception)

        assert self.failedChangeEventPriority.id == 1
        assert self.failedChangeEventPriority.stateName == "priority"
        assert self.failedChangeEventPriority.oldState == "1"
        assert self.failedChangeEventPriority.newState == "3"
        assert self.failedChangeEventPriority.targetId == 42
        assert self.failedChangeEventPriority.eventType == "eventStateError"
        assert self.failedChangeEventPriority.event == "failed change event priority"
        assert self.failedChangeEventPriority.eventCode == 500
        assert self.failedChangeEventPriority.classType == "FailedChangeEventPriority"
        assert self.failedChangeEventPriority.className == "FailedChangeEventPriority"
        assert self.failedChangeEventPriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeEventPriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "failed change event priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeEventPriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeEventPriority):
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
            FailedChangeEventPriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeEventPriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeEventPriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeEventPriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeEventPriority.to_dict()
        createdError = FailedChangeEventPriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeEventPriority)
        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeEventPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeEventPriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeEventPriority.to_json()
        createdError = FailedChangeEventPriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeEventPriority)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeEventPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeEventPriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeEventPriority.to_bytes()
        createdError = FailedChangeEventPriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeEventPriority)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeEventPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeEventPriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeEventPriority.set_target_from_event, self.failedChangeEventPriority.set_target_from_instance):
            self.failedChangeEventPriority.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedChangeEventPriority.targetId == 55
            assert self.failedChangeEventPriority.targetClassUuid == sourceEvent.uuid
            assert self.failedChangeEventPriority.targetClassName == "CustomEvent"
            assert self.failedChangeEventPriority.targetClassId == 12
            assert self.failedChangeEventPriority.targetClassCode == 0x120
            assert self.failedChangeEventPriority.targetEventId == 77
            assert self.failedChangeEventPriority.targetEventType == "customEvent"
            assert self.failedChangeEventPriority.targetEventName == "custom triggered"
            assert self.failedChangeEventPriority.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedChangeEventPriority.targetId == 55
            assert self.failedChangeEventPriority.targetEventId == 77

        self.failedChangeEventPriority.lock()
        assert self.failedChangeEventPriority.set_target_from_event(sourceEvent) == False
        assert self.failedChangeEventPriority.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedChangeEventPriority.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedChangeEventPriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedChangeEventPriority.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedChangeEventPriority.targetEventId == 88
        assert self.failedChangeEventPriority.targetEventType == "updatedEvent"
        assert self.failedChangeEventPriority.targetEventName == "updated name"
        assert self.failedChangeEventPriority.targetEventCode == 204
        assert self.failedChangeEventPriority.targetId == 43
        assert self.failedChangeEventPriority.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeEventPriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="failed change event priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeEventPriority_identity",
            description="instance of failed change event priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeEventPriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change event priority error_identity",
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
                FailedChangeEventPriority.__init_from_dict__(instance.to_dict()),
                FailedChangeEventPriority.__init_from_json__(instance.to_json()),
                FailedChangeEventPriority.__init_from_bytes__(instance.to_bytes())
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
