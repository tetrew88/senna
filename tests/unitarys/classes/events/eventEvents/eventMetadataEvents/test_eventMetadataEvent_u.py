"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventMetadataEvent import *

class Test_eventMetadataEvent_u(unittest.TestCase):
    """
        testing class of the EventMetadataEvent

            attribute:
                eventMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.eventMetadataEvent = EventMetadataEvent(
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
            event="event metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventMetadataEvent, EventMetadataEvent)
        assert isinstance(self.eventMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.eventMetadataEvent, EventEvent)
        assert isinstance(self.eventMetadataEvent, ClassEvent)
        assert isinstance(self.eventMetadataEvent, Event)
        assert isinstance(self.eventMetadataEvent, MainClass)
        assert isinstance(self.eventMetadataEvent, Exception)

        assert self.eventMetadataEvent.id == 1
        assert self.eventMetadataEvent.metadataField == "extraData"
        assert self.eventMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.eventMetadataEvent.targetEventId == 100
        assert self.eventMetadataEvent.targetEventType == "systemEvent"
        assert self.eventMetadataEvent.targetEventName == "system boot"
        assert self.eventMetadataEvent.targetEventCode == 201
        assert self.eventMetadataEvent.targetId == 42
        assert self.eventMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventMetadataEvent.eventType == "eventMetadataEvent"
        assert self.eventMetadataEvent.classType == "EventMetadataEvent"
        assert self.eventMetadataEvent.className == "EventMetadataEvent"
        assert self.eventMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventMetadataEvent"
        assert defaultEvent.event == "event metadata event"
        assert defaultEvent.classType == "EventMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            EventMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            EventMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventMetadataEvent.to_dict()
        createdEvent = EventMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventMetadataEvent.to_json()
        createdEvent = EventMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventMetadataEvent)
        assert createdEvent.metadataField == self.eventMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.eventMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventMetadataEvent.to_bytes()
        createdEvent = EventMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventMetadataEvent)
        assert createdEvent.metadataField == self.eventMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.eventMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.eventMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.eventMetadataEvent.metadataField = "description"
        assert self.eventMetadataEvent.metadataField == "description"

        self.eventMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventMetadataEvent.metadataField = "blocked"
        self.eventMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.eventMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.eventMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.eventMetadataEvent.modifiedKeys == ["host", "port"]

        self.eventMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventMetadataEvent.modifiedKeys = ["blocked"]
        self.eventMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.eventMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.eventMetadataEvent, "_metadataField", new=123):
            assert self.eventMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.eventMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.eventMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.eventMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.eventMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.eventMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventMetadataEvent.update(updateData) == True
        assert self.eventMetadataEvent.id == 99
        assert self.eventMetadataEvent.metadataField == "sourceName"
        assert self.eventMetadataEvent.modifiedKeys == ["origin"]
        assert self.eventMetadataEvent.targetId == 88

        assert self.eventMetadataEvent.update(False) == False
        assert self.eventMetadataEvent.update({"unknownOnly": 123}) == False

        self.eventMetadataEvent._readOnly = True
        assert self.eventMetadataEvent.update(updateData) == False
        self.eventMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.eventMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventMetadataEvent, 'check_conformity', return_value=False):
            assert self.eventMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.eventMetadataEvent.from_dict(data) == True
        assert self.eventMetadataEvent.metadataField == "description"
        assert self.eventMetadataEvent.modifiedKeys == ["summary"]

        assert self.eventMetadataEvent.from_dict(False) == False
        assert self.eventMetadataEvent.from_dict({"bad": "dict"}) == False

        self.eventMetadataEvent._readOnly = True
        assert self.eventMetadataEvent.from_dict(data) == False
        self.eventMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.eventMetadataEvent) == "class not conform"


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

        for setTarget in (self.eventMetadataEvent.set_target_from_event, self.eventMetadataEvent.set_target_from_instance):
            self.eventMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventMetadataEvent.targetId == 55
            assert self.eventMetadataEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventMetadataEvent.targetClassName == "CustomEvent"
            assert self.eventMetadataEvent.targetClassId == 12
            assert self.eventMetadataEvent.targetClassCode == 0x120
            assert self.eventMetadataEvent.targetEventId == 77
            assert self.eventMetadataEvent.targetEventType == "customEvent"
            assert self.eventMetadataEvent.targetEventName == "custom triggered"
            assert self.eventMetadataEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventMetadataEvent.targetId == 55
            assert self.eventMetadataEvent.targetEventId == 77

        self.eventMetadataEvent.lock()
        assert self.eventMetadataEvent.set_target_from_event(sourceEvent) == False
        assert self.eventMetadataEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventMetadataEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventMetadataEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventMetadataEvent.targetEventId == 88
        assert self.eventMetadataEvent.targetEventType == "updatedEvent"
        assert self.eventMetadataEvent.targetEventName == "updated name"
        assert self.eventMetadataEvent.targetEventCode == 204
        assert self.eventMetadataEvent.targetId == 43
        assert self.eventMetadataEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventMetadataEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventMetadataEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventMetadataEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventMetadataEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventMetadataEvent, attrName, new=badValue):
                assert self.eventMetadataEvent.check_attributes_conformity() == False
                assert self.eventMetadataEvent.to_dict() == {}
                assert str(self.eventMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventMetadataEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventMetadataEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            event="event metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventMetadataEvent_identity",
            description="instance of event metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event metadata event_identity",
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
                EventMetadataEvent.__init_from_dict__(instance.to_dict()),
                EventMetadataEvent.__init_from_json__(instance.to_json()),
                EventMetadataEvent.__init_from_bytes__(instance.to_bytes())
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


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = EventMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys
