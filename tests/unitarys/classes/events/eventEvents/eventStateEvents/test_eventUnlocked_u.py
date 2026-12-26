"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUnlocked import *

class Test_eventUnlocked_u(unittest.TestCase):
    """
        testing class of the EventUnlocked

            attribute:
                eventUnlocked: class to test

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
        self.eventUnlocked = EventUnlocked(
            id=1,
            stateName="readOnly",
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
            eventType="eventUnlocked",
            event="event unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventUnlocked, EventUnlocked)
        assert isinstance(self.eventUnlocked, EventStateChanged)
        assert isinstance(self.eventUnlocked, EventStateEvent)
        assert isinstance(self.eventUnlocked, ClassStateEvent)
        assert isinstance(self.eventUnlocked, EventEvent)
        assert isinstance(self.eventUnlocked, ClassEvent)
        assert isinstance(self.eventUnlocked, Event)
        assert isinstance(self.eventUnlocked, MainClass)
        assert isinstance(self.eventUnlocked, Exception)

        assert self.eventUnlocked.id == 1
        assert self.eventUnlocked.stateName == "readOnly"
        assert self.eventUnlocked.oldState == "True"
        assert self.eventUnlocked.newState == "False"
        assert self.eventUnlocked.targetEventId == 100
        assert self.eventUnlocked.targetEventType == "systemEvent"
        assert self.eventUnlocked.targetEventName == "system boot"
        assert self.eventUnlocked.targetEventCode == 201
        assert self.eventUnlocked.targetId == 42
        assert self.eventUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.eventUnlocked.targetClassName == "TestTargetEvent"
        assert self.eventUnlocked.targetClassId == 10
        assert self.eventUnlocked.targetClassCode == 0x100
        assert self.eventUnlocked.eventType == "eventUnlocked"
        assert self.eventUnlocked.event == "event unlocked"
        assert self.eventUnlocked.classType == "EventUnlocked"
        assert self.eventUnlocked.className == "EventUnlocked"
        assert self.eventUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventUnlocked = EventUnlocked(readOnly=False)
        assert defaultEventUnlocked.id == 0
        assert defaultEventUnlocked.stateName == "readOnly"
        assert defaultEventUnlocked.oldState == "True"
        assert defaultEventUnlocked.newState == "False"
        assert defaultEventUnlocked.targetId == 0
        assert defaultEventUnlocked.targetClassUuid == ""
        assert defaultEventUnlocked.eventType == "eventStateEvent"
        assert defaultEventUnlocked.event == "event unlocked"
        assert defaultEventUnlocked.classType == "EventUnlocked"
        assert defaultEventUnlocked.className == "EventUnlocked"
        assert defaultEventUnlocked.isConform == True

        with self.assertRaises(EventUnlocked):
            raise defaultEventUnlocked
        with self.assertRaises(EventStateChanged):
            raise defaultEventUnlocked
        with self.assertRaises(EventStateEvent):
            raise defaultEventUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultEventUnlocked
        with self.assertRaises(EventEvent):
            raise defaultEventUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultEventUnlocked
        with self.assertRaises(Event):
            raise defaultEventUnlocked

        with self.assertRaises(TypeError):
            EventUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            EventUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            EventUnlocked(newState=123)
        with self.assertRaises(TypeError):
            EventUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventUnlocked.to_dict()
        createdEvent = EventUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventUnlocked)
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
        assert createdEvent.eventType == "eventUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventUnlocked.to_json()
        createdEvent = EventUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventUnlocked)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventUnlocked.id
        assert createdEvent.stateName == self.eventUnlocked.stateName
        assert createdEvent.oldState == self.eventUnlocked.oldState
        assert createdEvent.newState == self.eventUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventUnlocked.to_bytes()
        createdEvent = EventUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventUnlocked)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventUnlocked.id
        assert createdEvent.stateName == self.eventUnlocked.stateName
        assert createdEvent.oldState == self.eventUnlocked.oldState
        assert createdEvent.newState == self.eventUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventUnlocked.set_target_from_event, self.eventUnlocked.set_target_from_instance):
            self.eventUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventUnlocked.targetId == 55
            assert self.eventUnlocked.targetClassUuid == sourceEvent.uuid
            assert self.eventUnlocked.targetClassName == "CustomEvent"
            assert self.eventUnlocked.targetClassId == 12
            assert self.eventUnlocked.targetClassCode == 0x120
            assert self.eventUnlocked.targetEventId == 77
            assert self.eventUnlocked.targetEventType == "customEvent"
            assert self.eventUnlocked.targetEventName == "custom triggered"
            assert self.eventUnlocked.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventUnlocked.targetId == 55
            assert self.eventUnlocked.targetEventId == 77

        self.eventUnlocked.lock()
        assert self.eventUnlocked.set_target_from_event(sourceEvent) == False
        assert self.eventUnlocked.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventUnlocked.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventUnlocked.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventUnlocked.targetEventId == 88
        assert self.eventUnlocked.targetEventType == "updatedEvent"
        assert self.eventUnlocked.targetEventName == "updated name"
        assert self.eventUnlocked.targetEventCode == 204
        assert self.eventUnlocked.targetId == 43
        assert self.eventUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventUnlocked(
            stateName="readOnly_identity",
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
            event="event unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventUnlocked_identity",
            description="instance of event unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event unlocked event_identity",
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
                EventUnlocked.__init_from_dict__(instance.to_dict()),
                EventUnlocked.__init_from_json__(instance.to_json()),
                EventUnlocked.__init_from_bytes__(instance.to_bytes())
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
