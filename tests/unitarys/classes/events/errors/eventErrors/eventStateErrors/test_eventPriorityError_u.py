"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventPriorityError import *

class Test_eventPriorityError_u(unittest.TestCase):
    """
        testing class of the EventPriorityError

            attribute:
                eventPriorityError: class to test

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
        self.eventPriorityError = EventPriorityError(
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
            event="event priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventPriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventPriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventPriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventPriorityError, EventPriorityError)
        assert isinstance(self.eventPriorityError, EventStateError)
        assert isinstance(self.eventPriorityError, ClassStateError)
        assert isinstance(self.eventPriorityError, ClassStateEvent)
        assert isinstance(self.eventPriorityError, ClassError)
        assert isinstance(self.eventPriorityError, EventError)
        assert isinstance(self.eventPriorityError, EventEvent)
        assert isinstance(self.eventPriorityError, ClassEvent)
        assert isinstance(self.eventPriorityError, Error)
        assert isinstance(self.eventPriorityError, Event)
        assert isinstance(self.eventPriorityError, MainClass)
        assert isinstance(self.eventPriorityError, Exception)

        assert self.eventPriorityError.id == 1
        assert self.eventPriorityError.stateName == "priority"
        assert self.eventPriorityError.oldState == "1"
        assert self.eventPriorityError.newState == "3"
        assert self.eventPriorityError.targetId == 42
        assert self.eventPriorityError.eventType == "eventStateError"
        assert self.eventPriorityError.event == "event priority error"
        assert self.eventPriorityError.eventCode == 403
        assert self.eventPriorityError.classType == "EventPriorityError"
        assert self.eventPriorityError.className == "EventPriorityError"
        assert self.eventPriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventPriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "event priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventPriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventPriorityError):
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
            EventPriorityError(stateName=123)
        with self.assertRaises(TypeError):
            EventPriorityError(oldState=123)
        with self.assertRaises(TypeError):
            EventPriorityError(newState=123)
        with self.assertRaises(TypeError):
            EventPriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventPriorityError.to_dict()
        createdError = EventPriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventPriorityError)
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
            EventPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventPriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventPriorityError.to_json()
        createdError = EventPriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, EventPriorityError)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventPriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventPriorityError.to_bytes()
        createdError = EventPriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventPriorityError)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventPriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventPriorityError.set_target_from_event, self.eventPriorityError.set_target_from_instance):
            self.eventPriorityError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventPriorityError.targetId == 55
            assert self.eventPriorityError.targetClassUuid == sourceEvent.uuid
            assert self.eventPriorityError.targetClassName == "CustomEvent"
            assert self.eventPriorityError.targetClassId == 12
            assert self.eventPriorityError.targetClassCode == 0x120
            assert self.eventPriorityError.targetEventId == 77
            assert self.eventPriorityError.targetEventType == "customEvent"
            assert self.eventPriorityError.targetEventName == "custom triggered"
            assert self.eventPriorityError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventPriorityError.targetId == 55
            assert self.eventPriorityError.targetEventId == 77

        self.eventPriorityError.lock()
        assert self.eventPriorityError.set_target_from_event(sourceEvent) == False
        assert self.eventPriorityError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventPriorityError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventPriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventPriorityError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventPriorityError.targetEventId == 88
        assert self.eventPriorityError.targetEventType == "updatedEvent"
        assert self.eventPriorityError.targetEventName == "updated name"
        assert self.eventPriorityError.targetEventCode == 204
        assert self.eventPriorityError.targetId == 43
        assert self.eventPriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventPriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="event priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventPriorityError_identity",
            description="instance of event priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventPriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event priority error_identity",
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
                EventPriorityError.__init_from_dict__(instance.to_dict()),
                EventPriorityError.__init_from_json__(instance.to_json()),
                EventPriorityError.__init_from_bytes__(instance.to_bytes())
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
