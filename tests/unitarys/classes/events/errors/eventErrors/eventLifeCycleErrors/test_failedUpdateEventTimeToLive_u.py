"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedUpdateEventTimeToLive import *

class Test_failedUpdateEventTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateEventTimeToLive

            attribute:
                failedUpdateEventTimeToLive: class to test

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
        self.failedUpdateEventTimeToLive = FailedUpdateEventTimeToLive(
            id=1,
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
            eventType="eventLifeCycleError",
            event="failed update event time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateEventTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateEventTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateEventTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateEventTimeToLive, FailedUpdateEventTimeToLive)
        assert isinstance(self.failedUpdateEventTimeToLive, EventLifeCycleError)
        assert isinstance(self.failedUpdateEventTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateEventTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateEventTimeToLive, ClassError)
        assert isinstance(self.failedUpdateEventTimeToLive, EventError)
        assert isinstance(self.failedUpdateEventTimeToLive, EventEvent)
        assert isinstance(self.failedUpdateEventTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateEventTimeToLive, Error)
        assert isinstance(self.failedUpdateEventTimeToLive, Event)
        assert isinstance(self.failedUpdateEventTimeToLive, MainClass)
        assert isinstance(self.failedUpdateEventTimeToLive, Exception)

        assert self.failedUpdateEventTimeToLive.id == 1
        assert self.failedUpdateEventTimeToLive.targetId == 42
        assert self.failedUpdateEventTimeToLive.eventType == "eventLifeCycleError"
        assert self.failedUpdateEventTimeToLive.event == "failed update event time to live"
        assert self.failedUpdateEventTimeToLive.eventCode == 500
        assert self.failedUpdateEventTimeToLive.classType == "FailedUpdateEventTimeToLive"
        assert self.failedUpdateEventTimeToLive.className == "FailedUpdateEventTimeToLive"
        assert self.failedUpdateEventTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateEventTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventLifeCycleError"
        assert defaultErr.event == "failed update event time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateEventTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateEventTimeToLive):
            raise defaultErr
        with self.assertRaises(EventLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedUpdateEventTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateEventTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateEventTimeToLive.to_dict()
        createdError = FailedUpdateEventTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateEventTimeToLive)
        assert isinstance(createdError, EventLifeCycleError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "eventLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateEventTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateEventTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateEventTimeToLive.to_json()
        createdError = FailedUpdateEventTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateEventTimeToLive)
        assert isinstance(createdError, EventLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "eventLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateEventTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateEventTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateEventTimeToLive.to_bytes()
        createdError = FailedUpdateEventTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateEventTimeToLive)
        assert isinstance(createdError, EventLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "eventLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateEventTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateEventTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateEventTimeToLive.set_target_from_event, self.failedUpdateEventTimeToLive.set_target_from_instance):
            self.failedUpdateEventTimeToLive.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedUpdateEventTimeToLive.targetId == 55
            assert self.failedUpdateEventTimeToLive.targetClassUuid == sourceEvent.uuid
            assert self.failedUpdateEventTimeToLive.targetClassName == "CustomEvent"
            assert self.failedUpdateEventTimeToLive.targetClassId == 12
            assert self.failedUpdateEventTimeToLive.targetClassCode == 0x120
            assert self.failedUpdateEventTimeToLive.targetEventId == 77
            assert self.failedUpdateEventTimeToLive.targetEventType == "customEvent"
            assert self.failedUpdateEventTimeToLive.targetEventName == "custom triggered"
            assert self.failedUpdateEventTimeToLive.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedUpdateEventTimeToLive.targetId == 55
            assert self.failedUpdateEventTimeToLive.targetEventId == 77

        self.failedUpdateEventTimeToLive.lock()
        assert self.failedUpdateEventTimeToLive.set_target_from_event(sourceEvent) == False
        assert self.failedUpdateEventTimeToLive.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedUpdateEventTimeToLive.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedUpdateEventTimeToLive(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedUpdateEventTimeToLive.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateEventTimeToLive.targetEventId == 88
        assert self.failedUpdateEventTimeToLive.targetEventType == "updatedEvent"
        assert self.failedUpdateEventTimeToLive.targetEventName == "updated name"
        assert self.failedUpdateEventTimeToLive.targetEventCode == 204
        assert self.failedUpdateEventTimeToLive.targetId == 43
        assert self.failedUpdateEventTimeToLive.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateEventTimeToLive(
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
            eventType="eventLifeCycleError_identity",
            event="failed update event time to live_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateEventTimeToLive_identity",
            description="instance of failed update event time to live error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateEventTimeToLive_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update event time to live error_identity",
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
                FailedUpdateEventTimeToLive.__init_from_dict__(instance.to_dict()),
                FailedUpdateEventTimeToLive.__init_from_json__(instance.to_json()),
                FailedUpdateEventTimeToLive.__init_from_bytes__(instance.to_bytes())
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
