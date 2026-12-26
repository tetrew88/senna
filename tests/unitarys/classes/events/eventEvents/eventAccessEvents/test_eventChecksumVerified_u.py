"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventChecksumVerified import *

class Test_eventChecksumVerified_u(unittest.TestCase):
    """
        testing class of the EventChecksumVerified

            attribute:
                eventChecksumVerified: class to test

            test list:
                class conformity
                creation

                properties:
                    isValid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isValid_conformity
                        check_attributes_conformity

                    verify methods:
                        verify_instance_checksum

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
        self.eventChecksumVerified = EventChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            event="event checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="EventChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="EventChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["eventChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.eventChecksumVerified, EventChecksumVerified)
        assert isinstance(self.eventChecksumVerified, EventAccessEvent)
        assert isinstance(self.eventChecksumVerified, ClassAccessEvent)
        assert isinstance(self.eventChecksumVerified, EventEvent)
        assert isinstance(self.eventChecksumVerified, ClassEvent)
        assert isinstance(self.eventChecksumVerified, Event)
        assert isinstance(self.eventChecksumVerified, MainClass)
        assert isinstance(self.eventChecksumVerified, Exception)

        assert self.eventChecksumVerified.id == 1
        assert self.eventChecksumVerified.isValid == False
        assert self.eventChecksumVerified.accessorName == "integrity_checker"
        assert self.eventChecksumVerified.accessType == "verify"
        assert self.eventChecksumVerified.targetEventId == 100
        assert self.eventChecksumVerified.targetEventType == "systemEvent"
        assert self.eventChecksumVerified.targetEventName == "system boot"
        assert self.eventChecksumVerified.targetEventCode == 201
        assert self.eventChecksumVerified.targetId == 42
        assert self.eventChecksumVerified.eventType == "eventAccessEvent"
        assert self.eventChecksumVerified.classType == "EventChecksumVerified"
        assert self.eventChecksumVerified.className == "EventChecksumVerified"
        assert self.eventChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = EventChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "eventAccessEvent"
        assert defaultEvt.event == "event checksum verified"
        assert defaultEvt.classType == "EventChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(EventChecksumVerified):
            raise defaultEvt
        with self.assertRaises(EventAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(EventEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            EventChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            EventChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            EventChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.eventChecksumVerified.to_dict()
        createdEvent = EventChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, EventChecksumVerified)
        assert isinstance(createdEvent, EventAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, EventEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            EventChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.eventChecksumVerified.to_json()
        createdEvent = EventChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, EventChecksumVerified)
        assert createdEvent.isValid == self.eventChecksumVerified.isValid
        assert createdEvent.accessorName == self.eventChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            EventChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.eventChecksumVerified.to_bytes()
        createdEvent = EventChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, EventChecksumVerified)
        assert createdEvent.isValid == self.eventChecksumVerified.isValid
        assert createdEvent.accessorName == self.eventChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            EventChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            EventChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.eventChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.eventChecksumVerified.isValid = True
        assert self.eventChecksumVerified.isValid == True

        self.eventChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.eventChecksumVerified.isValid = False
        self.eventChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.eventChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.eventChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.eventChecksumVerified, "_isValid", new="bad"):
            assert self.eventChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.eventChecksumVerified.check_attributes_conformity() == True

        with patch.object(EventAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.eventChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.eventChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.eventChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = Event(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.eventChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.eventChecksumVerified.targetId == 202
        assert self.eventChecksumVerified.isValid == True

        assert self.eventChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.eventChecksumVerified.isValid == False

        assert self.eventChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.eventChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.eventChecksumVerified._readOnly = True
        assert self.eventChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.eventChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.eventChecksumVerified.update(updateData) == True
        assert self.eventChecksumVerified.id == 99
        assert self.eventChecksumVerified.isValid == True
        assert self.eventChecksumVerified.accessorName == "security_guard"

        assert self.eventChecksumVerified.update(False) == False
        assert self.eventChecksumVerified.update({"unknownOnly": 123}) == False

        self.eventChecksumVerified._readOnly = True
        assert self.eventChecksumVerified.update(updateData) == False
        self.eventChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.eventChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.eventChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.eventChecksumVerified, 'check_conformity', return_value=False):
            assert self.eventChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.eventChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.eventChecksumVerified.from_dict(data) == True
        assert self.eventChecksumVerified.isValid == True

        assert self.eventChecksumVerified.from_dict(False) == False
        assert self.eventChecksumVerified.from_dict({"bad": "dict"}) == False

        self.eventChecksumVerified._readOnly = True
        assert self.eventChecksumVerified.from_dict(data) == False
        self.eventChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.eventChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.eventChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.eventChecksumVerified) == "class not conform"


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

        for setTarget in (self.eventChecksumVerified.set_target_from_event, self.eventChecksumVerified.set_target_from_instance):
            self.eventChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.eventChecksumVerified.targetId == 55
            assert self.eventChecksumVerified.targetClassUuid == sourceEvent.uuid
            assert self.eventChecksumVerified.targetClassName == "CustomEvent"
            assert self.eventChecksumVerified.targetClassId == 12
            assert self.eventChecksumVerified.targetClassCode == 0x120
            assert self.eventChecksumVerified.targetEventId == 77
            assert self.eventChecksumVerified.targetEventType == "customEvent"
            assert self.eventChecksumVerified.targetEventName == "custom triggered"
            assert self.eventChecksumVerified.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.eventChecksumVerified.targetId == 55
            assert self.eventChecksumVerified.targetEventId == 77

        self.eventChecksumVerified.lock()
        assert self.eventChecksumVerified.set_target_from_event(sourceEvent) == False
        assert self.eventChecksumVerified.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.eventChecksumVerified.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = EventChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.eventChecksumVerified.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.eventChecksumVerified.targetEventId == 88
        assert self.eventChecksumVerified.targetEventType == "updatedEvent"
        assert self.eventChecksumVerified.targetEventName == "updated name"
        assert self.eventChecksumVerified.targetEventCode == 204
        assert self.eventChecksumVerified.targetId == 43
        assert self.eventChecksumVerified.readOnly == True


    def test_not_event_instance_is_refused(self):
        checksum = self.eventChecksumVerified.checksum

        assert self.eventChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.eventChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            event="event checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventChecksumVerified_identity",
            description="instance of event checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event checksum verified event_identity",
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
                EventChecksumVerified.__init_from_dict__(instance.to_dict()),
                EventChecksumVerified.__init_from_json__(instance.to_json()),
                EventChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
