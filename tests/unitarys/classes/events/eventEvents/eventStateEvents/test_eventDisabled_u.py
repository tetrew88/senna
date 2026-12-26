"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventDisabled import *

class Test_eventDisabled_u(unittest.TestCase):
    """
        testing class of the EventDisabled

            attribute:
                eventDisabled: class to test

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
        self.eventDisabled = EventDisabled(
            id=1,
            stateName="isActive",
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
            eventType="eventDisabled",
            event="event disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventDisabled, EventDisabled)
        assert isinstance(self.eventDisabled, EventStateChanged)
        assert isinstance(self.eventDisabled, EventStateEvent)
        assert isinstance(self.eventDisabled, ClassStateEvent)
        assert isinstance(self.eventDisabled, EventEvent)
        assert isinstance(self.eventDisabled, ClassEvent)
        assert isinstance(self.eventDisabled, Event)
        assert isinstance(self.eventDisabled, MainClass)
        assert isinstance(self.eventDisabled, Exception)

        assert self.eventDisabled.id == 1
        assert self.eventDisabled.stateName == "isActive"
        assert self.eventDisabled.oldState == "True"
        assert self.eventDisabled.newState == "False"
        assert self.eventDisabled.targetEventId == 100
        assert self.eventDisabled.targetEventType == "systemEvent"
        assert self.eventDisabled.targetEventName == "system boot"
        assert self.eventDisabled.targetEventCode == 201
        assert self.eventDisabled.targetId == 42
        assert self.eventDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.eventDisabled.targetClassName == "TestTargetEvent"
        assert self.eventDisabled.targetClassId == 10
        assert self.eventDisabled.targetClassCode == 0x100
        assert self.eventDisabled.eventType == "eventDisabled"
        assert self.eventDisabled.event == "event disabled"
        assert self.eventDisabled.classType == "EventDisabled"
        assert self.eventDisabled.className == "EventDisabled"
        assert self.eventDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventDisabled = EventDisabled(readOnly=False)
        assert defaultEventDisabled.id == 0
        assert defaultEventDisabled.stateName == "isActive"
        assert defaultEventDisabled.oldState == "True"
        assert defaultEventDisabled.newState == "False"
        assert defaultEventDisabled.targetId == 0
        assert defaultEventDisabled.targetClassUuid == ""
        assert defaultEventDisabled.eventType == "eventStateEvent"
        assert defaultEventDisabled.event == "event disabled"
        assert defaultEventDisabled.classType == "EventDisabled"
        assert defaultEventDisabled.className == "EventDisabled"
        assert defaultEventDisabled.isConform == True

        with self.assertRaises(EventDisabled):
            raise defaultEventDisabled
        with self.assertRaises(EventStateChanged):
            raise defaultEventDisabled
        with self.assertRaises(EventStateEvent):
            raise defaultEventDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultEventDisabled
        with self.assertRaises(EventEvent):
            raise defaultEventDisabled
        with self.assertRaises(ClassEvent):
            raise defaultEventDisabled
        with self.assertRaises(Event):
            raise defaultEventDisabled

        with self.assertRaises(TypeError):
            EventDisabled(stateName=123)
        with self.assertRaises(TypeError):
            EventDisabled(oldState=123)
        with self.assertRaises(TypeError):
            EventDisabled(newState=123)
        with self.assertRaises(TypeError):
            EventDisabled(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventDisabled.to_dict()
        createdEvent = EventDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventDisabled)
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
        assert createdEvent.eventType == "eventDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventDisabled.to_json()
        createdEvent = EventDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventDisabled)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventDisabled.id
        assert createdEvent.stateName == self.eventDisabled.stateName
        assert createdEvent.oldState == self.eventDisabled.oldState
        assert createdEvent.newState == self.eventDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventDisabled.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventDisabled.to_bytes()
        createdEvent = EventDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventDisabled)
        assert isinstance(createdEvent, EventStateChanged)
        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.id == self.eventDisabled.id
        assert createdEvent.stateName == self.eventDisabled.stateName
        assert createdEvent.oldState == self.eventDisabled.oldState
        assert createdEvent.newState == self.eventDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventDisabled.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventDisabled.set_target_from_event, self.eventDisabled.set_target_from_instance):
            self.eventDisabled.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventDisabled.targetId == 55
            assert self.eventDisabled.targetClassUuid == sourceEvent.uuid
            assert self.eventDisabled.targetClassName == "CustomEvent"
            assert self.eventDisabled.targetClassId == 12
            assert self.eventDisabled.targetClassCode == 0x120
            assert self.eventDisabled.targetEventId == 77
            assert self.eventDisabled.targetEventType == "customEvent"
            assert self.eventDisabled.targetEventName == "custom triggered"
            assert self.eventDisabled.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventDisabled.targetId == 55
            assert self.eventDisabled.targetEventId == 77

        self.eventDisabled.lock()
        assert self.eventDisabled.set_target_from_event(sourceEvent) == False
        assert self.eventDisabled.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventDisabled.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventDisabled.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventDisabled.targetEventId == 88
        assert self.eventDisabled.targetEventType == "updatedEvent"
        assert self.eventDisabled.targetEventName == "updated name"
        assert self.eventDisabled.targetEventCode == 204
        assert self.eventDisabled.targetId == 43
        assert self.eventDisabled.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDisabled(
            stateName="isActive_identity",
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
            event="event disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDisabled_identity",
            description="instance of event disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event disabled event_identity",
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
                EventDisabled.__init_from_dict__(instance.to_dict()),
                EventDisabled.__init_from_json__(instance.to_json()),
                EventDisabled.__init_from_bytes__(instance.to_bytes())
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
