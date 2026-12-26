"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedDeserializeEvent import *

class Test_failedDeserializeEvent_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeEvent

            attribute:
                failedDeserializeEvent: class to test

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
        self.failedDeserializeEvent = FailedDeserializeEvent(
            id=1,
            serializationFormat="json",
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
            eventType="eventSerializationError",
            event="failed deserialize event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeserializeEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeEvent, FailedDeserializeEvent)
        assert isinstance(self.failedDeserializeEvent, EventSerializationError)
        assert isinstance(self.failedDeserializeEvent, ClassSerializationError)
        assert isinstance(self.failedDeserializeEvent, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeEvent, ClassError)
        assert isinstance(self.failedDeserializeEvent, EventError)
        assert isinstance(self.failedDeserializeEvent, EventEvent)
        assert isinstance(self.failedDeserializeEvent, ClassEvent)
        assert isinstance(self.failedDeserializeEvent, Error)
        assert isinstance(self.failedDeserializeEvent, Event)
        assert isinstance(self.failedDeserializeEvent, MainClass)
        assert isinstance(self.failedDeserializeEvent, Exception)

        assert self.failedDeserializeEvent.id == 1
        assert self.failedDeserializeEvent.serializationFormat == "json"
        assert self.failedDeserializeEvent.targetId == 42
        assert self.failedDeserializeEvent.eventType == "eventSerializationError"
        assert self.failedDeserializeEvent.event == "failed deserialize event"
        assert self.failedDeserializeEvent.eventCode == 422
        assert self.failedDeserializeEvent.classType == "FailedDeserializeEvent"
        assert self.failedDeserializeEvent.className == "FailedDeserializeEvent"
        assert self.failedDeserializeEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeEvent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventSerializationError"
        assert defaultErr.event == "failed deserialize event"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeEvent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeEvent):
            raise defaultErr
        with self.assertRaises(EventSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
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
            FailedDeserializeEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeEvent(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeEvent.to_dict()
        createdError = FailedDeserializeEvent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeEvent)
        assert isinstance(createdError, EventSerializationError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "eventSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeEvent.to_json()
        createdError = FailedDeserializeEvent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeEvent)
        assert isinstance(createdError, EventSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "eventSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeEvent.to_bytes()
        createdError = FailedDeserializeEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeEvent)
        assert isinstance(createdError, EventSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "eventSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDeserializeEvent.set_target_from_event, self.failedDeserializeEvent.set_target_from_instance):
            self.failedDeserializeEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedDeserializeEvent.targetId == 55
            assert self.failedDeserializeEvent.targetClassUuid == sourceEvent.uuid
            assert self.failedDeserializeEvent.targetClassName == "CustomEvent"
            assert self.failedDeserializeEvent.targetClassId == 12
            assert self.failedDeserializeEvent.targetClassCode == 0x120
            assert self.failedDeserializeEvent.targetEventId == 77
            assert self.failedDeserializeEvent.targetEventType == "customEvent"
            assert self.failedDeserializeEvent.targetEventName == "custom triggered"
            assert self.failedDeserializeEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedDeserializeEvent.targetId == 55
            assert self.failedDeserializeEvent.targetEventId == 77

        self.failedDeserializeEvent.lock()
        assert self.failedDeserializeEvent.set_target_from_event(sourceEvent) == False
        assert self.failedDeserializeEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedDeserializeEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedDeserializeEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedDeserializeEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedDeserializeEvent.targetEventId == 88
        assert self.failedDeserializeEvent.targetEventType == "updatedEvent"
        assert self.failedDeserializeEvent.targetEventName == "updated name"
        assert self.failedDeserializeEvent.targetEventCode == 204
        assert self.failedDeserializeEvent.targetId == 43
        assert self.failedDeserializeEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeEvent(
            serializationFormat="json_identity",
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
            eventType="eventSerializationError_identity",
            event="failed deserialize event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeserializeEvent_identity",
            description="instance of failed deserialize event error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize event error_identity",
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
                FailedDeserializeEvent.__init_from_dict__(instance.to_dict()),
                FailedDeserializeEvent.__init_from_json__(instance.to_json()),
                FailedDeserializeEvent.__init_from_bytes__(instance.to_bytes())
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
