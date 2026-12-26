"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventEqualityChecked import *

class Test_eventEqualityChecked_u(unittest.TestCase):
    """
        testing class of the EventEqualityChecked

            attribute:
                eventEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.eventEqualityChecked = EventEqualityChecked(
            id=1,
            isEqual=False,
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
            event="event equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventEqualityChecked, EventEqualityChecked)
        assert isinstance(self.eventEqualityChecked, EventComparisonEvent)
        assert isinstance(self.eventEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.eventEqualityChecked, EventEvent)
        assert isinstance(self.eventEqualityChecked, ClassEvent)
        assert isinstance(self.eventEqualityChecked, Event)
        assert isinstance(self.eventEqualityChecked, MainClass)
        assert isinstance(self.eventEqualityChecked, Exception)

        assert self.eventEqualityChecked.id == 1
        assert self.eventEqualityChecked.isEqual == False
        assert self.eventEqualityChecked.comparedId == 99
        assert self.eventEqualityChecked.targetEventId == 100
        assert self.eventEqualityChecked.targetEventType == "systemEvent"
        assert self.eventEqualityChecked.targetEventName == "system boot"
        assert self.eventEqualityChecked.targetEventCode == 201
        assert self.eventEqualityChecked.targetId == 42
        assert self.eventEqualityChecked.eventType == "eventComparisonEvent"
        assert self.eventEqualityChecked.classType == "EventEqualityChecked"
        assert self.eventEqualityChecked.className == "EventEqualityChecked"
        assert self.eventEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventComparisonEvent"
        assert defaultEvt.event == "event equality checked"
        assert defaultEvt.classType == "EventEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventEqualityChecked):
            raise defaultEvt
        with self.assertRaises(EventComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            EventEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            EventEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventEqualityChecked.to_dict()
        createdEvent = EventEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventEqualityChecked)
        assert isinstance(createdEvent, EventComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventEqualityChecked.to_json()
        createdEvent = EventEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventEqualityChecked)
        assert createdEvent.isEqual == self.eventEqualityChecked.isEqual
        assert createdEvent.comparedId == self.eventEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventEqualityChecked.to_bytes()
        createdEvent = EventEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventEqualityChecked)
        assert createdEvent.isEqual == self.eventEqualityChecked.isEqual
        assert createdEvent.comparedId == self.eventEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.eventEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.eventEqualityChecked.isEqual = True
        assert self.eventEqualityChecked.isEqual == True

        self.eventEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventEqualityChecked.isEqual = False
        self.eventEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.eventEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.eventEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.eventEqualityChecked, "_isEqual", new="bad"):
            assert self.eventEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventEqualityChecked.check_attributes_conformity() == True

        with patch.object(EventComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.eventEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.eventEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = Event(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = Event(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.eventEqualityChecked.check_equality(inst1, inst2) == True
        assert self.eventEqualityChecked.targetId == 10
        assert self.eventEqualityChecked.comparedId == 20
        assert self.eventEqualityChecked.isEqual == False

        assert self.eventEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.eventEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.eventEqualityChecked._readOnly = True
        assert self.eventEqualityChecked.check_equality(inst1, inst2) == False
        self.eventEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventEqualityChecked.update(updateData) == True
        assert self.eventEqualityChecked.id == 99
        assert self.eventEqualityChecked.isEqual == True
        assert self.eventEqualityChecked.comparedId == 88

        assert self.eventEqualityChecked.update(False) == False
        assert self.eventEqualityChecked.update({"unknownOnly": 123}) == False

        self.eventEqualityChecked._readOnly = True
        assert self.eventEqualityChecked.update(updateData) == False
        self.eventEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.eventEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventEqualityChecked, 'check_conformity', return_value=False):
            assert self.eventEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.eventEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.eventEqualityChecked.from_dict(data) == True
        assert self.eventEqualityChecked.isEqual == True

        assert self.eventEqualityChecked.from_dict(False) == False
        assert self.eventEqualityChecked.from_dict({"bad": "dict"}) == False

        self.eventEqualityChecked._readOnly = True
        assert self.eventEqualityChecked.from_dict(data) == False
        self.eventEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.eventEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.eventEqualityChecked) == "class not conform"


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

        for setTarget in (self.eventEqualityChecked.set_target_from_event, self.eventEqualityChecked.set_target_from_instance):
            self.eventEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventEqualityChecked.targetId == 55
            assert self.eventEqualityChecked.targetClassUuid == sourceEvent.uuid
            assert self.eventEqualityChecked.targetClassName == "CustomEvent"
            assert self.eventEqualityChecked.targetClassId == 12
            assert self.eventEqualityChecked.targetClassCode == 0x120
            assert self.eventEqualityChecked.targetEventId == 77
            assert self.eventEqualityChecked.targetEventType == "customEvent"
            assert self.eventEqualityChecked.targetEventName == "custom triggered"
            assert self.eventEqualityChecked.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventEqualityChecked.targetId == 55
            assert self.eventEqualityChecked.targetEventId == 77

        self.eventEqualityChecked.lock()
        assert self.eventEqualityChecked.set_target_from_event(sourceEvent) == False
        assert self.eventEqualityChecked.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventEqualityChecked.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventEqualityChecked.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventEqualityChecked.targetEventId == 88
        assert self.eventEqualityChecked.targetEventType == "updatedEvent"
        assert self.eventEqualityChecked.targetEventName == "updated name"
        assert self.eventEqualityChecked.targetEventCode == 204
        assert self.eventEqualityChecked.targetId == 43
        assert self.eventEqualityChecked.readOnly == True


    def test_not_event_instance_is_refused(self):
        checksum = self.eventEqualityChecked.checksum

        assert self.eventEqualityChecked.check_equality(Event(id=9), MainClass(id=9)) == False
        assert self.eventEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventEqualityChecked(
            isEqual=False,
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
            event="event equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventEqualityChecked_identity",
            description="instance of event equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event equality checked event_identity",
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
                EventEqualityChecked.__init_from_dict__(instance.to_dict()),
                EventEqualityChecked.__init_from_json__(instance.to_json()),
                EventEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
