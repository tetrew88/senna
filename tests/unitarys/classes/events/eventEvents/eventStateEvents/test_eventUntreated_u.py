"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUntreated import *

class Test_eventUntreated_u(unittest.TestCase):
    """
        testing class of the EventUntreated

            attribute:
                eventUntreated: class to test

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
        self.eventUntreated = EventUntreated(
            id=1,
            stateName="processed",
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
            eventType="eventUntreated",
            event="event untreated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventUntreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventUntreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventUntreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventUntreated, EventUntreated)
        assert isinstance(self.eventUntreated, EventStateChanged)
        assert isinstance(self.eventUntreated, EventStateEvent)
        assert isinstance(self.eventUntreated, ClassStateEvent)
        assert isinstance(self.eventUntreated, EventEvent)
        assert isinstance(self.eventUntreated, ClassEvent)
        assert isinstance(self.eventUntreated, Event)
        assert isinstance(self.eventUntreated, MainClass)
        assert isinstance(self.eventUntreated, Exception)

        assert self.eventUntreated.id == 1
        assert self.eventUntreated.stateName == "processed"
        assert self.eventUntreated.oldState == "True"
        assert self.eventUntreated.newState == "False"
        assert self.eventUntreated.targetEventId == 100
        assert self.eventUntreated.targetEventType == "systemEvent"
        assert self.eventUntreated.targetEventName == "system boot"
        assert self.eventUntreated.targetEventCode == 201
        assert self.eventUntreated.targetId == 42
        assert self.eventUntreated.targetClassUuid == "test-target-uuid-1234"
        assert self.eventUntreated.targetClassName == "TestTargetEvent"
        assert self.eventUntreated.targetClassId == 10
        assert self.eventUntreated.targetClassCode == 0x100
        assert self.eventUntreated.eventType == "eventUntreated"
        assert self.eventUntreated.event == "event untreated"
        assert self.eventUntreated.classType == "EventUntreated"
        assert self.eventUntreated.className == "EventUntreated"
        assert self.eventUntreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventUntreated = EventUntreated(readOnly=False)
        assert defaultEventUntreated.id == 0
        assert defaultEventUntreated.stateName == "processed"
        assert defaultEventUntreated.oldState == "True"
        assert defaultEventUntreated.newState == "False"
        assert defaultEventUntreated.targetId == 0
        assert defaultEventUntreated.targetClassUuid == ""
        assert defaultEventUntreated.eventType == "eventStateEvent"
        assert defaultEventUntreated.event == "event untreated"
        assert defaultEventUntreated.classType == "EventUntreated"
        assert defaultEventUntreated.className == "EventUntreated"
        assert defaultEventUntreated.isConform == True

        with self.assertRaises(EventUntreated):
            raise defaultEventUntreated
        with self.assertRaises(EventStateChanged):
            raise defaultEventUntreated
        with self.assertRaises(EventStateEvent):
            raise defaultEventUntreated
        with self.assertRaises(ClassStateEvent):
            raise defaultEventUntreated
        with self.assertRaises(EventEvent):
            raise defaultEventUntreated
        with self.assertRaises(ClassEvent):
            raise defaultEventUntreated
        with self.assertRaises(Event):
            raise defaultEventUntreated

        with self.assertRaises(TypeError):
            EventUntreated(stateName=123)
        with self.assertRaises(TypeError):
            EventUntreated(oldState=123)
        with self.assertRaises(TypeError):
            EventUntreated(newState=123)
        with self.assertRaises(TypeError):
            EventUntreated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventUntreated.to_dict()
        createdEvent = EventUntreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventUntreated)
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
        assert createdEvent.eventType == "eventUntreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUntreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventUntreated.__init_from_dict__({"stateName": "processed"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventUntreated.to_json()
        createdEvent = EventUntreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventUntreated)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventUntreated.id
        assert createdEvent.stateName == self.eventUntreated.stateName
        assert createdEvent.oldState == self.eventUntreated.oldState
        assert createdEvent.newState == self.eventUntreated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUntreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventUntreated.__init_from_json__(json.dumps({"stateName": "processed"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventUntreated.to_bytes()
        createdEvent = EventUntreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventUntreated)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventUntreated.id
        assert createdEvent.stateName == self.eventUntreated.stateName
        assert createdEvent.oldState == self.eventUntreated.oldState
        assert createdEvent.newState == self.eventUntreated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUntreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventUntreated.__init_from_bytes__(json.dumps({"stateName": "processed"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventUntreated.set_target_from_event, self.eventUntreated.set_target_from_instance):
            self.eventUntreated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventUntreated.targetId == 55
            assert self.eventUntreated.targetClassUuid == sourceEvent.uuid
            assert self.eventUntreated.targetClassName == "CustomEvent"
            assert self.eventUntreated.targetClassId == 12
            assert self.eventUntreated.targetClassCode == 0x120
            assert self.eventUntreated.targetEventId == 77
            assert self.eventUntreated.targetEventType == "customEvent"
            assert self.eventUntreated.targetEventName == "custom triggered"
            assert self.eventUntreated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventUntreated.targetId == 55
            assert self.eventUntreated.targetEventId == 77

        self.eventUntreated.lock()
        assert self.eventUntreated.set_target_from_event(sourceEvent) == False
        assert self.eventUntreated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventUntreated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventUntreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventUntreated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventUntreated.targetEventId == 88
        assert self.eventUntreated.targetEventType == "updatedEvent"
        assert self.eventUntreated.targetEventName == "updated name"
        assert self.eventUntreated.targetEventCode == 204
        assert self.eventUntreated.targetId == 43
        assert self.eventUntreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventUntreated(
            stateName="processed_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="event untreated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventUntreated_identity",
            description="instance of event untreated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventUntreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event untreated event_identity",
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
                EventUntreated.__init_from_dict__(instance.to_dict()),
                EventUntreated.__init_from_json__(instance.to_json()),
                EventUntreated.__init_from_bytes__(instance.to_bytes())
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
