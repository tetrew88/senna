"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventTimeToLiveUpdated import *

class Test_eventTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the EventTimeToLiveUpdated

            attribute:
                eventTimeToLiveUpdated: class to test

            test list:
                class conformity
                creation

                properties:
                    oldTimeToLive
                    newTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_oldTimeToLive_conformity
                        check_newTimeToLive_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventTimeToLiveUpdated = EventTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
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
            event="event time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTimeToLiveUpdated, EventTimeToLiveUpdated)
        assert isinstance(self.eventTimeToLiveUpdated, EventLifeCycleEvent)
        assert isinstance(self.eventTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.eventTimeToLiveUpdated, EventEvent)
        assert isinstance(self.eventTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.eventTimeToLiveUpdated, Event)
        assert isinstance(self.eventTimeToLiveUpdated, MainClass)
        assert isinstance(self.eventTimeToLiveUpdated, Exception)

        assert self.eventTimeToLiveUpdated.id == 1
        assert self.eventTimeToLiveUpdated.oldTimeToLive == 60
        assert self.eventTimeToLiveUpdated.newTimeToLive == 300
        assert self.eventTimeToLiveUpdated.targetEventId == 100
        assert self.eventTimeToLiveUpdated.targetEventType == "systemEvent"
        assert self.eventTimeToLiveUpdated.targetEventName == "system boot"
        assert self.eventTimeToLiveUpdated.targetEventCode == 201
        assert self.eventTimeToLiveUpdated.targetId == 42
        assert self.eventTimeToLiveUpdated.eventType == "eventLifeCycleEvent"
        assert self.eventTimeToLiveUpdated.classType == "EventTimeToLiveUpdated"
        assert self.eventTimeToLiveUpdated.className == "EventTimeToLiveUpdated"
        assert self.eventTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventLifeCycleEvent"
        assert defaultEvt.event == "event time to live updated"
        assert defaultEvt.classType == "EventTimeToLiveUpdated"
        assert defaultEvt.isConform == True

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
            EventTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            EventTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            EventTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTimeToLiveUpdated.to_dict()
        createdEvent = EventTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTimeToLiveUpdated)
        assert isinstance(createdEvent, EventLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTimeToLiveUpdated.to_json()
        createdEvent = EventTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTimeToLiveUpdated.to_bytes()
        createdEvent = EventTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.eventTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.eventTimeToLiveUpdated.oldTimeToLive = 120
        assert self.eventTimeToLiveUpdated.oldTimeToLive == 120

        self.eventTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventTimeToLiveUpdated.oldTimeToLive = 240
        self.eventTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.eventTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.eventTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.eventTimeToLiveUpdated.newTimeToLive = 600
        assert self.eventTimeToLiveUpdated.newTimeToLive == 600

        self.eventTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventTimeToLiveUpdated.newTimeToLive = 900
        self.eventTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.eventTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.eventTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.eventTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.eventTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.eventTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.eventTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.eventTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(EventLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.eventTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.eventTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventTimeToLiveUpdated.update(updateData) == True
        assert self.eventTimeToLiveUpdated.id == 99
        assert self.eventTimeToLiveUpdated.oldTimeToLive == 100
        assert self.eventTimeToLiveUpdated.newTimeToLive == 500
        assert self.eventTimeToLiveUpdated.targetId == 88

        assert self.eventTimeToLiveUpdated.update(False) == False
        assert self.eventTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.eventTimeToLiveUpdated._readOnly = True
        assert self.eventTimeToLiveUpdated.update(updateData) == False
        self.eventTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.eventTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.eventTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.eventTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.eventTimeToLiveUpdated.from_dict(data) == True
        assert self.eventTimeToLiveUpdated.oldTimeToLive == 180
        assert self.eventTimeToLiveUpdated.newTimeToLive == 720

        assert self.eventTimeToLiveUpdated.from_dict(False) == False
        assert self.eventTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.eventTimeToLiveUpdated._readOnly = True
        assert self.eventTimeToLiveUpdated.from_dict(data) == False
        self.eventTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.eventTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.eventTimeToLiveUpdated) == "class not conform"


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

        for setTarget in (self.eventTimeToLiveUpdated.set_target_from_event, self.eventTimeToLiveUpdated.set_target_from_instance):
            self.eventTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTimeToLiveUpdated.targetId == 55
            assert self.eventTimeToLiveUpdated.targetClassUuid == sourceEvent.uuid
            assert self.eventTimeToLiveUpdated.targetClassName == "CustomEvent"
            assert self.eventTimeToLiveUpdated.targetClassId == 12
            assert self.eventTimeToLiveUpdated.targetClassCode == 0x120
            assert self.eventTimeToLiveUpdated.targetEventId == 77
            assert self.eventTimeToLiveUpdated.targetEventType == "customEvent"
            assert self.eventTimeToLiveUpdated.targetEventName == "custom triggered"
            assert self.eventTimeToLiveUpdated.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTimeToLiveUpdated.targetId == 55
            assert self.eventTimeToLiveUpdated.targetEventId == 77

        self.eventTimeToLiveUpdated.lock()
        assert self.eventTimeToLiveUpdated.set_target_from_event(sourceEvent) == False
        assert self.eventTimeToLiveUpdated.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTimeToLiveUpdated.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTimeToLiveUpdated.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTimeToLiveUpdated.targetEventId == 88
        assert self.eventTimeToLiveUpdated.targetEventType == "updatedEvent"
        assert self.eventTimeToLiveUpdated.targetEventName == "updated name"
        assert self.eventTimeToLiveUpdated.targetEventCode == 204
        assert self.eventTimeToLiveUpdated.targetId == 43
        assert self.eventTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTimeToLiveUpdated(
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
            event="event time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTimeToLiveUpdated_identity",
            description="instance of event time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event time to live updated event_identity",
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
                EventTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                EventTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                EventTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
