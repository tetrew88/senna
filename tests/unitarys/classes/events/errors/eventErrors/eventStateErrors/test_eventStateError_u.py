"""extra import"""
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventStateError import *

class Test_eventStateError_u(unittest.TestCase):
    """
        testing class of the EventStateError

            attribute:
                eventStateError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventStateError = EventStateError(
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
            event="event state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="EventStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventStateError, EventStateError)
        assert isinstance(self.eventStateError, ClassStateError)
        assert isinstance(self.eventStateError, ClassStateEvent)
        assert isinstance(self.eventStateError, ClassError)
        assert isinstance(self.eventStateError, EventError)
        assert isinstance(self.eventStateError, EventEvent)
        assert isinstance(self.eventStateError, ClassEvent)
        assert isinstance(self.eventStateError, Error)
        assert isinstance(self.eventStateError, Event)
        assert isinstance(self.eventStateError, MainClass)
        assert isinstance(self.eventStateError, Exception)

        assert self.eventStateError.id == 1
        assert self.eventStateError.stateName == "readOnly"
        assert self.eventStateError.oldState == "True"
        assert self.eventStateError.newState == "False"
        assert self.eventStateError.targetId == 42
        assert self.eventStateError.eventType == "eventStateError"
        assert self.eventStateError.event == "event state error"
        assert self.eventStateError.classType == "EventStateError"
        assert self.eventStateError.className == "EventStateError"
        assert self.eventStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStateError"
        assert defaultErr.event == "event state error"
        assert defaultErr.classType == "EventStateError"
        assert defaultErr.isConform == True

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
            EventStateError(stateName=123)
        with self.assertRaises(TypeError):
            EventStateError(oldState=123)
        with self.assertRaises(TypeError):
            EventStateError(newState=123)
        with self.assertRaises(TypeError):
            EventStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventStateError.to_dict()
        createdError = EventStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventStateError.to_json()
        createdError = EventStateError.__init_from_json__(validJson)

        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventStateError.to_bytes()
        createdError = EventStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventStateError)
        assert isinstance(createdError, EventError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "eventStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventStateError.set_target_from_event, self.eventStateError.set_target_from_instance):
            self.eventStateError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventStateError.targetId == 55
            assert self.eventStateError.targetClassUuid == sourceEvent.uuid
            assert self.eventStateError.targetClassName == "CustomEvent"
            assert self.eventStateError.targetClassId == 12
            assert self.eventStateError.targetClassCode == 0x120
            assert self.eventStateError.targetEventId == 77
            assert self.eventStateError.targetEventType == "customEvent"
            assert self.eventStateError.targetEventName == "custom triggered"
            assert self.eventStateError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventStateError.targetId == 55
            assert self.eventStateError.targetEventId == 77

        self.eventStateError.lock()
        assert self.eventStateError.set_target_from_event(sourceEvent) == False
        assert self.eventStateError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventStateError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventStateError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventStateError.targetEventId == 88
        assert self.eventStateError.targetEventType == "updatedEvent"
        assert self.eventStateError.targetEventName == "updated name"
        assert self.eventStateError.targetEventCode == 204
        assert self.eventStateError.targetId == 43
        assert self.eventStateError.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventStateError(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventStateError(targetEventType=123)
        with self.assertRaises(TypeError):
            EventStateError(targetEventName=123)
        with self.assertRaises(TypeError):
            EventStateError(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventStateError, attrName, new=badValue):
                assert self.eventStateError.check_attributes_conformity() == False
                assert self.eventStateError.to_dict() == {}
                assert str(self.eventStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.eventStateError.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventStateError)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventStateError.to_dict()
        checksum = self.eventStateError.checksum

        assert self.eventStateError.update(False) == False
        assert self.eventStateError.update({"unknownOnly": 123}) == False
        assert self.eventStateError.from_dict(False) == False
        assert self.eventStateError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassStateError, 'from_dict', return_value=False):
            assert self.eventStateError.from_dict(data) == False

        with patch.object(ClassStateError, 'to_dict', return_value=False):
            assert self.eventStateError.to_dict() == {}

        assert self.eventStateError.checksum == checksum

        self.eventStateError.lock()
        checksum = self.eventStateError.checksum
        assert self.eventStateError.update({"targetEventId": 999}) == False
        assert self.eventStateError.from_dict(data) == False
        assert self.eventStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="event state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventStateError_identity",
            description="instance of event state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event state error of the core_identity",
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
                EventStateError.__init_from_dict__(instance.to_dict()),
                EventStateError.__init_from_json__(instance.to_json()),
                EventStateError.__init_from_bytes__(instance.to_bytes())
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
