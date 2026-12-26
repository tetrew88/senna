"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveResetted import *

class Test_eventTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the EventTimeToLiveResetted

            attribute:
                eventTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target event:
                    set_target_from_event
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventTimeToLiveResetted = EventTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="event time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTimeToLiveResetted, EventTimeToLiveResetted)
        assert isinstance(self.eventTimeToLiveResetted, EventTimeToLiveUpdated)
        assert isinstance(self.eventTimeToLiveResetted, EventLifeCycleEvent)
        assert isinstance(self.eventTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.eventTimeToLiveResetted, EventEvent)
        assert isinstance(self.eventTimeToLiveResetted, ClassEvent)
        assert isinstance(self.eventTimeToLiveResetted, Event)
        assert isinstance(self.eventTimeToLiveResetted, MainClass)
        assert isinstance(self.eventTimeToLiveResetted, Exception)

        assert self.eventTimeToLiveResetted.id == 1
        assert self.eventTimeToLiveResetted.oldTimeToLive == 120
        assert self.eventTimeToLiveResetted.newTimeToLive == 120
        assert self.eventTimeToLiveResetted.targetEventId == 100
        assert self.eventTimeToLiveResetted.targetEventType == "systemEvent"
        assert self.eventTimeToLiveResetted.targetEventName == "system boot"
        assert self.eventTimeToLiveResetted.targetEventCode == 201
        assert self.eventTimeToLiveResetted.targetId == 42
        assert self.eventTimeToLiveResetted.eventType == "eventLifeCycleEvent"
        assert self.eventTimeToLiveResetted.event == "event time to live resetted"
        assert self.eventTimeToLiveResetted.classType == "EventTimeToLiveResetted"
        assert self.eventTimeToLiveResetted.className == "EventTimeToLiveResetted"
        assert self.eventTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventLifeCycleEvent"
        assert defaultEvt.event == "event time to live resetted"
        assert defaultEvt.classType == "EventTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(EventTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(EventLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            EventTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            EventTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTimeToLiveResetted.to_dict()
        createdEvent = EventTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTimeToLiveResetted)
        assert isinstance(createdEvent, EventTimeToLiveUpdated)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTimeToLiveResetted.to_json()
        createdEvent = EventTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTimeToLiveResetted)
        assert isinstance(createdEvent, EventTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTimeToLiveResetted.to_bytes()
        createdEvent = EventTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTimeToLiveResetted)
        assert isinstance(createdEvent, EventTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = Event(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.eventTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.eventTimeToLiveResetted.targetId == 77
        assert self.eventTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.eventTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.eventTimeToLiveResetted.oldTimeToLive == 3600
        assert self.eventTimeToLiveResetted.newTimeToLive == 3600

        assert self.eventTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.eventTimeToLiveResetted._readOnly = True
        assert self.eventTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.eventTimeToLiveResetted._readOnly = False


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
            eventCode=202,
            timeToLive=3600
        )

        for setTarget in (self.eventTimeToLiveResetted.set_target_from_event, self.eventTimeToLiveResetted.set_target_from_instance):
            self.eventTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTimeToLiveResetted.targetId == 55
            assert self.eventTimeToLiveResetted.targetClassUuid == sourceEvent.uuid
            assert self.eventTimeToLiveResetted.targetClassName == "CustomEvent"
            assert self.eventTimeToLiveResetted.targetClassId == 12
            assert self.eventTimeToLiveResetted.targetClassCode == 0x120
            assert self.eventTimeToLiveResetted.targetEventId == 77
            assert self.eventTimeToLiveResetted.targetEventType == "customEvent"
            assert self.eventTimeToLiveResetted.targetEventName == "custom triggered"
            assert self.eventTimeToLiveResetted.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTimeToLiveResetted.targetId == 55
            assert self.eventTimeToLiveResetted.targetEventId == 77
            assert self.eventTimeToLiveResetted.oldTimeToLive == 3600
            assert self.eventTimeToLiveResetted.newTimeToLive == 3600

        self.eventTimeToLiveResetted.lock()
        assert self.eventTimeToLiveResetted.set_target_from_event(sourceEvent) == False
        assert self.eventTimeToLiveResetted.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTimeToLiveResetted.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTimeToLiveResetted.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTimeToLiveResetted.targetEventId == 88
        assert self.eventTimeToLiveResetted.targetEventType == "updatedEvent"
        assert self.eventTimeToLiveResetted.targetEventName == "updated name"
        assert self.eventTimeToLiveResetted.targetEventCode == 204
        assert self.eventTimeToLiveResetted.targetId == 43
        assert self.eventTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="event time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTimeToLiveResetted_identity",
            description="instance of event time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event time to live resetted event_identity",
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
                EventTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                EventTimeToLiveResetted.__init_from_json__(instance.to_json()),
                EventTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
