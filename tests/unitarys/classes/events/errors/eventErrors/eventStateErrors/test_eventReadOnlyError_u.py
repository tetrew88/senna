"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventReadOnlyError import *

class Test_eventReadOnlyError_u(unittest.TestCase):
    """
        testing class of the EventReadOnlyError

            attribute:
                eventReadOnlyError: class to test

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
        self.eventReadOnlyError = EventReadOnlyError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            event="event read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventReadOnlyError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventReadOnlyError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventReadOnlyErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventReadOnlyError, EventReadOnlyError)
        assert isinstance(self.eventReadOnlyError, EventStateError)
        assert isinstance(self.eventReadOnlyError, ClassStateError)
        assert isinstance(self.eventReadOnlyError, ClassStateEvent)
        assert isinstance(self.eventReadOnlyError, ClassError)
        assert isinstance(self.eventReadOnlyError, EventError)
        assert isinstance(self.eventReadOnlyError, EventEvent)
        assert isinstance(self.eventReadOnlyError, ClassEvent)
        assert isinstance(self.eventReadOnlyError, Error)
        assert isinstance(self.eventReadOnlyError, Event)
        assert isinstance(self.eventReadOnlyError, MainClass)
        assert isinstance(self.eventReadOnlyError, Exception)

        assert self.eventReadOnlyError.id == 1
        assert self.eventReadOnlyError.stateName == "readOnly"
        assert self.eventReadOnlyError.oldState == "True"
        assert self.eventReadOnlyError.newState == "False"
        assert self.eventReadOnlyError.targetId == 42
        assert self.eventReadOnlyError.eventType == "eventStateError"
        assert self.eventReadOnlyError.event == "event read only error"
        assert self.eventReadOnlyError.eventCode == 403
        assert self.eventReadOnlyError.classType == "EventReadOnlyError"
        assert self.eventReadOnlyError.className == "EventReadOnlyError"
        assert self.eventReadOnlyError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventReadOnlyError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "event read only error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventReadOnlyError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventReadOnlyError):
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
            EventReadOnlyError(stateName=123)
        with self.assertRaises(TypeError):
            EventReadOnlyError(oldState=123)
        with self.assertRaises(TypeError):
            EventReadOnlyError(newState=123)
        with self.assertRaises(TypeError):
            EventReadOnlyError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventReadOnlyError.to_dict()
        createdError = EventReadOnlyError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventReadOnlyError)
        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventReadOnlyError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventReadOnlyError.to_json()
        createdError = EventReadOnlyError.__init_from_json__(validJson)

        assert isinstance(createdError, EventReadOnlyError)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventReadOnlyError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventReadOnlyError.to_bytes()
        createdError = EventReadOnlyError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventReadOnlyError)
        assert isinstance(createdError, EventStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventReadOnlyError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventReadOnlyError.set_target_from_event, self.eventReadOnlyError.set_target_from_instance):
            self.eventReadOnlyError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventReadOnlyError.targetId == 55
            assert self.eventReadOnlyError.targetClassUuid == sourceEvent.uuid
            assert self.eventReadOnlyError.targetClassName == "CustomEvent"
            assert self.eventReadOnlyError.targetClassId == 12
            assert self.eventReadOnlyError.targetClassCode == 0x120
            assert self.eventReadOnlyError.targetEventId == 77
            assert self.eventReadOnlyError.targetEventType == "customEvent"
            assert self.eventReadOnlyError.targetEventName == "custom triggered"
            assert self.eventReadOnlyError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventReadOnlyError.targetId == 55
            assert self.eventReadOnlyError.targetEventId == 77

        self.eventReadOnlyError.lock()
        assert self.eventReadOnlyError.set_target_from_event(sourceEvent) == False
        assert self.eventReadOnlyError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventReadOnlyError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventReadOnlyError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventReadOnlyError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventReadOnlyError.targetEventId == 88
        assert self.eventReadOnlyError.targetEventType == "updatedEvent"
        assert self.eventReadOnlyError.targetEventName == "updated name"
        assert self.eventReadOnlyError.targetEventCode == 204
        assert self.eventReadOnlyError.targetId == 43
        assert self.eventReadOnlyError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventReadOnlyError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="event read only error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventReadOnlyError_identity",
            description="instance of event read only error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventReadOnlyError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event read only error_identity",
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
                EventReadOnlyError.__init_from_dict__(instance.to_dict()),
                EventReadOnlyError.__init_from_json__(instance.to_json()),
                EventReadOnlyError.__init_from_bytes__(instance.to_bytes())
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
