"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.eventTagsError import *

class Test_eventTagsError_u(unittest.TestCase):
    """
        testing class of the EventTagsError

            attribute:
                eventTagsError: class to test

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
        self.eventTagsError = EventTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="eventTagsError",
            event="event tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTagsError, EventTagsError)
        assert isinstance(self.eventTagsError, ClassTagsError)
        assert isinstance(self.eventTagsError, ClassTagsEvent)
        assert isinstance(self.eventTagsError, ClassError)
        assert isinstance(self.eventTagsError, EventError)
        assert isinstance(self.eventTagsError, EventEvent)
        assert isinstance(self.eventTagsError, ClassEvent)
        assert isinstance(self.eventTagsError, Error)
        assert isinstance(self.eventTagsError, Event)
        assert isinstance(self.eventTagsError, MainClass)
        assert isinstance(self.eventTagsError, Exception)

        assert self.eventTagsError.id == 1
        assert self.eventTagsError.tagAction == "add"
        assert self.eventTagsError.targetTag == "critical"
        assert self.eventTagsError.targetId == 42
        assert self.eventTagsError.eventType == "eventTagsError"
        assert self.eventTagsError.event == "event tags error"
        assert self.eventTagsError.eventCode == 500
        assert self.eventTagsError.classType == "EventTagsError"
        assert self.eventTagsError.className == "EventTagsError"
        assert self.eventTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventTagsError"
        assert defaultErr.event == "event tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            EventTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            EventTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            EventTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTagsError.to_dict()
        createdError = EventTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTagsError.to_json()
        createdError = EventTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, EventTagsError)
        assert isinstance(createdError, EventError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTagsError.to_bytes()
        createdError = EventTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventTagsError)
        assert isinstance(createdError, EventError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "eventTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventTagsError.set_target_from_event, self.eventTagsError.set_target_from_instance):
            self.eventTagsError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTagsError.targetId == 55
            assert self.eventTagsError.targetClassUuid == sourceEvent.uuid
            assert self.eventTagsError.targetClassName == "CustomEvent"
            assert self.eventTagsError.targetClassId == 12
            assert self.eventTagsError.targetClassCode == 0x120
            assert self.eventTagsError.targetEventId == 77
            assert self.eventTagsError.targetEventType == "customEvent"
            assert self.eventTagsError.targetEventName == "custom triggered"
            assert self.eventTagsError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTagsError.targetId == 55
            assert self.eventTagsError.targetEventId == 77

        self.eventTagsError.lock()
        assert self.eventTagsError.set_target_from_event(sourceEvent) == False
        assert self.eventTagsError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTagsError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTagsError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTagsError.targetEventId == 88
        assert self.eventTagsError.targetEventType == "updatedEvent"
        assert self.eventTagsError.targetEventName == "updated name"
        assert self.eventTagsError.targetEventCode == 204
        assert self.eventTagsError.targetId == 43
        assert self.eventTagsError.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventTagsError(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventTagsError(targetEventType=123)
        with self.assertRaises(TypeError):
            EventTagsError(targetEventName=123)
        with self.assertRaises(TypeError):
            EventTagsError(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventTagsError, attrName, new=badValue):
                assert self.eventTagsError.check_attributes_conformity() == False
                assert self.eventTagsError.to_dict() == {}
                assert str(self.eventTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.eventTagsError.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventTagsError)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventTagsError.to_dict()
        checksum = self.eventTagsError.checksum

        assert self.eventTagsError.update(False) == False
        assert self.eventTagsError.update({"unknownOnly": 123}) == False
        assert self.eventTagsError.from_dict(False) == False
        assert self.eventTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassTagsError, 'from_dict', return_value=False):
            assert self.eventTagsError.from_dict(data) == False

        with patch.object(ClassTagsError, 'to_dict', return_value=False):
            assert self.eventTagsError.to_dict() == {}

        assert self.eventTagsError.checksum == checksum

        self.eventTagsError.lock()
        checksum = self.eventTagsError.checksum
        assert self.eventTagsError.update({"targetEventId": 999}) == False
        assert self.eventTagsError.from_dict(data) == False
        assert self.eventTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="eventTagsError_identity",
            event="event tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventTagsError_identity",
            description="instance of event tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event tags error of the core_identity",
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
                EventTagsError.__init_from_dict__(instance.to_dict()),
                EventTagsError.__init_from_json__(instance.to_json()),
                EventTagsError.__init_from_bytes__(instance.to_bytes())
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
