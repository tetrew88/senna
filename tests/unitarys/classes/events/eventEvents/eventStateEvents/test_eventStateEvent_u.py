"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateEvent import *

class Test_eventStateEvent_u(unittest.TestCase):
    """
        testing class of the EventStateEvent

            attribute:
                eventStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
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
        self.eventStateEvent = EventStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="eventStateEvent",
            event="event state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventStateEvent, EventStateEvent)
        assert isinstance(self.eventStateEvent, ClassStateEvent)
        assert isinstance(self.eventStateEvent, EventEvent)
        assert isinstance(self.eventStateEvent, ClassEvent)
        assert isinstance(self.eventStateEvent, Event)
        assert isinstance(self.eventStateEvent, MainClass)
        assert isinstance(self.eventStateEvent, Exception)

        assert self.eventStateEvent.id == 1
        assert self.eventStateEvent.stateName == "isActive"
        assert self.eventStateEvent.oldState == "False"
        assert self.eventStateEvent.newState == "True"
        assert self.eventStateEvent.targetEventId == 100
        assert self.eventStateEvent.targetEventType == "systemEvent"
        assert self.eventStateEvent.targetEventName == "system boot"
        assert self.eventStateEvent.targetEventCode == 201
        assert self.eventStateEvent.targetId == 42
        assert self.eventStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.eventStateEvent.eventType == "eventStateEvent"
        assert self.eventStateEvent.classType == "EventStateEvent"
        assert self.eventStateEvent.className == "EventStateEvent"
        assert self.eventStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventStateEvent"
        assert defaultEvent.event == "event state event"
        assert defaultEvent.classType == "EventStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            EventStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            EventStateEvent(newState=123)
        with self.assertRaises(TypeError):
            EventStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventStateEvent.to_dict()
        createdEvent = EventStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventStateEvent.to_json()
        createdEvent = EventStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.stateName == self.eventStateEvent.stateName
        assert createdEvent.oldState == self.eventStateEvent.oldState
        assert createdEvent.newState == self.eventStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventStateEvent.to_bytes()
        createdEvent = EventStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventStateEvent)
        assert createdEvent.stateName == self.eventStateEvent.stateName
        assert createdEvent.oldState == self.eventStateEvent.oldState
        assert createdEvent.newState == self.eventStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.eventStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.eventStateEvent.stateName = "readOnly"
        assert self.eventStateEvent.stateName == "readOnly"

        self.eventStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventStateEvent.stateName = "blocked"
        self.eventStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventStateEvent.stateName = 123

    def test_oldState(self):
        assert self.eventStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.eventStateEvent.oldState = "1"
        assert self.eventStateEvent.oldState == "1"

        self.eventStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventStateEvent.oldState = "blocked"
        self.eventStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventStateEvent.oldState = 123

    def test_newState(self):
        assert self.eventStateEvent.newState == "True"

    def test_newState_setter(self):
        self.eventStateEvent.newState = "3"
        assert self.eventStateEvent.newState == "3"

        self.eventStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventStateEvent.newState = "blocked"
        self.eventStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.eventStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.eventStateEvent, "_stateName", new=123):
            assert self.eventStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.eventStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.eventStateEvent, "_oldState", new=123):
            assert self.eventStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.eventStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.eventStateEvent, "_newState", new=123):
            assert self.eventStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventStateEvent.check_attributes_conformity() == False

        with patch.object(self.eventStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.eventStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventStateEvent.update(updateData) == True
        assert self.eventStateEvent.id == 99
        assert self.eventStateEvent.stateName == "classLevel"
        assert self.eventStateEvent.oldState == "1"
        assert self.eventStateEvent.newState == "3"
        assert self.eventStateEvent.targetId == 88

        assert self.eventStateEvent.update(False) == False
        assert self.eventStateEvent.update({"unknownOnly": 123}) == False

        self.eventStateEvent._readOnly = True
        assert self.eventStateEvent.update(updateData) == False
        self.eventStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.eventStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.eventStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventStateEvent, 'check_conformity', return_value=False):
            assert self.eventStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.eventStateEvent.from_dict(data) == True
        assert self.eventStateEvent.stateName == "priority"
        assert self.eventStateEvent.oldState == "0"
        assert self.eventStateEvent.newState == "2"

        assert self.eventStateEvent.from_dict(False) == False
        assert self.eventStateEvent.from_dict({"bad": "dict"}) == False

        self.eventStateEvent._readOnly = True
        assert self.eventStateEvent.from_dict(data) == False
        self.eventStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.eventStateEvent, 'check_conformity', return_value=False):
            assert str(self.eventStateEvent) == "class not conform"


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

        for setTarget in (self.eventStateEvent.set_target_from_event, self.eventStateEvent.set_target_from_instance):
            self.eventStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventStateEvent.targetId == 55
            assert self.eventStateEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventStateEvent.targetClassName == "CustomEvent"
            assert self.eventStateEvent.targetClassId == 12
            assert self.eventStateEvent.targetClassCode == 0x120
            assert self.eventStateEvent.targetEventId == 77
            assert self.eventStateEvent.targetEventType == "customEvent"
            assert self.eventStateEvent.targetEventName == "custom triggered"
            assert self.eventStateEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventStateEvent.targetId == 55
            assert self.eventStateEvent.targetEventId == 77

        self.eventStateEvent.lock()
        assert self.eventStateEvent.set_target_from_event(sourceEvent) == False
        assert self.eventStateEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventStateEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventStateEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventStateEvent.targetEventId == 88
        assert self.eventStateEvent.targetEventType == "updatedEvent"
        assert self.eventStateEvent.targetEventName == "updated name"
        assert self.eventStateEvent.targetEventCode == 204
        assert self.eventStateEvent.targetId == 43
        assert self.eventStateEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventStateEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventStateEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventStateEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventStateEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventStateEvent, attrName, new=badValue):
                assert self.eventStateEvent.check_attributes_conformity() == False
                assert self.eventStateEvent.to_dict() == {}
                assert str(self.eventStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventStateEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventStateEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="event state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventStateEvent_identity",
            description="instance of event state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event state event_identity",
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
                EventStateEvent.__init_from_dict__(instance.to_dict()),
                EventStateEvent.__init_from_json__(instance.to_json()),
                EventStateEvent.__init_from_bytes__(instance.to_bytes())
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
