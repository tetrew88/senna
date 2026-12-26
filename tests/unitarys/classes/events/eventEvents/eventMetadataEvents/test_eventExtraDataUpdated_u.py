"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventExtraDataUpdated import *

class Test_eventExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the EventExtraDataUpdated

            attribute:
                eventExtraDataUpdated: class to test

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
        self.eventExtraDataUpdated = EventExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="event extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventExtraDataUpdated, EventExtraDataUpdated)
        assert isinstance(self.eventExtraDataUpdated, EventMetadataEvent)
        assert isinstance(self.eventExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.eventExtraDataUpdated, EventEvent)
        assert isinstance(self.eventExtraDataUpdated, ClassEvent)
        assert isinstance(self.eventExtraDataUpdated, Event)
        assert isinstance(self.eventExtraDataUpdated, MainClass)
        assert isinstance(self.eventExtraDataUpdated, Exception)

        assert self.eventExtraDataUpdated.id == 1
        assert self.eventExtraDataUpdated.metadataField == "extraData"
        assert self.eventExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.eventExtraDataUpdated.targetEventId == 100
        assert self.eventExtraDataUpdated.targetEventType == "systemEvent"
        assert self.eventExtraDataUpdated.targetEventName == "system boot"
        assert self.eventExtraDataUpdated.targetEventCode == 201
        assert self.eventExtraDataUpdated.targetId == 42
        assert self.eventExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.eventExtraDataUpdated.targetClassName == "TestTargetEvent"
        assert self.eventExtraDataUpdated.targetClassId == 10
        assert self.eventExtraDataUpdated.targetClassCode == 0x100
        assert self.eventExtraDataUpdated.eventType == "eventMetadataEvent"
        assert self.eventExtraDataUpdated.event == "event extra data updated"
        assert self.eventExtraDataUpdated.classType == "EventExtraDataUpdated"
        assert self.eventExtraDataUpdated.className == "EventExtraDataUpdated"
        assert self.eventExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "eventMetadataEvent"
        assert defaultEvt.event == "event extra data updated"
        assert defaultEvt.classType == "EventExtraDataUpdated"
        assert defaultEvt.className == "EventExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventExtraDataUpdated):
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
            EventExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            EventExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            EventExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventExtraDataUpdated.to_dict()
        createdEvent = EventExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventExtraDataUpdated)
        assert isinstance(createdEvent, EventMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "eventMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventExtraDataUpdated.to_json()
        createdEvent = EventExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventExtraDataUpdated)
        assert isinstance(createdEvent, EventMetadataEvent)
        assert createdEvent.id == self.eventExtraDataUpdated.id
        assert createdEvent.metadataField == self.eventExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.eventExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventExtraDataUpdated.to_bytes()
        createdEvent = EventExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventExtraDataUpdated)
        assert isinstance(createdEvent, EventMetadataEvent)
        assert createdEvent.id == self.eventExtraDataUpdated.id
        assert createdEvent.metadataField == self.eventExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.eventExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.eventExtraDataUpdated.set_target_from_event, self.eventExtraDataUpdated.set_target_from_instance):
            self.eventExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventExtraDataUpdated.targetId == 55
            assert self.eventExtraDataUpdated.targetClassUuid == sourceEvent.uuid
            assert self.eventExtraDataUpdated.targetClassName == "CustomEvent"
            assert self.eventExtraDataUpdated.targetClassId == 12
            assert self.eventExtraDataUpdated.targetClassCode == 0x120
            assert self.eventExtraDataUpdated.targetEventId == 77
            assert self.eventExtraDataUpdated.targetEventType == "customEvent"
            assert self.eventExtraDataUpdated.targetEventName == "custom triggered"
            assert self.eventExtraDataUpdated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventExtraDataUpdated.targetId == 55
            assert self.eventExtraDataUpdated.targetEventId == 77

        self.eventExtraDataUpdated.lock()
        assert self.eventExtraDataUpdated.set_target_from_event(sourceEvent) == False
        assert self.eventExtraDataUpdated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventExtraDataUpdated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventExtraDataUpdated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventExtraDataUpdated.targetEventId == 88
        assert self.eventExtraDataUpdated.targetEventType == "updatedEvent"
        assert self.eventExtraDataUpdated.targetEventName == "updated name"
        assert self.eventExtraDataUpdated.targetEventCode == 204
        assert self.eventExtraDataUpdated.targetId == 43
        assert self.eventExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            event="event extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventExtraDataUpdated_identity",
            description="instance of event extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event extra data updated event_identity",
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
                EventExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                EventExtraDataUpdated.__init_from_json__(instance.to_json()),
                EventExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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
