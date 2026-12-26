"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUntreatedError import *

class Test_eventUntreatedError_u(unittest.TestCase):
    """
        testing class of the EventUntreatedError

            attribute:
                eventUntreatedError: class to test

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
        self.eventUntreatedError = EventUntreatedError(
            id=1,
            stateName="processed",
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
            event="event untreated error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventUntreatedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventUntreatedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventUntreatedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventUntreatedError, EventUntreatedError)
        assert isinstance(self.eventUntreatedError, EventStateError)
        assert isinstance(self.eventUntreatedError, ClassStateError)
        assert isinstance(self.eventUntreatedError, ClassStateEvent)
        assert isinstance(self.eventUntreatedError, ClassError)
        assert isinstance(self.eventUntreatedError, EventError)
        assert isinstance(self.eventUntreatedError, EventEvent)
        assert isinstance(self.eventUntreatedError, ClassEvent)
        assert isinstance(self.eventUntreatedError, Error)
        assert isinstance(self.eventUntreatedError, Event)
        assert isinstance(self.eventUntreatedError, MainClass)
        assert isinstance(self.eventUntreatedError, Exception)

        assert self.eventUntreatedError.id == 1
        assert self.eventUntreatedError.stateName == "processed"
        assert self.eventUntreatedError.oldState == "False"
        assert self.eventUntreatedError.newState == "True"
        assert self.eventUntreatedError.targetId == 42
        assert self.eventUntreatedError.eventType == "eventStateError"
        assert self.eventUntreatedError.event == "event untreated error"
        assert self.eventUntreatedError.eventCode == 409
        assert self.eventUntreatedError.classType == "EventUntreatedError"
        assert self.eventUntreatedError.className == "EventUntreatedError"
        assert self.eventUntreatedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventUntreatedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "processed"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "event untreated error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventUntreatedError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventUntreatedError):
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
            EventUntreatedError(stateName=123)
        with self.assertRaises(TypeError):
            EventUntreatedError(oldState=123)
        with self.assertRaises(TypeError):
            EventUntreatedError(newState=123)
        with self.assertRaises(TypeError):
            EventUntreatedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventUntreatedError.to_dict()
        createdError = EventUntreatedError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventUntreatedError)
        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "processed"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventUntreatedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventUntreatedError.__init_from_dict__({"stateName": "processed"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventUntreatedError.to_json()
        createdError = EventUntreatedError.__init_from_json__(validJson)

        assert isinstance(createdError, EventUntreatedError)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "processed"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventUntreatedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventUntreatedError.__init_from_json__(json.dumps({"stateName": "processed"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventUntreatedError.to_bytes()
        createdError = EventUntreatedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventUntreatedError)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "processed"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventUntreatedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventUntreatedError.__init_from_bytes__(json.dumps({"stateName": "processed"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventUntreatedError.set_target_from_event, self.eventUntreatedError.set_target_from_instance):
            self.eventUntreatedError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventUntreatedError.targetId == 55
            assert self.eventUntreatedError.targetClassUuid == sourceEvent.uuid
            assert self.eventUntreatedError.targetClassName == "CustomEvent"
            assert self.eventUntreatedError.targetClassId == 12
            assert self.eventUntreatedError.targetClassCode == 0x120
            assert self.eventUntreatedError.targetEventId == 77
            assert self.eventUntreatedError.targetEventType == "customEvent"
            assert self.eventUntreatedError.targetEventName == "custom triggered"
            assert self.eventUntreatedError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventUntreatedError.targetId == 55
            assert self.eventUntreatedError.targetEventId == 77

        self.eventUntreatedError.lock()
        assert self.eventUntreatedError.set_target_from_event(sourceEvent) == False
        assert self.eventUntreatedError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventUntreatedError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventUntreatedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventUntreatedError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventUntreatedError.targetEventId == 88
        assert self.eventUntreatedError.targetEventType == "updatedEvent"
        assert self.eventUntreatedError.targetEventName == "updated name"
        assert self.eventUntreatedError.targetEventCode == 204
        assert self.eventUntreatedError.targetId == 43
        assert self.eventUntreatedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventUntreatedError(
            stateName="processed_identity",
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
            event="event untreated error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventUntreatedError_identity",
            description="instance of event untreated error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventUntreatedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event untreated error_identity",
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
                EventUntreatedError.__init_from_dict__(instance.to_dict()),
                EventUntreatedError.__init_from_json__(instance.to_json()),
                EventUntreatedError.__init_from_bytes__(instance.to_bytes())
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
