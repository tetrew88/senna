"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventPriorityChanged import *

class Test_eventPriorityChanged_u(unittest.TestCase):
    """
        testing class of the EventPriorityChanged

            attribute:
                eventPriorityChanged: class to test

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
        self.eventPriorityChanged = EventPriorityChanged(
            id=1,
            stateName="priority",
            oldState="0",
            newState="3",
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
            eventType="eventStateEvent",
            event="event priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventPriorityChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventPriorityChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventPriorityChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventPriorityChanged, EventPriorityChanged)
        assert isinstance(self.eventPriorityChanged, EventStateChanged)
        assert isinstance(self.eventPriorityChanged, EventStateEvent)
        assert isinstance(self.eventPriorityChanged, ClassStateEvent)
        assert isinstance(self.eventPriorityChanged, EventEvent)
        assert isinstance(self.eventPriorityChanged, ClassEvent)
        assert isinstance(self.eventPriorityChanged, Event)
        assert isinstance(self.eventPriorityChanged, MainClass)
        assert isinstance(self.eventPriorityChanged, Exception)

        assert self.eventPriorityChanged.id == 1
        assert self.eventPriorityChanged.stateName == "priority"
        assert self.eventPriorityChanged.oldState == "0"
        assert self.eventPriorityChanged.newState == "3"
        assert self.eventPriorityChanged.targetEventId == 100
        assert self.eventPriorityChanged.targetEventType == "systemEvent"
        assert self.eventPriorityChanged.targetEventName == "system boot"
        assert self.eventPriorityChanged.targetEventCode == 201
        assert self.eventPriorityChanged.targetId == 42
        assert self.eventPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.eventPriorityChanged.eventType == "eventStateEvent"
        assert self.eventPriorityChanged.event == "event priority changed"
        assert self.eventPriorityChanged.classType == "EventPriorityChanged"
        assert self.eventPriorityChanged.className == "EventPriorityChanged"
        assert self.eventPriorityChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventPriorityChanged(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "priority"
        assert defaultEvt.oldState == "0"
        assert defaultEvt.newState == "1"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventStateEvent"
        assert defaultEvt.event == "event priority changed"
        assert defaultEvt.classType == "EventPriorityChanged"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventPriorityChanged):
            raise defaultEvt
        with self.assertRaises(EventStateChanged):
            raise defaultEvt
        with self.assertRaises(EventStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventPriorityChanged(stateName=123)
        with self.assertRaises(TypeError):
            EventPriorityChanged(oldState=123)
        with self.assertRaises(TypeError):
            EventPriorityChanged(newState=123)
        with self.assertRaises(TypeError):
            EventPriorityChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventPriorityChanged.to_dict()
        createdEvent = EventPriorityChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventPriorityChanged)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "priority"
        assert createdEvent.oldState == "0"
        assert createdEvent.newState == "3"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventPriorityChanged.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventPriorityChanged.to_json()
        createdEvent = EventPriorityChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventPriorityChanged)
        assert isinstance(createdEvent, EventStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventPriorityChanged.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventPriorityChanged.to_bytes()
        createdEvent = EventPriorityChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventPriorityChanged)
        assert isinstance(createdEvent, EventStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventPriorityChanged.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventPriorityChanged.set_target_from_event, self.eventPriorityChanged.set_target_from_instance):
            self.eventPriorityChanged.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventPriorityChanged.targetId == 55
            assert self.eventPriorityChanged.targetClassUuid == sourceEvent.uuid
            assert self.eventPriorityChanged.targetClassName == "CustomEvent"
            assert self.eventPriorityChanged.targetClassId == 12
            assert self.eventPriorityChanged.targetClassCode == 0x120
            assert self.eventPriorityChanged.targetEventId == 77
            assert self.eventPriorityChanged.targetEventType == "customEvent"
            assert self.eventPriorityChanged.targetEventName == "custom triggered"
            assert self.eventPriorityChanged.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventPriorityChanged.targetId == 55
            assert self.eventPriorityChanged.targetEventId == 77

        self.eventPriorityChanged.lock()
        assert self.eventPriorityChanged.set_target_from_event(sourceEvent) == False
        assert self.eventPriorityChanged.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventPriorityChanged.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventPriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventPriorityChanged.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventPriorityChanged.targetEventId == 88
        assert self.eventPriorityChanged.targetEventType == "updatedEvent"
        assert self.eventPriorityChanged.targetEventName == "updated name"
        assert self.eventPriorityChanged.targetEventCode == 204
        assert self.eventPriorityChanged.targetId == 43
        assert self.eventPriorityChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventPriorityChanged(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            eventType="eventStateEvent_identity",
            event="event priority changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventPriorityChanged_identity",
            description="instance of event priority changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventPriorityChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event priority changed event_identity",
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
                EventPriorityChanged.__init_from_dict__(instance.to_dict()),
                EventPriorityChanged.__init_from_json__(instance.to_json()),
                EventPriorityChanged.__init_from_bytes__(instance.to_bytes())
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
