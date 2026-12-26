"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.invalidEventChecksum import *

class Test_invalidEventChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidEventChecksum

            attribute:
                invalidEventChecksum: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_expectedChecksum_conformity
                        check_actualChecksum_conformity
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
        self.invalidEventChecksum = InvalidEventChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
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
            eventType="eventAccessError",
            event="invalid event checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidEventChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidEventChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidEventChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidEventChecksum, InvalidEventChecksum)
        assert isinstance(self.invalidEventChecksum, EventAccessError)
        assert isinstance(self.invalidEventChecksum, ClassAccessError)
        assert isinstance(self.invalidEventChecksum, ClassAccessEvent)
        assert isinstance(self.invalidEventChecksum, ClassError)
        assert isinstance(self.invalidEventChecksum, EventError)
        assert isinstance(self.invalidEventChecksum, EventEvent)
        assert isinstance(self.invalidEventChecksum, ClassEvent)
        assert isinstance(self.invalidEventChecksum, Error)
        assert isinstance(self.invalidEventChecksum, Event)
        assert isinstance(self.invalidEventChecksum, MainClass)
        assert isinstance(self.invalidEventChecksum, Exception)

        assert self.invalidEventChecksum.expectedChecksum == "a" * 64
        assert self.invalidEventChecksum.actualChecksum == "b" * 64
        assert self.invalidEventChecksum.accessType == "verify"
        assert self.invalidEventChecksum.eventType == "eventAccessError"
        assert self.invalidEventChecksum.eventCode == 422
        assert self.invalidEventChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidEventChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "eventAccessError"
        assert defaultErr.event == "invalid event checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidEventChecksum):
            raise defaultErr
        with self.assertRaises(EventAccessError):
            raise defaultErr
        with self.assertRaises(EventError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidEventChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidEventChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidEventChecksum.expectedChecksum = "c" * 64
        assert self.invalidEventChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidEventChecksum.expectedChecksum = 123

        self.invalidEventChecksum.actualChecksum = "d" * 64
        assert self.invalidEventChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidEventChecksum.actualChecksum = 123

        self.invalidEventChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidEventChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidEventChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidEventChecksum.to_dict()
        createdError = InvalidEventChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidEventChecksum)
        assert isinstance(createdError, EventAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidEventChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidEventChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidEventChecksum.__init_from_json__(self.invalidEventChecksum.to_json())
        assert isinstance(createdError, InvalidEventChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidEventChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidEventChecksum.__init_from_bytes__(self.invalidEventChecksum.to_bytes())
        assert isinstance(createdError, InvalidEventChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidEventChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidEventChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidEventChecksum.check_actualChecksum_conformity() == True
        assert self.invalidEventChecksum.check_attributes_conformity() == True

        target = Event(id=99, className="SensorEvent", classId=10, classCode=0x100)
        assert self.invalidEventChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidEventChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidEventChecksum.targetId == 99
        assert self.invalidEventChecksum.expectedChecksum == "f" * 64
        assert self.invalidEventChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidEventChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidEventChecksum.expectedChecksum == "1" * 64
        assert self.invalidEventChecksum.actualChecksum == "2" * 64

        assert self.invalidEventChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidEventChecksum.subEvent == "parentUpdated"

        exported = self.invalidEventChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidEventChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidEventChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidEventChecksum)
        self.invalidEventChecksum._expectedChecksum = 123
        assert str(self.invalidEventChecksum) == "class not conform"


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

        for setTarget in (self.invalidEventChecksum.set_target_from_event, self.invalidEventChecksum.set_target_from_instance):
            self.invalidEventChecksum.update({"targetId": 0, "targetClassUuid": "", "targetEventId": 0, "targetEventName": ""})

            assert setTarget(sourceEvent) == True
            assert self.invalidEventChecksum.targetId == 55
            assert self.invalidEventChecksum.targetClassUuid == sourceEvent.uuid
            assert self.invalidEventChecksum.targetClassName == "CustomEvent"
            assert self.invalidEventChecksum.targetClassId == 12
            assert self.invalidEventChecksum.targetClassCode == 0x120
            assert self.invalidEventChecksum.targetEventId == 77
            assert self.invalidEventChecksum.targetEventType == "customEvent"
            assert self.invalidEventChecksum.targetEventName == "custom triggered"
            assert self.invalidEventChecksum.targetEventCode == 202

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_an_event") == False
            assert self.invalidEventChecksum.targetId == 55
            assert self.invalidEventChecksum.targetEventId == 77

        self.invalidEventChecksum.lock()
        assert self.invalidEventChecksum.set_target_from_event(sourceEvent) == False
        assert self.invalidEventChecksum.set_target_from_instance(sourceEvent) == False


    def test_target_event_transfer(self):
        data = self.invalidEventChecksum.to_dict()
        assert data["targetEventId"] == 100
        assert data["targetEventType"] == "systemEvent"
        assert data["targetEventName"] == "system boot"
        assert data["targetEventCode"] == 201

        data["readOnly"] = True
        rebuilt = InvalidEventChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetEventId == 100
        assert rebuilt.targetEventType == "systemEvent"
        assert rebuilt.targetEventName == "system boot"
        assert rebuilt.targetEventCode == 201
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_event_update(self):
        assert self.invalidEventChecksum.update({
            "targetEventId": 88,
            "targetEventType": "updatedEvent",
            "targetEventName": "updated name",
            "targetEventCode": 204,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidEventChecksum.targetEventId == 88
        assert self.invalidEventChecksum.targetEventType == "updatedEvent"
        assert self.invalidEventChecksum.targetEventName == "updated name"
        assert self.invalidEventChecksum.targetEventCode == 204
        assert self.invalidEventChecksum.targetId == 43
        assert self.invalidEventChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(EventAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidEventChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidEventChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidEventChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidEventChecksum.check_attributes_conformity() == False
                assert self.invalidEventChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidEventChecksum.to_dict()
        checksum = self.invalidEventChecksum.checksum

        assert self.invalidEventChecksum.update(False) == False
        assert self.invalidEventChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidEventChecksum.from_dict(False) == False

        with patch.object(EventAccessError, 'from_dict', return_value=False):
            assert self.invalidEventChecksum.from_dict(data) == False

        with patch.object(EventAccessError, 'to_dict', return_value=False):
            assert self.invalidEventChecksum.to_dict() == {}

        assert self.invalidEventChecksum.checksum == checksum

        self.invalidEventChecksum.lock()
        checksum = self.invalidEventChecksum.checksum
        assert self.invalidEventChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidEventChecksum.from_dict(data) == False
        assert self.invalidEventChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = Event(id=99, className="SensorEvent", classId=10, classCode=0x100)
        checksum = self.invalidEventChecksum.checksum

        assert self.invalidEventChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidEventChecksum.verify_instance_checksum("not_an_event", "0" * 64) == False
        assert self.invalidEventChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidEventChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidEventChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidEventChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidEventChecksum.checksum == checksum

        self.invalidEventChecksum.lock()
        assert self.invalidEventChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidEventChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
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
            eventType="eventAccessError_identity",
            event="invalid event checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidEventChecksum_identity",
            description="instance of invalid event checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidEventChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid event checksum error_identity",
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
                InvalidEventChecksum.__init_from_dict__(instance.to_dict()),
                InvalidEventChecksum.__init_from_json__(instance.to_json()),
                InvalidEventChecksum.__init_from_bytes__(instance.to_bytes())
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
