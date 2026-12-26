"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventDiffChecked import *

class Test_eventDiffChecked_u(unittest.TestCase):
    """
        testing class of the EventDiffChecked

            attribute:
                eventDiffChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    differences
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_differences_conformity
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        compare_instances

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
        self.eventDiffChecked = EventDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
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
            event="event diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventDiffChecked, EventDiffChecked)
        assert isinstance(self.eventDiffChecked, EventComparisonEvent)
        assert isinstance(self.eventDiffChecked, ClassComparisonEvent)
        assert isinstance(self.eventDiffChecked, EventEvent)
        assert isinstance(self.eventDiffChecked, ClassEvent)
        assert isinstance(self.eventDiffChecked, Event)
        assert isinstance(self.eventDiffChecked, MainClass)
        assert isinstance(self.eventDiffChecked, Exception)

        assert self.eventDiffChecked.id == 1
        assert self.eventDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.eventDiffChecked.isEqual == False
        assert self.eventDiffChecked.comparedId == 99
        assert self.eventDiffChecked.targetEventId == 100
        assert self.eventDiffChecked.targetEventType == "systemEvent"
        assert self.eventDiffChecked.targetEventName == "system boot"
        assert self.eventDiffChecked.targetEventCode == 201
        assert self.eventDiffChecked.targetId == 42
        assert self.eventDiffChecked.eventType == "eventComparisonEvent"
        assert self.eventDiffChecked.classType == "EventDiffChecked"
        assert self.eventDiffChecked.className == "EventDiffChecked"
        assert self.eventDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventComparisonEvent"
        assert defaultEvt.event == "event diff checked"
        assert defaultEvt.classType == "EventDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventDiffChecked):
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
            EventDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            EventDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            EventDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventDiffChecked.to_dict()
        createdEvent = EventDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventDiffChecked)
        assert isinstance(createdEvent, EventComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventDiffChecked.to_json()
        createdEvent = EventDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventDiffChecked)
        assert createdEvent.differences == self.eventDiffChecked.differences
        assert createdEvent.isEqual == self.eventDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventDiffChecked.to_bytes()
        createdEvent = EventDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventDiffChecked)
        assert createdEvent.differences == self.eventDiffChecked.differences
        assert createdEvent.isEqual == self.eventDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.eventDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.eventDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.eventDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.eventDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventDiffChecked.differences = {}
        self.eventDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.eventDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.eventDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.eventDiffChecked.isEqual = True
        assert self.eventDiffChecked.isEqual == True

        self.eventDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventDiffChecked.isEqual = False
        self.eventDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.eventDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.eventDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.eventDiffChecked, "_differences", new="bad"):
            assert self.eventDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.eventDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.eventDiffChecked, "_isEqual", new="bad"):
            assert self.eventDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventDiffChecked.check_attributes_conformity() == True

        with patch.object(EventComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventDiffChecked.check_attributes_conformity() == False

        with patch.object(self.eventDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.eventDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = Event(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = Event(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.eventDiffChecked.compare_instances(inst1, inst2) == True
        assert self.eventDiffChecked.targetId == 10
        assert self.eventDiffChecked.comparedId == 20
        assert self.eventDiffChecked.isEqual == False
        assert self.eventDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.eventDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.eventDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.eventDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.eventDiffChecked._readOnly = True
        assert self.eventDiffChecked.compare_instances(inst1, inst2) == False
        self.eventDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.eventDiffChecked.update(updateData) == True
        assert self.eventDiffChecked.id == 99
        assert self.eventDiffChecked.differences == {}
        assert self.eventDiffChecked.isEqual == True
        assert self.eventDiffChecked.comparedId == 88

        assert self.eventDiffChecked.update(False) == False
        assert self.eventDiffChecked.update({"unknownOnly": 123}) == False

        self.eventDiffChecked._readOnly = True
        assert self.eventDiffChecked.update(updateData) == False
        self.eventDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.eventDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventDiffChecked, 'check_conformity', return_value=False):
            assert self.eventDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.eventDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.eventDiffChecked.from_dict(data) == True
        assert self.eventDiffChecked.differences == {}
        assert self.eventDiffChecked.isEqual == True

        assert self.eventDiffChecked.from_dict(False) == False
        assert self.eventDiffChecked.from_dict({"bad": "dict"}) == False

        self.eventDiffChecked._readOnly = True
        assert self.eventDiffChecked.from_dict(data) == False
        self.eventDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.eventDiffChecked, 'check_conformity', return_value=False):
            assert str(self.eventDiffChecked) == "class not conform"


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

        for setTarget in (self.eventDiffChecked.set_target_from_event, self.eventDiffChecked.set_target_from_instance):
            self.eventDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventDiffChecked.targetId == 55
            assert self.eventDiffChecked.targetClassUuid == sourceEvent.uuid
            assert self.eventDiffChecked.targetClassName == "CustomEvent"
            assert self.eventDiffChecked.targetClassId == 12
            assert self.eventDiffChecked.targetClassCode == 0x120
            assert self.eventDiffChecked.targetEventId == 77
            assert self.eventDiffChecked.targetEventType == "customEvent"
            assert self.eventDiffChecked.targetEventName == "custom triggered"
            assert self.eventDiffChecked.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventDiffChecked.targetId == 55
            assert self.eventDiffChecked.targetEventId == 77

        self.eventDiffChecked.lock()
        assert self.eventDiffChecked.set_target_from_event(sourceEvent) == False
        assert self.eventDiffChecked.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventDiffChecked.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventDiffChecked.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventDiffChecked.targetEventId == 88
        assert self.eventDiffChecked.targetEventType == "updatedEvent"
        assert self.eventDiffChecked.targetEventName == "updated name"
        assert self.eventDiffChecked.targetEventCode == 204
        assert self.eventDiffChecked.targetId == 43
        assert self.eventDiffChecked.readOnly == True


    def test_not_event_instance_is_refused(self):
        checksum = self.eventDiffChecked.checksum

        assert self.eventDiffChecked.compare_instances(Event(id=9), MainClass(id=9)) == False
        assert self.eventDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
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
            event="event diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventDiffChecked_identity",
            description="instance of event diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event diff checked event_identity",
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
                EventDiffChecked.__init_from_dict__(instance.to_dict()),
                EventDiffChecked.__init_from_json__(instance.to_json()),
                EventDiffChecked.__init_from_bytes__(instance.to_bytes())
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

        assert instance.differences is instance.differences
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_differences(self):
        data = {"audit": {"history": [1]}}
        instance = EventDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]
