"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventTreated import *

class Test_eventTreated_u(unittest.TestCase):
    """
        testing class of the EventTreated

            attribute:
                eventTreated: class to test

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
        self.eventTreated = EventTreated(
            id=1,
            stateName="processed",
            oldState="False",
            newState="True",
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
            eventType="eventTreated",
            event="event treated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTreated, EventTreated)
        assert isinstance(self.eventTreated, EventStateChanged)
        assert isinstance(self.eventTreated, EventStateEvent)
        assert isinstance(self.eventTreated, ClassStateEvent)
        assert isinstance(self.eventTreated, EventEvent)
        assert isinstance(self.eventTreated, ClassEvent)
        assert isinstance(self.eventTreated, Event)
        assert isinstance(self.eventTreated, MainClass)
        assert isinstance(self.eventTreated, Exception)

        assert self.eventTreated.id == 1
        assert self.eventTreated.stateName == "processed"
        assert self.eventTreated.oldState == "False"
        assert self.eventTreated.newState == "True"
        assert self.eventTreated.targetEventId == 100
        assert self.eventTreated.targetEventType == "systemEvent"
        assert self.eventTreated.targetEventName == "system boot"
        assert self.eventTreated.targetEventCode == 201
        assert self.eventTreated.targetId == 42
        assert self.eventTreated.targetClassUuid == "test-target-uuid-1234"
        assert self.eventTreated.targetClassName == "TestTargetEvent"
        assert self.eventTreated.targetClassId == 10
        assert self.eventTreated.targetClassCode == 0x100
        assert self.eventTreated.eventType == "eventTreated"
        assert self.eventTreated.event == "event treated"
        assert self.eventTreated.classType == "EventTreated"
        assert self.eventTreated.className == "EventTreated"
        assert self.eventTreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventTreated = EventTreated(readOnly=False)
        assert defaultEventTreated.id == 0
        assert defaultEventTreated.stateName == "processed"
        assert defaultEventTreated.oldState == "False"
        assert defaultEventTreated.newState == "True"
        assert defaultEventTreated.targetId == 0
        assert defaultEventTreated.targetClassUuid == ""
        assert defaultEventTreated.eventType == "eventStateEvent"
        assert defaultEventTreated.event == "event treated"
        assert defaultEventTreated.classType == "EventTreated"
        assert defaultEventTreated.className == "EventTreated"
        assert defaultEventTreated.isConform == True

        with self.assertRaises(EventTreated):
            raise defaultEventTreated
        with self.assertRaises(EventStateChanged):
            raise defaultEventTreated
        with self.assertRaises(EventStateEvent):
            raise defaultEventTreated
        with self.assertRaises(ClassStateEvent):
            raise defaultEventTreated
        with self.assertRaises(EventEvent):
            raise defaultEventTreated
        with self.assertRaises(ClassEvent):
            raise defaultEventTreated
        with self.assertRaises(Event):
            raise defaultEventTreated

        with self.assertRaises(TypeError):
            EventTreated(stateName=123)
        with self.assertRaises(TypeError):
            EventTreated(oldState=123)
        with self.assertRaises(TypeError):
            EventTreated(newState=123)
        with self.assertRaises(TypeError):
            EventTreated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTreated.to_dict()
        createdEvent = EventTreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTreated)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "eventTreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventTreated.__init_from_dict__({"stateName": "processed"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTreated.to_json()
        createdEvent = EventTreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTreated)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventTreated.id
        assert createdEvent.stateName == self.eventTreated.stateName
        assert createdEvent.oldState == self.eventTreated.oldState
        assert createdEvent.newState == self.eventTreated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventTreated.__init_from_json__(json.dumps({"stateName": "processed"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTreated.to_bytes()
        createdEvent = EventTreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTreated)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventTreated.id
        assert createdEvent.stateName == self.eventTreated.stateName
        assert createdEvent.oldState == self.eventTreated.oldState
        assert createdEvent.newState == self.eventTreated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventTreated.__init_from_bytes__(json.dumps({"stateName": "processed"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventTreated.set_target_from_event, self.eventTreated.set_target_from_instance):
            self.eventTreated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTreated.targetId == 55
            assert self.eventTreated.targetClassUuid == sourceEvent.uuid
            assert self.eventTreated.targetClassName == "CustomEvent"
            assert self.eventTreated.targetClassId == 12
            assert self.eventTreated.targetClassCode == 0x120
            assert self.eventTreated.targetEventId == 77
            assert self.eventTreated.targetEventType == "customEvent"
            assert self.eventTreated.targetEventName == "custom triggered"
            assert self.eventTreated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTreated.targetId == 55
            assert self.eventTreated.targetEventId == 77

        self.eventTreated.lock()
        assert self.eventTreated.set_target_from_event(sourceEvent) == False
        assert self.eventTreated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTreated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTreated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTreated.targetEventId == 88
        assert self.eventTreated.targetEventType == "updatedEvent"
        assert self.eventTreated.targetEventName == "updated name"
        assert self.eventTreated.targetEventCode == 204
        assert self.eventTreated.targetId == 43
        assert self.eventTreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTreated(
            stateName="processed_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="event treated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTreated_identity",
            description="instance of event treated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event treated event_identity",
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
                EventTreated.__init_from_dict__(instance.to_dict()),
                EventTreated.__init_from_json__(instance.to_json()),
                EventTreated.__init_from_bytes__(instance.to_bytes())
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
