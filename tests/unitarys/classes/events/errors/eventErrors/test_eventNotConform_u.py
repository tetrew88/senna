"""extra import"""
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventNotConform import *

class Test_eventNotConform_u(unittest.TestCase):
    """
        testing class of the EventNotConform

            attribute:
                eventNotConform: class to test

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
        self.eventNotConform = EventNotConform(
            id=1,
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
            eventType="eventError",
            event="event not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="EventNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventNotConform, EventNotConform)
        assert isinstance(self.eventNotConform, ClassNotConform)
        assert isinstance(self.eventNotConform, EventError)
        assert isinstance(self.eventNotConform, EventEvent)
        assert isinstance(self.eventNotConform, ClassError)
        assert isinstance(self.eventNotConform, ClassEvent)
        assert isinstance(self.eventNotConform, Error)
        assert isinstance(self.eventNotConform, Event)
        assert isinstance(self.eventNotConform, MainClass)
        assert isinstance(self.eventNotConform, Exception)

        assert self.eventNotConform.id == 1
        assert self.eventNotConform.targetId == 42
        assert self.eventNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.eventNotConform.eventType == "eventError"
        assert self.eventNotConform.event == "event not conform"
        assert self.eventNotConform.eventCode == 422
        assert self.eventNotConform.classType == "EventNotConform"
        assert self.eventNotConform.className == "EventNotConform"
        assert self.eventNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = EventNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "eventError"
        assert defaultErr.event == "event not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "EventNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(EventNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(EventEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            EventNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            EventNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            EventNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventNotConform.to_dict()
        createdError = EventNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, EventNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, EventError)
        assert isinstance(createdError, EventEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "eventError"
        assert createdError.event == "event not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventNotConform.to_json()
        createdError = EventNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, EventNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, EventError)
        assert createdError.eventType == "eventError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventNotConform.to_bytes()
        createdError = EventNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, EventNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, EventError)
        assert createdError.eventType == "eventError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            EventNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventNotConform.set_target_from_event, self.eventNotConform.set_target_from_instance):
            self.eventNotConform.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventNotConform.targetId == 55
            assert self.eventNotConform.targetClassUuid == sourceEvent.uuid
            assert self.eventNotConform.targetClassName == "CustomEvent"
            assert self.eventNotConform.targetClassId == 12
            assert self.eventNotConform.targetClassCode == 0x120
            assert self.eventNotConform.targetEventId == 77
            assert self.eventNotConform.targetEventType == "customEvent"
            assert self.eventNotConform.targetEventName == "custom triggered"
            assert self.eventNotConform.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventNotConform.targetId == 55
            assert self.eventNotConform.targetEventId == 77

        self.eventNotConform.lock()
        assert self.eventNotConform.set_target_from_event(sourceEvent) == False
        assert self.eventNotConform.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventNotConform.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventNotConform.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventNotConform.targetEventId == 88
        assert self.eventNotConform.targetEventType == "updatedEvent"
        assert self.eventNotConform.targetEventName == "updated name"
        assert self.eventNotConform.targetEventCode == 204
        assert self.eventNotConform.targetId == 43
        assert self.eventNotConform.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventNotConform(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventNotConform(targetEventType=123)
        with self.assertRaises(TypeError):
            EventNotConform(targetEventName=123)
        with self.assertRaises(TypeError):
            EventNotConform(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventNotConform, attrName, new=badValue):
                assert self.eventNotConform.check_attributes_conformity() == False
                assert self.eventNotConform.to_dict() == {}
                assert str(self.eventNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.eventNotConform.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventNotConform)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    def test_target_event_refusals(self):
        data = self.eventNotConform.to_dict()
        checksum = self.eventNotConform.checksum

        assert self.eventNotConform.update(False) == False
        assert self.eventNotConform.update({"unknownOnly": 123}) == False
        assert self.eventNotConform.from_dict(False) == False
        assert self.eventNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(ClassNotConform, 'from_dict', return_value=False):
            assert self.eventNotConform.from_dict(data) == False

        with patch.object(ClassNotConform, 'to_dict', return_value=False):
            assert self.eventNotConform.to_dict() == {}

        assert self.eventNotConform.checksum == checksum

        self.eventNotConform.lock()
        checksum = self.eventNotConform.checksum
        assert self.eventNotConform.update({"targetEventId": 999}) == False
        assert self.eventNotConform.from_dict(data) == False
        assert self.eventNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventNotConform(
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
            eventType="eventError_identity",
            event="event not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="EventNotConform_identity",
            description="instance of event not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event not conform error_identity",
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
                EventNotConform.__init_from_dict__(instance.to_dict()),
                EventNotConform.__init_from_json__(instance.to_json()),
                EventNotConform.__init_from_bytes__(instance.to_bytes())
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
