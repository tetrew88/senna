"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventLifeCycleEvent import *

class Test_eventLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the EventLifeCycleEvent

            attribute:
                eventLifeCycleEvent: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventLifeCycleEvent = EventLifeCycleEvent(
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
            eventType="eventLifeCycleEvent",
            event="event life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventLifeCycleEvent, EventLifeCycleEvent)
        assert isinstance(self.eventLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.eventLifeCycleEvent, EventEvent)
        assert isinstance(self.eventLifeCycleEvent, ClassEvent)
        assert isinstance(self.eventLifeCycleEvent, Event)
        assert isinstance(self.eventLifeCycleEvent, MainClass)
        assert isinstance(self.eventLifeCycleEvent, Exception)

        assert self.eventLifeCycleEvent.id == 1
        assert self.eventLifeCycleEvent.targetEventId == 100
        assert self.eventLifeCycleEvent.targetEventType == "systemEvent"
        assert self.eventLifeCycleEvent.targetEventName == "system boot"
        assert self.eventLifeCycleEvent.targetEventCode == 201
        assert self.eventLifeCycleEvent.targetId == 42
        assert self.eventLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventLifeCycleEvent.targetClassName == "TestTargetEvent"
        assert self.eventLifeCycleEvent.targetClassId == 10
        assert self.eventLifeCycleEvent.targetClassCode == 0x100
        assert self.eventLifeCycleEvent.eventType == "eventLifeCycleEvent"
        assert self.eventLifeCycleEvent.event == "event life cycle event"
        assert self.eventLifeCycleEvent.classType == "EventLifeCycleEvent"
        assert self.eventLifeCycleEvent.className == "EventLifeCycleEvent"
        assert self.eventLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "eventLifeCycleEvent"
        assert defaultEvent.event == "event life cycle event"
        assert defaultEvent.classType == "EventLifeCycleEvent"
        assert defaultEvent.className == "EventLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            EventLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            EventLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventLifeCycleEvent.to_dict()
        createdEvent = EventLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "eventLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventLifeCycleEvent.to_json()
        createdEvent = EventLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.eventLifeCycleEvent.id
        assert createdEvent.targetId == self.eventLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventLifeCycleEvent.to_bytes()
        createdEvent = EventLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.eventLifeCycleEvent.id
        assert createdEvent.targetId == self.eventLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventLifeCycleEvent.set_target_from_event, self.eventLifeCycleEvent.set_target_from_instance):
            self.eventLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventLifeCycleEvent.targetId == 55
            assert self.eventLifeCycleEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventLifeCycleEvent.targetClassName == "CustomEvent"
            assert self.eventLifeCycleEvent.targetClassId == 12
            assert self.eventLifeCycleEvent.targetClassCode == 0x120
            assert self.eventLifeCycleEvent.targetEventId == 77
            assert self.eventLifeCycleEvent.targetEventType == "customEvent"
            assert self.eventLifeCycleEvent.targetEventName == "custom triggered"
            assert self.eventLifeCycleEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventLifeCycleEvent.targetId == 55
            assert self.eventLifeCycleEvent.targetEventId == 77

        self.eventLifeCycleEvent.lock()
        assert self.eventLifeCycleEvent.set_target_from_event(sourceEvent) == False
        assert self.eventLifeCycleEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventLifeCycleEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventLifeCycleEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventLifeCycleEvent.targetEventId == 88
        assert self.eventLifeCycleEvent.targetEventType == "updatedEvent"
        assert self.eventLifeCycleEvent.targetEventName == "updated name"
        assert self.eventLifeCycleEvent.targetEventCode == 204
        assert self.eventLifeCycleEvent.targetId == 43
        assert self.eventLifeCycleEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventLifeCycleEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventLifeCycleEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventLifeCycleEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventLifeCycleEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventLifeCycleEvent, attrName, new=badValue):
                assert self.eventLifeCycleEvent.check_attributes_conformity() == False
                assert self.eventLifeCycleEvent.to_dict() == {}
                assert str(self.eventLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventLifeCycleEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventLifeCycleEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventLifeCycleEvent(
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
            eventType="eventLifeCycleEvent_identity",
            event="event life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventLifeCycleEvent_identity",
            description="instance of event life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event life cycle event_identity",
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
                EventLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                EventLifeCycleEvent.__init_from_json__(instance.to_json()),
                EventLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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
