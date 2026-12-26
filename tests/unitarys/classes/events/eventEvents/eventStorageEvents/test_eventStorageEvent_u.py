"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventStorageEvent import *

class Test_eventStorageEvent_u(unittest.TestCase):
    """
        testing class of the EventStorageEvent

            attribute:
                eventStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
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
        self.eventStorageEvent = EventStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            eventType="eventStorageEvent",
            event="event storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventStorageEvent, EventStorageEvent)
        assert isinstance(self.eventStorageEvent, ClassStorageEvent)
        assert isinstance(self.eventStorageEvent, EventEvent)
        assert isinstance(self.eventStorageEvent, ClassEvent)
        assert isinstance(self.eventStorageEvent, Event)
        assert isinstance(self.eventStorageEvent, MainClass)
        assert isinstance(self.eventStorageEvent, Exception)

        assert self.eventStorageEvent.id == 1
        assert self.eventStorageEvent.storageName == "memory_registry"
        assert self.eventStorageEvent.storageAction == "register"
        assert self.eventStorageEvent.targetEventId == 100
        assert self.eventStorageEvent.targetEventType == "systemEvent"
        assert self.eventStorageEvent.targetEventName == "system boot"
        assert self.eventStorageEvent.targetEventCode == 201
        assert self.eventStorageEvent.targetId == 42
        assert self.eventStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventStorageEvent.eventType == "eventStorageEvent"
        assert self.eventStorageEvent.classType == "EventStorageEvent"
        assert self.eventStorageEvent.className == "EventStorageEvent"
        assert self.eventStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventStorageEvent"
        assert defaultEvent.event == "event storage event"
        assert defaultEvent.classType == "EventStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            EventStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            EventStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventStorageEvent.to_dict()
        createdEvent = EventStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventStorageEvent.to_json()
        createdEvent = EventStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventStorageEvent)
        assert createdEvent.storageName == self.eventStorageEvent.storageName
        assert createdEvent.storageAction == self.eventStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventStorageEvent.to_bytes()
        createdEvent = EventStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventStorageEvent)
        assert createdEvent.storageName == self.eventStorageEvent.storageName
        assert createdEvent.storageAction == self.eventStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.eventStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.eventStorageEvent.storageName = "sqlite_db"
        assert self.eventStorageEvent.storageName == "sqlite_db"

        self.eventStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventStorageEvent.storageName = "blocked"
        self.eventStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.eventStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.eventStorageEvent.storageAction = "save"
        assert self.eventStorageEvent.storageAction == "save"

        self.eventStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventStorageEvent.storageAction = "blocked"
        self.eventStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.eventStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.eventStorageEvent, "_storageName", new=123):
            assert self.eventStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.eventStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.eventStorageEvent, "_storageAction", new=123):
            assert self.eventStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventStorageEvent.check_attributes_conformity() == False

        with patch.object(self.eventStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.eventStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventStorageEvent.update(updateData) == True
        assert self.eventStorageEvent.id == 99
        assert self.eventStorageEvent.storageName == "redis_cache"
        assert self.eventStorageEvent.storageAction == "load"
        assert self.eventStorageEvent.targetId == 88

        assert self.eventStorageEvent.update(False) == False
        assert self.eventStorageEvent.update({"unknownOnly": 123}) == False

        self.eventStorageEvent._readOnly = True
        assert self.eventStorageEvent.update(updateData) == False
        self.eventStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventStorageEvent, 'check_conformity', return_value=False):
            assert self.eventStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.eventStorageEvent.from_dict(data) == True
        assert self.eventStorageEvent.storageName == "file_store"
        assert self.eventStorageEvent.storageAction == "save"

        assert self.eventStorageEvent.from_dict(False) == False
        assert self.eventStorageEvent.from_dict({"bad": "dict"}) == False

        self.eventStorageEvent._readOnly = True
        assert self.eventStorageEvent.from_dict(data) == False
        self.eventStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventStorageEvent, 'check_conformity', return_value=False):
            assert str(self.eventStorageEvent) == "class not conform"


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

        for setTarget in (self.eventStorageEvent.set_target_from_event, self.eventStorageEvent.set_target_from_instance):
            self.eventStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventStorageEvent.targetId == 55
            assert self.eventStorageEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventStorageEvent.targetClassName == "CustomEvent"
            assert self.eventStorageEvent.targetClassId == 12
            assert self.eventStorageEvent.targetClassCode == 0x120
            assert self.eventStorageEvent.targetEventId == 77
            assert self.eventStorageEvent.targetEventType == "customEvent"
            assert self.eventStorageEvent.targetEventName == "custom triggered"
            assert self.eventStorageEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventStorageEvent.targetId == 55
            assert self.eventStorageEvent.targetEventId == 77

        self.eventStorageEvent.lock()
        assert self.eventStorageEvent.set_target_from_event(sourceEvent) == False
        assert self.eventStorageEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventStorageEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventStorageEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventStorageEvent.targetEventId == 88
        assert self.eventStorageEvent.targetEventType == "updatedEvent"
        assert self.eventStorageEvent.targetEventName == "updated name"
        assert self.eventStorageEvent.targetEventCode == 204
        assert self.eventStorageEvent.targetId == 43
        assert self.eventStorageEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventStorageEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventStorageEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventStorageEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventStorageEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventStorageEvent, attrName, new=badValue):
                assert self.eventStorageEvent.check_attributes_conformity() == False
                assert self.eventStorageEvent.to_dict() == {}
                assert str(self.eventStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventStorageEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventStorageEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventStorageEvent(
            storageName="_identity",
            storageAction="_identity",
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
            eventType="eventStorageEvent_identity",
            event="event storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventStorageEvent_identity",
            description="instance of event storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event storage event_identity",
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
                EventStorageEvent.__init_from_dict__(instance.to_dict()),
                EventStorageEvent.__init_from_json__(instance.to_json()),
                EventStorageEvent.__init_from_bytes__(instance.to_bytes())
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
