"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventError import *

class Test_eventError_u(unittest.TestCase):
    """
        testing class of the EventError

            attribute:
                eventError: class to test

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
        self.eventError = EventError(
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
            eventType="eventError",
            event="event error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="EventError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventError, EventError)
        assert isinstance(self.eventError, EventEvent)
        assert isinstance(self.eventError, ClassError)
        assert isinstance(self.eventError, ClassEvent)
        assert isinstance(self.eventError, Error)
        assert isinstance(self.eventError, Event)
        assert isinstance(self.eventError, MainClass)
        assert isinstance(self.eventError, Exception)

        assert self.eventError.id == 1
        assert self.eventError.targetId == 42
        assert self.eventError.targetClassUuid == "test-target-uuid-1234"
        assert self.eventError.targetClassName == "TestTargetEvent"
        assert self.eventError.targetClassId == 10
        assert self.eventError.targetClassCode == 0x100
        assert self.eventError.eventId == 20
        assert self.eventError.eventType == "eventError"
        assert self.eventError.event == "event error"
        assert self.eventError.eventCode == 500
        assert self.eventError.eventLevel == 3
        assert self.eventError.classType == "EventError"
        assert self.eventError.className == "EventError"
        assert self.eventError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventError"
        assert defaultErr.event == "event error"
        assert defaultErr.classType == "EventError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(EventEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            EventError(targetId="bad_int")
        with self.assertRaises(TypeError):
            EventError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            EventError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventError.to_dict()
        createdError = EventError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventError)
        assert isinstance(createdError, EventEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "eventError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventError.to_json()
        createdError = EventError.__init_from_json__(validJson)

        assert isinstance(createdError, EventError)
        assert isinstance(createdError, EventEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.eventError.targetId
        assert createdError.eventType == "eventError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventError.to_bytes()
        createdError = EventError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventError)
        assert isinstance(createdError, EventEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.eventError.targetId
        assert createdError.eventType == "eventError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventError.set_target_from_event, self.eventError.set_target_from_instance):
            self.eventError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventError.targetId == 55
            assert self.eventError.targetClassUuid == sourceEvent.uuid
            assert self.eventError.targetClassName == "CustomEvent"
            assert self.eventError.targetClassId == 12
            assert self.eventError.targetClassCode == 0x120
            assert self.eventError.targetEventId == 77
            assert self.eventError.targetEventType == "customEvent"
            assert self.eventError.targetEventName == "custom triggered"
            assert self.eventError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventError.targetId == 55
            assert self.eventError.targetEventId == 77

        self.eventError.lock()
        assert self.eventError.set_target_from_event(sourceEvent) == False
        assert self.eventError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventError.targetEventId == 88
        assert self.eventError.targetEventType == "updatedEvent"
        assert self.eventError.targetEventName == "updated name"
        assert self.eventError.targetEventCode == 204
        assert self.eventError.targetId == 43
        assert self.eventError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventError(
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
            eventType="eventError_identity",
            event="event error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventError_identity",
            description="instance of event error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event error of the core_identity",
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
                EventError.__init_from_dict__(instance.to_dict()),
                EventError.__init_from_json__(instance.to_json()),
                EventError.__init_from_bytes__(instance.to_bytes())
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
