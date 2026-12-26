"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessDenied import *

class Test_eventAccessDenied_u(unittest.TestCase):
    """
        testing class of the EventAccessDenied

            attribute:
                eventAccessDenied: class to test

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
        self.eventAccessDenied = EventAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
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
            eventType="eventAccessError",
            event="event access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="EventAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventAccessDenied, EventAccessDenied)
        assert isinstance(self.eventAccessDenied, EventAccessError)
        assert isinstance(self.eventAccessDenied, ClassAccessError)
        assert isinstance(self.eventAccessDenied, ClassAccessEvent)
        assert isinstance(self.eventAccessDenied, ClassError)
        assert isinstance(self.eventAccessDenied, EventError)
        assert isinstance(self.eventAccessDenied, EventEvent)
        assert isinstance(self.eventAccessDenied, ClassEvent)
        assert isinstance(self.eventAccessDenied, Error)
        assert isinstance(self.eventAccessDenied, Event)
        assert isinstance(self.eventAccessDenied, MainClass)
        assert isinstance(self.eventAccessDenied, Exception)

        assert self.eventAccessDenied.id == 1
        assert self.eventAccessDenied.accessorName == "unauthorizedActor"
        assert self.eventAccessDenied.accessType == "read"
        assert self.eventAccessDenied.targetId == 42
        assert self.eventAccessDenied.eventType == "eventAccessError"
        assert self.eventAccessDenied.event == "event access denied"
        assert self.eventAccessDenied.eventCode == 403
        assert self.eventAccessDenied.eventLevel == 3
        assert self.eventAccessDenied.classType == "EventAccessDenied"
        assert self.eventAccessDenied.className == "EventAccessDenied"
        assert self.eventAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventAccessError"
        assert defaultErr.event == "event access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "EventAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(EventAccessDenied):
            raise defaultErr
        with self.assertRaises(EventAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            EventAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            EventAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            EventAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventAccessDenied.to_dict()
        createdError = EventAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, EventAccessDenied)
        assert isinstance(createdError, EventAccessError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventAccessDenied.to_json()
        createdError = EventAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, EventAccessDenied)
        assert isinstance(createdError, EventAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventAccessDenied.to_bytes()
        createdError = EventAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventAccessDenied)
        assert isinstance(createdError, EventAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventAccessDenied.set_target_from_event, self.eventAccessDenied.set_target_from_instance):
            self.eventAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventAccessDenied.targetId == 55
            assert self.eventAccessDenied.targetClassUuid == sourceEvent.uuid
            assert self.eventAccessDenied.targetClassName == "CustomEvent"
            assert self.eventAccessDenied.targetClassId == 12
            assert self.eventAccessDenied.targetClassCode == 0x120
            assert self.eventAccessDenied.targetEventId == 77
            assert self.eventAccessDenied.targetEventType == "customEvent"
            assert self.eventAccessDenied.targetEventName == "custom triggered"
            assert self.eventAccessDenied.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventAccessDenied.targetId == 55
            assert self.eventAccessDenied.targetEventId == 77

        self.eventAccessDenied.lock()
        assert self.eventAccessDenied.set_target_from_event(sourceEvent) == False
        assert self.eventAccessDenied.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventAccessDenied.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventAccessDenied.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventAccessDenied.targetEventId == 88
        assert self.eventAccessDenied.targetEventType == "updatedEvent"
        assert self.eventAccessDenied.targetEventName == "updated name"
        assert self.eventAccessDenied.targetEventCode == 204
        assert self.eventAccessDenied.targetId == 43
        assert self.eventAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="eventAccessError_identity",
            event="event access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="EventAccessDenied_identity",
            description="instance of event access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event access denied error_identity",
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
                EventAccessDenied.__init_from_dict__(instance.to_dict()),
                EventAccessDenied.__init_from_json__(instance.to_json()),
                EventAccessDenied.__init_from_bytes__(instance.to_bytes())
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
