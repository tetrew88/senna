"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessError import *

class Test_eventAccessError_u(unittest.TestCase):
    """
        testing class of the EventAccessError

            attribute:
                eventAccessError: class to test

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
        self.eventAccessError = EventAccessError(
            id=1,
            accessorName="testAccessor",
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
            event="event access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventAccessError, EventAccessError)
        assert isinstance(self.eventAccessError, ClassAccessError)
        assert isinstance(self.eventAccessError, ClassAccessEvent)
        assert isinstance(self.eventAccessError, ClassError)
        assert isinstance(self.eventAccessError, EventError)
        assert isinstance(self.eventAccessError, EventEvent)
        assert isinstance(self.eventAccessError, ClassEvent)
        assert isinstance(self.eventAccessError, Error)
        assert isinstance(self.eventAccessError, Event)
        assert isinstance(self.eventAccessError, MainClass)
        assert isinstance(self.eventAccessError, Exception)

        assert self.eventAccessError.id == 1
        assert self.eventAccessError.accessorName == "testAccessor"
        assert self.eventAccessError.accessType == "inspect"
        assert self.eventAccessError.targetId == 42
        assert self.eventAccessError.eventType == "eventAccessError"
        assert self.eventAccessError.event == "event access error"
        assert self.eventAccessError.eventCode == 403
        assert self.eventAccessError.classType == "EventAccessError"
        assert self.eventAccessError.className == "EventAccessError"
        assert self.eventAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventAccessError"
        assert defaultErr.event == "event access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventAccessError"
        assert defaultErr.isConform == True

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
            EventAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            EventAccessError(accessType=123)
        with self.assertRaises(TypeError):
            EventAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventAccessError.to_dict()
        createdError = EventAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventAccessError)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventAccessError.to_json()
        createdError = EventAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, EventAccessError)
        assert isinstance(createdError, EventError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventAccessError.to_bytes()
        createdError = EventAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventAccessError)
        assert isinstance(createdError, EventError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "eventAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventAccessError.set_target_from_event, self.eventAccessError.set_target_from_instance):
            self.eventAccessError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventAccessError.targetId == 55
            assert self.eventAccessError.targetClassUuid == sourceEvent.uuid
            assert self.eventAccessError.targetClassName == "CustomEvent"
            assert self.eventAccessError.targetClassId == 12
            assert self.eventAccessError.targetClassCode == 0x120
            assert self.eventAccessError.targetEventId == 77
            assert self.eventAccessError.targetEventType == "customEvent"
            assert self.eventAccessError.targetEventName == "custom triggered"
            assert self.eventAccessError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventAccessError.targetId == 55
            assert self.eventAccessError.targetEventId == 77

        self.eventAccessError.lock()
        assert self.eventAccessError.set_target_from_event(sourceEvent) == False
        assert self.eventAccessError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventAccessError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventAccessError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventAccessError.targetEventId == 88
        assert self.eventAccessError.targetEventType == "updatedEvent"
        assert self.eventAccessError.targetEventName == "updated name"
        assert self.eventAccessError.targetEventCode == 204
        assert self.eventAccessError.targetId == 43
        assert self.eventAccessError.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventAccessError(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventAccessError(targetEventType=123)
        with self.assertRaises(TypeError):
            EventAccessError(targetEventName=123)
        with self.assertRaises(TypeError):
            EventAccessError(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventAccessError, attrName, new=badValue):
                assert self.eventAccessError.check_attributes_conformity() == False
                assert self.eventAccessError.to_dict() == {}
                assert str(self.eventAccessError) == "class not conform"

        with patch.object(ClassAccessError, 'check_attributes_conformity', return_value=False):
            assert self.eventAccessError.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventAccessError)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventAccessError.to_dict()
        checksum = self.eventAccessError.checksum

        assert self.eventAccessError.update(False) == False
        assert self.eventAccessError.update({"unknownOnly": 123}) == False
        assert self.eventAccessError.from_dict(False) == False
        assert self.eventAccessError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassAccessError, 'from_dict', return_value=False):
            assert self.eventAccessError.from_dict(data) == False

        with patch.object(ClassAccessError, 'to_dict', return_value=False):
            assert self.eventAccessError.to_dict() == {}

        assert self.eventAccessError.checksum == checksum

        self.eventAccessError.lock()
        checksum = self.eventAccessError.checksum
        assert self.eventAccessError.update({"targetEventId": 999}) == False
        assert self.eventAccessError.from_dict(data) == False
        assert self.eventAccessError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventAccessError(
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
            event="event access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventAccessError_identity",
            description="instance of event access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event access error of the core_identity",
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
                EventAccessError.__init_from_dict__(instance.to_dict()),
                EventAccessError.__init_from_json__(instance.to_json()),
                EventAccessError.__init_from_bytes__(instance.to_bytes())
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
