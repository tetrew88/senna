"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventComparisonEvent import *

class Test_eventComparisonEvent_u(unittest.TestCase):
    """
        testing class of the EventComparisonEvent

            attribute:
                eventComparisonEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    comparedId
                    comparedClassUuid
                    comparedClassName
                    comparedClassId
                    comparedClassCode

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_comparedId_conformity
                        check_comparedClassUuid_conformity
                        check_comparedClassName_conformity
                        check_comparedClassId_conformity
                        check_comparedClassCode_conformity
                        check_attributes_conformity

                    set methods:
                        set_compared_from_instance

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
        self.eventComparisonEvent = EventComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedEvent",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="eventComparisonEvent",
            event="event comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventComparisonEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventComparisonEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventComparisonEvent, EventComparisonEvent)
        assert isinstance(self.eventComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.eventComparisonEvent, EventEvent)
        assert isinstance(self.eventComparisonEvent, ClassEvent)
        assert isinstance(self.eventComparisonEvent, Event)
        assert isinstance(self.eventComparisonEvent, MainClass)
        assert isinstance(self.eventComparisonEvent, Exception)

        assert self.eventComparisonEvent.id == 1
        assert self.eventComparisonEvent.comparedId == 99
        assert self.eventComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.eventComparisonEvent.comparedClassName == "TestComparedEvent"
        assert self.eventComparisonEvent.comparedClassId == 11
        assert self.eventComparisonEvent.comparedClassCode == 0x101
        assert self.eventComparisonEvent.targetEventId == 100
        assert self.eventComparisonEvent.targetEventType == "systemEvent"
        assert self.eventComparisonEvent.targetEventName == "system boot"
        assert self.eventComparisonEvent.targetEventCode == 201
        assert self.eventComparisonEvent.targetId == 42
        assert self.eventComparisonEvent.eventType == "eventComparisonEvent"
        assert self.eventComparisonEvent.classType == "EventComparisonEvent"
        assert self.eventComparisonEvent.className == "EventComparisonEvent"
        assert self.eventComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = EventComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "eventComparisonEvent"
        assert defaultEvent.event == "event comparison event"
        assert defaultEvent.classType == "EventComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(EventComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(EventEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            EventComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            EventComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            EventComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            EventComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            EventComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventComparisonEvent.to_dict()
        createdEvent = EventComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventComparisonEvent.to_json()
        createdEvent = EventComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventComparisonEvent)
        assert createdEvent.comparedId == self.eventComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.eventComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventComparisonEvent.to_bytes()
        createdEvent = EventComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventComparisonEvent)
        assert createdEvent.comparedId == self.eventComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.eventComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.eventComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.eventComparisonEvent.comparedId = 150
        assert self.eventComparisonEvent.comparedId == 150

        self.eventComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventComparisonEvent.comparedId = 200
        self.eventComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.eventComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.eventComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.eventComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.eventComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventComparisonEvent.comparedClassUuid = "blocked"
        self.eventComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.eventComparisonEvent.comparedClassName == "TestComparedEvent"

    def test_comparedClassName_setter(self):
        self.eventComparisonEvent.comparedClassName = "NewComparedEvent"
        assert self.eventComparisonEvent.comparedClassName == "NewComparedEvent"

        self.eventComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventComparisonEvent.comparedClassName = "blocked"
        self.eventComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.eventComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.eventComparisonEvent.comparedClassId = 22
        assert self.eventComparisonEvent.comparedClassId == 22

        self.eventComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventComparisonEvent.comparedClassId = 33
        self.eventComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.eventComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.eventComparisonEvent.comparedClassCode = 0x202
        assert self.eventComparisonEvent.comparedClassCode == 0x202

        self.eventComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventComparisonEvent.comparedClassCode = 0x303
        self.eventComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.eventComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.eventComparisonEvent.check_comparedId_conformity() == True
        assert self.eventComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.eventComparisonEvent.check_comparedClassName_conformity() == True
        assert self.eventComparisonEvent.check_comparedClassId_conformity() == True
        assert self.eventComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.eventComparisonEvent, "_comparedId", new="bad"):
            assert self.eventComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.eventComparisonEvent, "_comparedClassUuid", new=123):
            assert self.eventComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.eventComparisonEvent, "_comparedClassName", new=123):
            assert self.eventComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.eventComparisonEvent, "_comparedClassId", new="bad"):
            assert self.eventComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.eventComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.eventComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.eventComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.eventComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = Event(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.eventComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.eventComparisonEvent.comparedId == 202
        assert self.eventComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.eventComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.eventComparisonEvent.comparedClassId == 15
        assert self.eventComparisonEvent.comparedClassCode == 0x150

        assert self.eventComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.eventComparisonEvent._readOnly = True
        assert self.eventComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.eventComparisonEvent._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "comparedId": 303,
            "comparedClassUuid": "updated-compared-uuid",
            "comparedClassName": "UpdatedComparedEvent",
            "comparedClassId": 25,
            "comparedClassCode": 0x250,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventComparisonEvent.update(updateData) == True
        assert self.eventComparisonEvent.id == 99
        assert self.eventComparisonEvent.comparedId == 303
        assert self.eventComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.eventComparisonEvent.comparedClassName == "UpdatedComparedEvent"
        assert self.eventComparisonEvent.comparedClassId == 25
        assert self.eventComparisonEvent.comparedClassCode == 0x250
        assert self.eventComparisonEvent.targetId == 88

        assert self.eventComparisonEvent.update(False) == False
        assert self.eventComparisonEvent.update({"unknownOnly": 123}) == False

        self.eventComparisonEvent._readOnly = True
        assert self.eventComparisonEvent.update(updateData) == False
        self.eventComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedEvent"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.eventComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventComparisonEvent, 'check_conformity', return_value=False):
            assert self.eventComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.eventComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedEvent"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.eventComparisonEvent.from_dict(data) == True
        assert self.eventComparisonEvent.comparedId == 404
        assert self.eventComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.eventComparisonEvent.comparedClassName == "FromDictComparedEvent"
        assert self.eventComparisonEvent.comparedClassId == 44
        assert self.eventComparisonEvent.comparedClassCode == 0x440

        assert self.eventComparisonEvent.from_dict(False) == False
        assert self.eventComparisonEvent.from_dict({"bad": "dict"}) == False

        self.eventComparisonEvent._readOnly = True
        assert self.eventComparisonEvent.from_dict(data) == False
        self.eventComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedEvent" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.eventComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.eventComparisonEvent) == "class not conform"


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

        for setTarget in (self.eventComparisonEvent.set_target_from_event, self.eventComparisonEvent.set_target_from_instance):
            self.eventComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventComparisonEvent.targetId == 55
            assert self.eventComparisonEvent.targetClassUuid == sourceEvent.uuid
            assert self.eventComparisonEvent.targetClassName == "CustomEvent"
            assert self.eventComparisonEvent.targetClassId == 12
            assert self.eventComparisonEvent.targetClassCode == 0x120
            assert self.eventComparisonEvent.targetEventId == 77
            assert self.eventComparisonEvent.targetEventType == "customEvent"
            assert self.eventComparisonEvent.targetEventName == "custom triggered"
            assert self.eventComparisonEvent.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventComparisonEvent.targetId == 55
            assert self.eventComparisonEvent.targetEventId == 77

        self.eventComparisonEvent.lock()
        assert self.eventComparisonEvent.set_target_from_event(sourceEvent) == False
        assert self.eventComparisonEvent.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventComparisonEvent.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventComparisonEvent.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventComparisonEvent.targetEventId == 88
        assert self.eventComparisonEvent.targetEventType == "updatedEvent"
        assert self.eventComparisonEvent.targetEventName == "updated name"
        assert self.eventComparisonEvent.targetEventCode == 204
        assert self.eventComparisonEvent.targetId == 43
        assert self.eventComparisonEvent.readOnly == True


    def test_target_event_creation(self):
        with self.assertRaises(TypeError):
            EventComparisonEvent(targetEventId="bad_int")
        with self.assertRaises(TypeError):
            EventComparisonEvent(targetEventType=123)
        with self.assertRaises(TypeError):
            EventComparisonEvent(targetEventName=123)
        with self.assertRaises(TypeError):
            EventComparisonEvent(targetEventCode="bad_int")


    def test_target_event_conformity(self):
        for attrName, badValue in [
            ("_targetEventId", "bad"),
            ("_targetEventType", 123),
            ("_targetEventName", 123),
            ("_targetEventCode", "bad"),
        ]:
            with patch.object(self.eventComparisonEvent, attrName, new=badValue):
                assert self.eventComparisonEvent.check_attributes_conformity() == False
                assert self.eventComparisonEvent.to_dict() == {}
                assert str(self.eventComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventComparisonEvent.check_attributes_conformity() == False


    def test_target_event_str(self):
        strOutput = str(self.eventComparisonEvent)
        assert "targetEventId: 100" in strOutput
        assert "targetEventType: systemEvent" in strOutput
        assert "targetEventName: system boot" in strOutput
        assert "targetEventCode: 201" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventComparisonEvent(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="eventComparisonEvent_identity",
            event="event comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventComparisonEvent_identity",
            description="instance of event comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event comparison event_identity",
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
                EventComparisonEvent.__init_from_dict__(instance.to_dict()),
                EventComparisonEvent.__init_from_json__(instance.to_json()),
                EventComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
