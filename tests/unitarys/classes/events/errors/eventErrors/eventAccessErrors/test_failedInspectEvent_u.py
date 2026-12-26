"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedInspectEvent import *

class Test_failedInspectEvent_u(unittest.TestCase):
    """
        testing class of the FailedInspectEvent

            attribute:
                failedInspectEvent: class to test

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
        self.failedInspectEvent = FailedInspectEvent(
            id=1,
            accessorName="testInspector",
            accessType="inspect",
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
            event="failed inspect event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedInspectEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedInspectEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInspectEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedInspectEvent, FailedInspectEvent)
        assert isinstance(self.failedInspectEvent, EventAccessError)
        assert isinstance(self.failedInspectEvent, ClassAccessError)
        assert isinstance(self.failedInspectEvent, ClassAccessEvent)
        assert isinstance(self.failedInspectEvent, ClassError)
        assert isinstance(self.failedInspectEvent, EventError)
        assert isinstance(self.failedInspectEvent, EventEvent)
        assert isinstance(self.failedInspectEvent, ClassEvent)
        assert isinstance(self.failedInspectEvent, Error)
        assert isinstance(self.failedInspectEvent, Event)
        assert isinstance(self.failedInspectEvent, MainClass)
        assert isinstance(self.failedInspectEvent, Exception)

        assert self.failedInspectEvent.id == 1
        assert self.failedInspectEvent.accessorName == "testInspector"
        assert self.failedInspectEvent.accessType == "inspect"
        assert self.failedInspectEvent.targetId == 42
        assert self.failedInspectEvent.eventType == "eventAccessError"
        assert self.failedInspectEvent.event == "failed inspect event"
        assert self.failedInspectEvent.eventCode == 500
        assert self.failedInspectEvent.classType == "FailedInspectEvent"
        assert self.failedInspectEvent.className == "FailedInspectEvent"
        assert self.failedInspectEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedInspectEvent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "inspect"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventAccessError"
        assert defaultErr.event == "failed inspect event"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedInspectEvent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedInspectEvent):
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
            FailedInspectEvent(accessorName=123)
        with self.assertRaises(TypeError):
            FailedInspectEvent(accessType=123)
        with self.assertRaises(TypeError):
            FailedInspectEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedInspectEvent.to_dict()
        createdError = FailedInspectEvent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedInspectEvent)
        assert isinstance(createdError, EventAccessError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectEvent.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedInspectEvent.to_json()
        createdError = FailedInspectEvent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedInspectEvent)
        assert isinstance(createdError, EventAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectEvent.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedInspectEvent.to_bytes()
        createdError = FailedInspectEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedInspectEvent)
        assert isinstance(createdError, EventAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectEvent.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedInspectEvent.set_target_from_event, self.failedInspectEvent.set_target_from_instance):
            self.failedInspectEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.failedInspectEvent.targetId == 55
            assert self.failedInspectEvent.targetClassUuid == sourceEvent.uuid
            assert self.failedInspectEvent.targetClassName == "CustomEvent"
            assert self.failedInspectEvent.targetClassId == 12
            assert self.failedInspectEvent.targetClassCode == 0x120
            assert self.failedInspectEvent.targetEventId == 77
            assert self.failedInspectEvent.targetEventType == "customEvent"
            assert self.failedInspectEvent.targetEventName == "custom triggered"
            assert self.failedInspectEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.failedInspectEvent.targetId == 55
            assert self.failedInspectEvent.targetEventId == 77

        self.failedInspectEvent.lock()
        assert self.failedInspectEvent.set_target_from_event(sourceEvent) == False
        assert self.failedInspectEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.failedInspectEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = FailedInspectEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.failedInspectEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedInspectEvent.targetEventId == 88
        assert self.failedInspectEvent.targetEventType == "updatedEvent"
        assert self.failedInspectEvent.targetEventName == "updated name"
        assert self.failedInspectEvent.targetEventCode == 204
        assert self.failedInspectEvent.targetId == 43
        assert self.failedInspectEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedInspectEvent(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="failed inspect event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectEvent_identity",
            description="instance of failed inspect event error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed inspect event error_identity",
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
                FailedInspectEvent.__init_from_dict__(instance.to_dict()),
                FailedInspectEvent.__init_from_json__(instance.to_json()),
                FailedInspectEvent.__init_from_bytes__(instance.to_bytes())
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
