"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventSerializationEvents.eventSerializationEvent import *

class Test_eventSerializationEvent_u(unittest.TestCase):
    """
        testing class of the EventSerializationEvent

            attribute:
                eventSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventSerializationEvent = EventSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="eventSerializationEvent",
            event="event serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventSerializationEvent, EventSerializationEvent)
        assert isinstance(self.eventSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.eventSerializationEvent, EventEvent)
        assert isinstance(self.eventSerializationEvent, ClassEvent)
        assert isinstance(self.eventSerializationEvent, Event)
        assert isinstance(self.eventSerializationEvent, MainClass)
        assert isinstance(self.eventSerializationEvent, Exception)

        assert self.eventSerializationEvent.id == 1
        assert self.eventSerializationEvent.serializationFormat == "json"
        assert self.eventSerializationEvent.targetEventId == 100
        assert self.eventSerializationEvent.targetEventType == "systemEvent"
        assert self.eventSerializationEvent.targetEventName == "system boot"
        assert self.eventSerializationEvent.targetEventCode == 201
        assert self.eventSerializationEvent.targetId == 42
        assert self.eventSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventSerializationEvent.eventType == "eventSerializationEvent"
        assert self.eventSerializationEvent.classType == "EventSerializationEvent"
        assert self.eventSerializationEvent.className == "EventSerializationEvent"
        assert self.eventSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventSerializationEvent"
        assert defaultEvent.event == "event serialization event"
        assert defaultEvent.classType == "EventSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            EventSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventSerializationEvent.to_dict()
        createdEvent = EventSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventSerializationEvent.to_json()
        createdEvent = EventSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventSerializationEvent)
        assert createdEvent.serializationFormat == self.eventSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventSerializationEvent.to_bytes()
        createdEvent = EventSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventSerializationEvent)
        assert createdEvent.serializationFormat == self.eventSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.eventSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.eventSerializationEvent.serializationFormat = "bytes"
        assert self.eventSerializationEvent.serializationFormat == "bytes"

        self.eventSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventSerializationEvent.serializationFormat = "dict"
        self.eventSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.eventSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.eventSerializationEvent, "_serializationFormat", new=123):
            assert self.eventSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.eventSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.eventSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventSerializationEvent.update(updateData) == True
        assert self.eventSerializationEvent.id == 99
        assert self.eventSerializationEvent.serializationFormat == "bytes"
        assert self.eventSerializationEvent.targetId == 88

        assert self.eventSerializationEvent.update(False) == False
        assert self.eventSerializationEvent.update({"unknownOnly": 123}) == False

        self.eventSerializationEvent._readOnly = True
        assert self.eventSerializationEvent.update(updateData) == False
        self.eventSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.eventSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventSerializationEvent, 'check_conformity', return_value=False):
            assert self.eventSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.eventSerializationEvent.from_dict(data) == True
        assert self.eventSerializationEvent.serializationFormat == "dict"
        assert self.eventSerializationEvent.targetId == 77

        assert self.eventSerializationEvent.from_dict(False) == False
        assert self.eventSerializationEvent.from_dict({"bad": "dict"}) == False

        self.eventSerializationEvent._readOnly = True
        assert self.eventSerializationEvent.from_dict(data) == False
        self.eventSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.eventSerializationEvent) == "class not conform"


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

        for setTarget in (self.eventSerializationEvent.set_target_from_event, self.eventSerializationEvent.set_target_from_instance):
            self.eventSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventSerializationEvent.targetId == 55
            assert self.eventSerializationEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventSerializationEvent.targetClassName == "CustomEvent"
            assert self.eventSerializationEvent.targetClassId == 12
            assert self.eventSerializationEvent.targetClassCode == 0x120
            assert self.eventSerializationEvent.targetEventId == 77
            assert self.eventSerializationEvent.targetEventType == "customEvent"
            assert self.eventSerializationEvent.targetEventName == "custom triggered"
            assert self.eventSerializationEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventSerializationEvent.targetId == 55
            assert self.eventSerializationEvent.targetEventId == 77

        self.eventSerializationEvent.lock()
        assert self.eventSerializationEvent.set_target_from_event(sourceEvent) == False
        assert self.eventSerializationEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventSerializationEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventSerializationEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventSerializationEvent.targetEventId == 88
        assert self.eventSerializationEvent.targetEventType == "updatedEvent"
        assert self.eventSerializationEvent.targetEventName == "updated name"
        assert self.eventSerializationEvent.targetEventCode == 204
        assert self.eventSerializationEvent.targetId == 43
        assert self.eventSerializationEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventSerializationEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventSerializationEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventSerializationEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventSerializationEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventSerializationEvent, attrName, new=badValue):
                assert self.eventSerializationEvent.check_attributes_conformity() == False
                assert self.eventSerializationEvent.to_dict() == {}
                assert str(self.eventSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventSerializationEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventSerializationEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventSerializationEvent(
            serializationFormat="json_identity",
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
            eventType="eventSerializationEvent_identity",
            event="event serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventSerializationEvent_identity",
            description="instance of event serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event serialization event_identity",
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
                EventSerializationEvent.__init_from_dict__(instance.to_dict()),
                EventSerializationEvent.__init_from_json__(instance.to_json()),
                EventSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
