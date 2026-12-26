"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *

class Test_eventAccessEvent_u(unittest.TestCase):
    """
        testing class of the EventAccessEvent

            attribute:
                eventAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.eventAccessEvent = EventAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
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
            eventType="eventAccessEvent",
            event="event access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventAccessEvent, EventAccessEvent)
        assert isinstance(self.eventAccessEvent, ClassAccessEvent)
        assert isinstance(self.eventAccessEvent, EventEvent)
        assert isinstance(self.eventAccessEvent, ClassEvent)
        assert isinstance(self.eventAccessEvent, Event)
        assert isinstance(self.eventAccessEvent, MainClass)
        assert isinstance(self.eventAccessEvent, Exception)

        assert self.eventAccessEvent.id == 1
        assert self.eventAccessEvent.accessorName == "audit_service"
        assert self.eventAccessEvent.accessType == "inspect"
        assert self.eventAccessEvent.targetEventId == 100
        assert self.eventAccessEvent.targetEventType == "systemEvent"
        assert self.eventAccessEvent.targetEventName == "system boot"
        assert self.eventAccessEvent.targetEventCode == 201
        assert self.eventAccessEvent.targetId == 42
        assert self.eventAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventAccessEvent.eventType == "eventAccessEvent"
        assert self.eventAccessEvent.classType == "EventAccessEvent"
        assert self.eventAccessEvent.className == "EventAccessEvent"
        assert self.eventAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventAccessEvent"
        assert defaultEvent.event == "event access event"
        assert defaultEvent.classType == "EventAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            EventAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            EventAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventAccessEvent.to_dict()
        createdEvent = EventAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventAccessEvent.to_json()
        createdEvent = EventAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventAccessEvent)
        assert createdEvent.accessorName == self.eventAccessEvent.accessorName
        assert createdEvent.accessType == self.eventAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventAccessEvent.to_bytes()
        createdEvent = EventAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventAccessEvent)
        assert createdEvent.accessorName == self.eventAccessEvent.accessorName
        assert createdEvent.accessType == self.eventAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.eventAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.eventAccessEvent.accessorName = "monitor_node"
        assert self.eventAccessEvent.accessorName == "monitor_node"

        self.eventAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventAccessEvent.accessorName = "blocked"
        self.eventAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.eventAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.eventAccessEvent.accessType = "verify"
        assert self.eventAccessEvent.accessType == "verify"

        self.eventAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventAccessEvent.accessType = "blocked"
        self.eventAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.eventAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.eventAccessEvent, "_accessorName", new=123):
            assert self.eventAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.eventAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.eventAccessEvent, "_accessType", new=123):
            assert self.eventAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventAccessEvent.check_attributes_conformity() == False

        with patch.object(self.eventAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.eventAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventAccessEvent.update(updateData) == True
        assert self.eventAccessEvent.id == 99
        assert self.eventAccessEvent.accessorName == "security_daemon"
        assert self.eventAccessEvent.accessType == "verify"
        assert self.eventAccessEvent.targetId == 88

        assert self.eventAccessEvent.update(False) == False
        assert self.eventAccessEvent.update({"unknownOnly": 123}) == False

        self.eventAccessEvent._readOnly = True
        assert self.eventAccessEvent.update(updateData) == False
        self.eventAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventAccessEvent, 'check_conformity', return_value=False):
            assert self.eventAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.eventAccessEvent.from_dict(data) == True
        assert self.eventAccessEvent.accessorName == "cli_inspector"
        assert self.eventAccessEvent.accessType == "read"

        assert self.eventAccessEvent.from_dict(False) == False
        assert self.eventAccessEvent.from_dict({"bad": "dict"}) == False

        self.eventAccessEvent._readOnly = True
        assert self.eventAccessEvent.from_dict(data) == False
        self.eventAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventAccessEvent, 'check_conformity', return_value=False):
            assert str(self.eventAccessEvent) == "class not conform"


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

        for setTarget in (self.eventAccessEvent.set_target_from_event, self.eventAccessEvent.set_target_from_instance):
            self.eventAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventAccessEvent.targetId == 55
            assert self.eventAccessEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventAccessEvent.targetClassName == "CustomEvent"
            assert self.eventAccessEvent.targetClassId == 12
            assert self.eventAccessEvent.targetClassCode == 0x120
            assert self.eventAccessEvent.targetEventId == 77
            assert self.eventAccessEvent.targetEventType == "customEvent"
            assert self.eventAccessEvent.targetEventName == "custom triggered"
            assert self.eventAccessEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventAccessEvent.targetId == 55
            assert self.eventAccessEvent.targetEventId == 77

        self.eventAccessEvent.lock()
        assert self.eventAccessEvent.set_target_from_event(sourceEvent) == False
        assert self.eventAccessEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventAccessEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventAccessEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventAccessEvent.targetEventId == 88
        assert self.eventAccessEvent.targetEventType == "updatedEvent"
        assert self.eventAccessEvent.targetEventName == "updated name"
        assert self.eventAccessEvent.targetEventCode == 204
        assert self.eventAccessEvent.targetId == 43
        assert self.eventAccessEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventAccessEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventAccessEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventAccessEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventAccessEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventAccessEvent, attrName, new=badValue):
                assert self.eventAccessEvent.check_attributes_conformity() == False
                assert self.eventAccessEvent.to_dict() == {}
                assert str(self.eventAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventAccessEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventAccessEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="eventAccessEvent_identity",
            event="event access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventAccessEvent_identity",
            description="instance of event access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event access event_identity",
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
                EventAccessEvent.__init_from_dict__(instance.to_dict()),
                EventAccessEvent.__init_from_json__(instance.to_json()),
                EventAccessEvent.__init_from_bytes__(instance.to_bytes())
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
