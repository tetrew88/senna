"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedLoadEvent import *

class Test_failedLoadEvent_u(unittest.TestCase):
    """
        testing class of the FailedLoadEvent

            attribute:
                failedLoadEvent: class to test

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
        self.failedLoadEvent = FailedLoadEvent(
            id=1,
            storageName="local_sqlite",
            storageAction="load",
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
            eventType="eventStorageError",
            event="failed load event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLoadEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLoadEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLoadEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLoadEvent, FailedLoadEvent)
        assert isinstance(self.failedLoadEvent, EventStorageError)
        assert isinstance(self.failedLoadEvent, ClassStorageError)
        assert isinstance(self.failedLoadEvent, ClassStorageEvent)
        assert isinstance(self.failedLoadEvent, ClassError)
        assert isinstance(self.failedLoadEvent, EventError)
        assert isinstance(self.failedLoadEvent, EventEvent)
        assert isinstance(self.failedLoadEvent, ClassEvent)
        assert isinstance(self.failedLoadEvent, Error)
        assert isinstance(self.failedLoadEvent, Event)
        assert isinstance(self.failedLoadEvent, MainClass)
        assert isinstance(self.failedLoadEvent, Exception)

        assert self.failedLoadEvent.id == 1
        assert self.failedLoadEvent.storageName == "local_sqlite"
        assert self.failedLoadEvent.storageAction == "load"
        assert self.failedLoadEvent.targetId == 42
        assert self.failedLoadEvent.eventType == "eventStorageError"
        assert self.failedLoadEvent.event == "failed load event"
        assert self.failedLoadEvent.eventCode == 500
        assert self.failedLoadEvent.classType == "FailedLoadEvent"
        assert self.failedLoadEvent.className == "FailedLoadEvent"
        assert self.failedLoadEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLoadEvent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "load"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStorageError"
        assert defaultErr.event == "failed load event"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLoadEvent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLoadEvent):
            raise defaultErr
        with self.assertRaises(EventStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FailedLoadEvent(storageName=123)
        with self.assertRaises(TypeError):
            FailedLoadEvent(storageAction=123)
        with self.assertRaises(TypeError):
            FailedLoadEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLoadEvent.to_dict()
        createdError = FailedLoadEvent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLoadEvent)
        assert isinstance(createdError, EventStorageError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "load"
        assert createdError.eventType == "eventStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadEvent.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLoadEvent.to_json()
        createdError = FailedLoadEvent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLoadEvent)
        assert isinstance(createdError, EventStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "eventStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadEvent.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLoadEvent.to_bytes()
        createdError = FailedLoadEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLoadEvent)
        assert isinstance(createdError, EventStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "eventStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadEvent.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLoadEvent.set_target_from_event, self.failedLoadEvent.set_target_from_instance):
            self.failedLoadEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedLoadEvent.targetId == 55
            assert self.failedLoadEvent.targetClassUuid == sourceEvent.uuid
            assert self.failedLoadEvent.targetClassName == "CustomEvent"
            assert self.failedLoadEvent.targetClassId == 12
            assert self.failedLoadEvent.targetClassCode == 0x120
            assert self.failedLoadEvent.targetEventId == 77
            assert self.failedLoadEvent.targetEventType == "customEvent"
            assert self.failedLoadEvent.targetEventName == "custom triggered"
            assert self.failedLoadEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedLoadEvent.targetId == 55
            assert self.failedLoadEvent.targetEventId == 77

        self.failedLoadEvent.lock()
        assert self.failedLoadEvent.set_target_from_event(sourceEvent) == False
        assert self.failedLoadEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedLoadEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedLoadEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedLoadEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedLoadEvent.targetEventId == 88
        assert self.failedLoadEvent.targetEventType == "updatedEvent"
        assert self.failedLoadEvent.targetEventName == "updated name"
        assert self.failedLoadEvent.targetEventCode == 204
        assert self.failedLoadEvent.targetId == 43
        assert self.failedLoadEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLoadEvent(
            storageName="_identity",
            storageAction="load_identity",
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
            eventType="eventStorageError_identity",
            event="failed load event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLoadEvent_identity",
            description="instance of failed load event error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLoadEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed load event error_identity",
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
                FailedLoadEvent.__init_from_dict__(instance.to_dict()),
                FailedLoadEvent.__init_from_json__(instance.to_json()),
                FailedLoadEvent.__init_from_bytes__(instance.to_bytes())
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
