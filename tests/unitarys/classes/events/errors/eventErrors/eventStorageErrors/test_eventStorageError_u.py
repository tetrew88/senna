"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.eventStorageError import *

class Test_eventStorageError_u(unittest.TestCase):
    """
        testing class of the EventStorageError

            attribute:
                eventStorageError: class to test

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
        self.eventStorageError = EventStorageError(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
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
            eventType="eventStorageError",
            event="event storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventStorageError, EventStorageError)
        assert isinstance(self.eventStorageError, ClassStorageError)
        assert isinstance(self.eventStorageError, ClassStorageEvent)
        assert isinstance(self.eventStorageError, ClassError)
        assert isinstance(self.eventStorageError, EventError)
        assert isinstance(self.eventStorageError, EventEvent)
        assert isinstance(self.eventStorageError, ClassEvent)
        assert isinstance(self.eventStorageError, Error)
        assert isinstance(self.eventStorageError, Event)
        assert isinstance(self.eventStorageError, MainClass)
        assert isinstance(self.eventStorageError, Exception)

        assert self.eventStorageError.id == 1
        assert self.eventStorageError.storageName == "local_sqlite"
        assert self.eventStorageError.storageAction == "save"
        assert self.eventStorageError.targetId == 42
        assert self.eventStorageError.eventType == "eventStorageError"
        assert self.eventStorageError.event == "event storage error"
        assert self.eventStorageError.eventCode == 500
        assert self.eventStorageError.classType == "EventStorageError"
        assert self.eventStorageError.className == "EventStorageError"
        assert self.eventStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventStorageError"
        assert defaultErr.event == "event storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventStorageError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            EventStorageError(storageName=123)
        with self.assertRaises(TypeError):
            EventStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            EventStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventStorageError.to_dict()
        createdError = EventStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventStorageError)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "eventStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventStorageError.to_json()
        createdError = EventStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, EventStorageError)
        assert isinstance(createdError, EventError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "eventStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventStorageError.to_bytes()
        createdError = EventStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventStorageError)
        assert isinstance(createdError, EventError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "eventStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventStorageError.set_target_from_event, self.eventStorageError.set_target_from_instance):
            self.eventStorageError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventStorageError.targetId == 55
            assert self.eventStorageError.targetClassUuid == sourceEvent.uuid
            assert self.eventStorageError.targetClassName == "CustomEvent"
            assert self.eventStorageError.targetClassId == 12
            assert self.eventStorageError.targetClassCode == 0x120
            assert self.eventStorageError.targetEventId == 77
            assert self.eventStorageError.targetEventType == "customEvent"
            assert self.eventStorageError.targetEventName == "custom triggered"
            assert self.eventStorageError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventStorageError.targetId == 55
            assert self.eventStorageError.targetEventId == 77

        self.eventStorageError.lock()
        assert self.eventStorageError.set_target_from_event(sourceEvent) == False
        assert self.eventStorageError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventStorageError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventStorageError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventStorageError.targetEventId == 88
        assert self.eventStorageError.targetEventType == "updatedEvent"
        assert self.eventStorageError.targetEventName == "updated name"
        assert self.eventStorageError.targetEventCode == 204
        assert self.eventStorageError.targetId == 43
        assert self.eventStorageError.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventStorageError(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventStorageError(targetEventType=123)
        with self.assertRaises(TypeError):
            EventStorageError(targetEventName=123)
        with self.assertRaises(TypeError):
            EventStorageError(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventStorageError, attrName, new=badValue):
                assert self.eventStorageError.check_attributes_conformity() == False
                assert self.eventStorageError.to_dict() == {}
                assert str(self.eventStorageError) == "class not conform"

        with patch.object(ClassStorageError, 'check_attributes_conformity', return_value=False):
            assert self.eventStorageError.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventStorageError)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventStorageError.to_dict()
        checksum = self.eventStorageError.checksum

        assert self.eventStorageError.update(False) == False
        assert self.eventStorageError.update({"unknownOnly": 123}) == False
        assert self.eventStorageError.from_dict(False) == False
        assert self.eventStorageError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassStorageError, 'from_dict', return_value=False):
            assert self.eventStorageError.from_dict(data) == False

        with patch.object(ClassStorageError, 'to_dict', return_value=False):
            assert self.eventStorageError.to_dict() == {}

        assert self.eventStorageError.checksum == checksum

        self.eventStorageError.lock()
        checksum = self.eventStorageError.checksum
        assert self.eventStorageError.update({"targetEventId": 999}) == False
        assert self.eventStorageError.from_dict(data) == False
        assert self.eventStorageError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            eventType="eventStorageError_identity",
            event="event storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventStorageError_identity",
            description="instance of event storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event storage error of the core_identity",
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
                EventStorageError.__init_from_dict__(instance.to_dict()),
                EventStorageError.__init_from_json__(instance.to_json()),
                EventStorageError.__init_from_bytes__(instance.to_bytes())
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
