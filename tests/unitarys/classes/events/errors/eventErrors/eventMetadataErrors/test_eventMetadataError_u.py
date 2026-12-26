"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.eventMetadataError import *

class Test_eventMetadataError_u(unittest.TestCase):
    """
        testing class of the EventMetadataError

            attribute:
                eventMetadataError: class to test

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
        self.eventMetadataError = EventMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="eventMetadataError",
            event="event metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="EventMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventMetadataError, EventMetadataError)
        assert isinstance(self.eventMetadataError, ClassMetadataError)
        assert isinstance(self.eventMetadataError, ClassMetadataEvent)
        assert isinstance(self.eventMetadataError, ClassError)
        assert isinstance(self.eventMetadataError, EventError)
        assert isinstance(self.eventMetadataError, EventEvent)
        assert isinstance(self.eventMetadataError, ClassEvent)
        assert isinstance(self.eventMetadataError, Error)
        assert isinstance(self.eventMetadataError, Event)
        assert isinstance(self.eventMetadataError, MainClass)
        assert isinstance(self.eventMetadataError, Exception)

        assert self.eventMetadataError.id == 1
        assert self.eventMetadataError.metadataField == "description"
        assert self.eventMetadataError.modifiedKeys == ["description"]
        assert self.eventMetadataError.targetId == 42
        assert self.eventMetadataError.eventType == "eventMetadataError"
        assert self.eventMetadataError.event == "event metadata error"
        assert self.eventMetadataError.eventCode == 500
        assert self.eventMetadataError.classType == "EventMetadataError"
        assert self.eventMetadataError.className == "EventMetadataError"
        assert self.eventMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventMetadataError"
        assert defaultErr.event == "event metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "EventMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(EventMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            EventMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            EventMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            EventMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventMetadataError.to_dict()
        createdError = EventMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, EventMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "eventMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventMetadataError.to_json()
        createdError = EventMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, EventMetadataError)
        assert isinstance(createdError, EventError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "eventMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventMetadataError.to_bytes()
        createdError = EventMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventMetadataError)
        assert isinstance(createdError, EventError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "eventMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventMetadataError.set_target_from_event, self.eventMetadataError.set_target_from_instance):
            self.eventMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventMetadataError.targetId == 55
            assert self.eventMetadataError.targetClassUuid == sourceEvent.uuid
            assert self.eventMetadataError.targetClassName == "CustomEvent"
            assert self.eventMetadataError.targetClassId == 12
            assert self.eventMetadataError.targetClassCode == 0x120
            assert self.eventMetadataError.targetEventId == 77
            assert self.eventMetadataError.targetEventType == "customEvent"
            assert self.eventMetadataError.targetEventName == "custom triggered"
            assert self.eventMetadataError.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventMetadataError.targetId == 55
            assert self.eventMetadataError.targetEventId == 77

        self.eventMetadataError.lock()
        assert self.eventMetadataError.set_target_from_event(sourceEvent) == False
        assert self.eventMetadataError.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventMetadataError.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventMetadataError.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventMetadataError.targetEventId == 88
        assert self.eventMetadataError.targetEventType == "updatedEvent"
        assert self.eventMetadataError.targetEventName == "updated name"
        assert self.eventMetadataError.targetEventCode == 204
        assert self.eventMetadataError.targetId == 43
        assert self.eventMetadataError.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventMetadataError(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventMetadataError(targetEventType=123)
        with self.assertRaises(TypeError):
            EventMetadataError(targetEventName=123)
        with self.assertRaises(TypeError):
            EventMetadataError(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventMetadataError, attrName, new=badValue):
                assert self.eventMetadataError.check_attributes_conformity() == False
                assert self.eventMetadataError.to_dict() == {}
                assert str(self.eventMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.eventMetadataError.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventMetadataError)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventMetadataError.to_dict()
        checksum = self.eventMetadataError.checksum

        assert self.eventMetadataError.update(False) == False
        assert self.eventMetadataError.update({"unknownOnly": 123}) == False
        assert self.eventMetadataError.from_dict(False) == False
        assert self.eventMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassMetadataError, 'from_dict', return_value=False):
            assert self.eventMetadataError.from_dict(data) == False

        with patch.object(ClassMetadataError, 'to_dict', return_value=False):
            assert self.eventMetadataError.to_dict() == {}

        assert self.eventMetadataError.checksum == checksum

        self.eventMetadataError.lock()
        checksum = self.eventMetadataError.checksum
        assert self.eventMetadataError.update({"targetEventId": 999}) == False
        assert self.eventMetadataError.from_dict(data) == False
        assert self.eventMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="eventMetadataError_identity",
            event="event metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="EventMetadataError_identity",
            description="instance of event metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event metadata error of the core_identity",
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
                EventMetadataError.__init_from_dict__(instance.to_dict()),
                EventMetadataError.__init_from_json__(instance.to_json()),
                EventMetadataError.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
