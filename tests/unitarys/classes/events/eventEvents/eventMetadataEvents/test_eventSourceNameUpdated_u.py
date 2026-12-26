"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventSourceNameUpdated import *

class Test_eventSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the EventSourceNameUpdated

            attribute:
                eventSourceNameUpdated: class to test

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
        self.eventSourceNameUpdated = EventSourceNameUpdated(
            id=1,
            metadataField="sourceName",
            modifiedKeys=[],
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
            eventType="eventMetadataEvent",
            event="event source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventSourceNameUpdated, EventSourceNameUpdated)
        assert isinstance(self.eventSourceNameUpdated, EventMetadataEvent)
        assert isinstance(self.eventSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.eventSourceNameUpdated, EventEvent)
        assert isinstance(self.eventSourceNameUpdated, ClassEvent)
        assert isinstance(self.eventSourceNameUpdated, Event)
        assert isinstance(self.eventSourceNameUpdated, MainClass)
        assert isinstance(self.eventSourceNameUpdated, Exception)

        assert self.eventSourceNameUpdated.id == 1
        assert self.eventSourceNameUpdated.metadataField == "sourceName"
        assert self.eventSourceNameUpdated.modifiedKeys == []
        assert self.eventSourceNameUpdated.targetEventId == 100
        assert self.eventSourceNameUpdated.targetEventType == "systemEvent"
        assert self.eventSourceNameUpdated.targetEventName == "system boot"
        assert self.eventSourceNameUpdated.targetEventCode == 201
        assert self.eventSourceNameUpdated.targetId == 42
        assert self.eventSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.eventSourceNameUpdated.eventType == "eventMetadataEvent"
        assert self.eventSourceNameUpdated.event == "event source name updated"
        assert self.eventSourceNameUpdated.classType == "EventSourceNameUpdated"
        assert self.eventSourceNameUpdated.className == "EventSourceNameUpdated"
        assert self.eventSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventMetadataEvent"
        assert defaultEvt.event == "event source name updated"
        assert defaultEvt.classType == "EventSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventSourceNameUpdated):
            raise defaultEvt
        with self.assertRaises(EventMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            EventSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            EventSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventSourceNameUpdated.to_dict()
        createdEvent = EventSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventSourceNameUpdated)
        assert isinstance(createdEvent, EventMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventSourceNameUpdated.to_json()
        createdEvent = EventSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventSourceNameUpdated)
        assert isinstance(createdEvent, EventMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventSourceNameUpdated.to_bytes()
        createdEvent = EventSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventSourceNameUpdated)
        assert isinstance(createdEvent, EventMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventSourceNameUpdated.set_target_from_event, self.eventSourceNameUpdated.set_target_from_instance):
            self.eventSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventSourceNameUpdated.targetId == 55
            assert self.eventSourceNameUpdated.targetClassUuid == sourceEvent.uuid
            assert self.eventSourceNameUpdated.targetClassName == "CustomEvent"
            assert self.eventSourceNameUpdated.targetClassId == 12
            assert self.eventSourceNameUpdated.targetClassCode == 0x120
            assert self.eventSourceNameUpdated.targetEventId == 77
            assert self.eventSourceNameUpdated.targetEventType == "customEvent"
            assert self.eventSourceNameUpdated.targetEventName == "custom triggered"
            assert self.eventSourceNameUpdated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventSourceNameUpdated.targetId == 55
            assert self.eventSourceNameUpdated.targetEventId == 77

        self.eventSourceNameUpdated.lock()
        assert self.eventSourceNameUpdated.set_target_from_event(sourceEvent) == False
        assert self.eventSourceNameUpdated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventSourceNameUpdated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventSourceNameUpdated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventSourceNameUpdated.targetEventId == 88
        assert self.eventSourceNameUpdated.targetEventType == "updatedEvent"
        assert self.eventSourceNameUpdated.targetEventName == "updated name"
        assert self.eventSourceNameUpdated.targetEventCode == 204
        assert self.eventSourceNameUpdated.targetId == 43
        assert self.eventSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            eventType="eventMetadataEvent_identity",
            event="event source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventSourceNameUpdated_identity",
            description="instance of event source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event source name updated event_identity",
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
                EventSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                EventSourceNameUpdated.__init_from_json__(instance.to_json()),
                EventSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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
