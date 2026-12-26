"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsEvent import *

class Test_eventTagsEvent_u(unittest.TestCase):
    """
        testing class of the EventTagsEvent

            attribute:
                eventTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.eventTagsEvent = EventTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="eventTagsEvent",
            event="event tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventTagsEvent, EventTagsEvent)
        assert isinstance(self.eventTagsEvent, ClassTagsEvent)
        assert isinstance(self.eventTagsEvent, EventEvent)
        assert isinstance(self.eventTagsEvent, ClassEvent)
        assert isinstance(self.eventTagsEvent, Event)
        assert isinstance(self.eventTagsEvent, MainClass)
        assert isinstance(self.eventTagsEvent, Exception)

        assert self.eventTagsEvent.id == 1
        assert self.eventTagsEvent.tagAction == "added"
        assert self.eventTagsEvent.targetTag == "critical_sensor"
        assert self.eventTagsEvent.targetEventId == 100
        assert self.eventTagsEvent.targetEventType == "systemEvent"
        assert self.eventTagsEvent.targetEventName == "system boot"
        assert self.eventTagsEvent.targetEventCode == 201
        assert self.eventTagsEvent.targetId == 42
        assert self.eventTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventTagsEvent.targetClassName == "TestTargetEvent"
        assert self.eventTagsEvent.targetClassId == 10
        assert self.eventTagsEvent.targetClassCode == 0x100
        assert self.eventTagsEvent.eventType == "eventTagsEvent"
        assert self.eventTagsEvent.event == "event tags event"
        assert self.eventTagsEvent.classType == "EventTagsEvent"
        assert self.eventTagsEvent.className == "EventTagsEvent"
        assert self.eventTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEventTagsEvent = EventTagsEvent(readOnly=False)
        assert defaultEventTagsEvent.id == 0
        assert defaultEventTagsEvent.tagAction == ""
        assert defaultEventTagsEvent.targetTag == ""
        assert defaultEventTagsEvent.targetId == 0
        assert defaultEventTagsEvent.targetClassUuid == ""
        assert defaultEventTagsEvent.eventType == "eventTagsEvent"
        assert defaultEventTagsEvent.event == "event tags event"
        assert defaultEventTagsEvent.classType == "EventTagsEvent"
        assert defaultEventTagsEvent.className == "EventTagsEvent"
        assert defaultEventTagsEvent.isConform == True

        with self.assertRaises(EventTagsEvent):
            raise defaultEventTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultEventTagsEvent
        with self.assertRaises(EventEvent):
            raise defaultEventTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultEventTagsEvent

        with self.assertRaises(Event):
            raise defaultEventTagsEvent

        with self.assertRaises(TypeError):
            EventTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            EventTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            EventTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventTagsEvent.to_dict()
        createdEvent = EventTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            EventTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventTagsEvent.to_json()
        createdEvent = EventTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.id == self.eventTagsEvent.id
        assert createdEvent.tagAction == self.eventTagsEvent.tagAction
        assert createdEvent.targetTag == self.eventTagsEvent.targetTag
        assert createdEvent.targetId == self.eventTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            EventTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventTagsEvent.to_bytes()
        createdEvent = EventTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventTagsEvent)
        assert createdEvent.id == self.eventTagsEvent.id
        assert createdEvent.tagAction == self.eventTagsEvent.tagAction
        assert createdEvent.targetTag == self.eventTagsEvent.targetTag
        assert createdEvent.targetId == self.eventTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            EventTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.eventTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.eventTagsEvent.tagAction = "removed"
        assert self.eventTagsEvent.tagAction == "removed"

        self.eventTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventTagsEvent.tagAction = "updated"
        self.eventTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.eventTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.eventTagsEvent.targetTag = "maintenance_mode"
        assert self.eventTagsEvent.targetTag == "maintenance_mode"

        self.eventTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventTagsEvent.targetTag = "blocked"
        self.eventTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.eventTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.eventTagsEvent, "_tagAction", new=123):
            assert self.eventTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.eventTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.eventTagsEvent, "_targetTag", new=123):
            assert self.eventTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventTagsEvent.check_attributes_conformity() == False

        with patch.object(self.eventTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.eventTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventTagsEvent.update(updateData) == True
        assert self.eventTagsEvent.id == 99
        assert self.eventTagsEvent.tagAction == "removed"
        assert self.eventTagsEvent.targetTag == "obsolete_tag"
        assert self.eventTagsEvent.targetId == 88

        assert self.eventTagsEvent.update(False) == False
        assert self.eventTagsEvent.update({"unknownOnly": 123}) == False

        self.eventTagsEvent._readOnly = True
        assert self.eventTagsEvent.update(updateData) == False
        self.eventTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.eventTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventTagsEvent, 'check_conformity', return_value=False):
            assert self.eventTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.eventTagsEvent.from_dict(data) == True
        assert self.eventTagsEvent.tagAction == "updated"
        assert self.eventTagsEvent.targetTag == "new_tag"

        assert self.eventTagsEvent.from_dict(False) == False
        assert self.eventTagsEvent.from_dict({"bad": "dict"}) == False

        self.eventTagsEvent._readOnly = True
        assert self.eventTagsEvent.from_dict(data) == False
        self.eventTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventTagsEvent, 'check_conformity', return_value=False):
            assert str(self.eventTagsEvent) == "class not conform"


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

        for setTarget in (self.eventTagsEvent.set_target_from_event, self.eventTagsEvent.set_target_from_instance):
            self.eventTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventTagsEvent.targetId == 55
            assert self.eventTagsEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventTagsEvent.targetClassName == "CustomEvent"
            assert self.eventTagsEvent.targetClassId == 12
            assert self.eventTagsEvent.targetClassCode == 0x120
            assert self.eventTagsEvent.targetEventId == 77
            assert self.eventTagsEvent.targetEventType == "customEvent"
            assert self.eventTagsEvent.targetEventName == "custom triggered"
            assert self.eventTagsEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventTagsEvent.targetId == 55
            assert self.eventTagsEvent.targetEventId == 77

        self.eventTagsEvent.lock()
        assert self.eventTagsEvent.set_target_from_event(sourceEvent) == False
        assert self.eventTagsEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventTagsEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventTagsEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventTagsEvent.targetEventId == 88
        assert self.eventTagsEvent.targetEventType == "updatedEvent"
        assert self.eventTagsEvent.targetEventName == "updated name"
        assert self.eventTagsEvent.targetEventCode == 204
        assert self.eventTagsEvent.targetId == 43
        assert self.eventTagsEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventTagsEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventTagsEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventTagsEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventTagsEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventTagsEvent, attrName, new=badValue):
                assert self.eventTagsEvent.check_attributes_conformity() == False
                assert self.eventTagsEvent.to_dict() == {}
                assert str(self.eventTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventTagsEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventTagsEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="eventTagsEvent_identity",
            event="event tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventTagsEvent_identity",
            description="instance of event tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event tags event_identity",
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
                EventTagsEvent.__init_from_dict__(instance.to_dict()),
                EventTagsEvent.__init_from_json__(instance.to_json()),
                EventTagsEvent.__init_from_bytes__(instance.to_bytes())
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
