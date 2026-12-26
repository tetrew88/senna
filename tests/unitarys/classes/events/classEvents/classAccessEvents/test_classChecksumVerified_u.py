"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classAccessEvents.classChecksumVerified import *

class Test_classChecksumVerified_u(unittest.TestCase):
    """
        testing class of the ClassChecksumVerified

            attribute:
                classChecksumVerified: class to test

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
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classChecksumVerified = ClassChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessEvent",
            event="class checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classChecksumVerified, ClassChecksumVerified)
        assert isinstance(self.classChecksumVerified, ClassAccessEvent)
        assert isinstance(self.classChecksumVerified, ClassEvent)
        assert isinstance(self.classChecksumVerified, Event)
        assert isinstance(self.classChecksumVerified, MainClass)
        assert isinstance(self.classChecksumVerified, Exception)

        assert self.classChecksumVerified.id == 1
        assert self.classChecksumVerified.isValid == False
        assert self.classChecksumVerified.accessorName == "integrity_checker"
        assert self.classChecksumVerified.accessType == "verify"
        assert self.classChecksumVerified.targetId == 42
        assert self.classChecksumVerified.eventType == "classAccessEvent"
        assert self.classChecksumVerified.classType == "ClassChecksumVerified"
        assert self.classChecksumVerified.className == "ClassChecksumVerified"
        assert self.classChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classAccessEvent"
        assert defaultEvt.event == "class checksum verified"
        assert defaultEvt.classType == "ClassChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassChecksumVerified):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            ClassChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            ClassChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classChecksumVerified.to_dict()
        createdEvent = ClassChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassChecksumVerified)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classChecksumVerified.to_json()
        createdEvent = ClassChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassChecksumVerified)
        assert createdEvent.isValid == self.classChecksumVerified.isValid
        assert createdEvent.accessorName == self.classChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classChecksumVerified.to_bytes()
        createdEvent = ClassChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassChecksumVerified)
        assert createdEvent.isValid == self.classChecksumVerified.isValid
        assert createdEvent.accessorName == self.classChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.classChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.classChecksumVerified.isValid = True
        assert self.classChecksumVerified.isValid == True

        self.classChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.classChecksumVerified.isValid = False
        self.classChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.classChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.classChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.classChecksumVerified, "_isValid", new="bad"):
            assert self.classChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classChecksumVerified.check_attributes_conformity() == True

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.classChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.classChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.classChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = MainClass(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.classChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.classChecksumVerified.targetId == 202
        assert self.classChecksumVerified.isValid == True

        assert self.classChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.classChecksumVerified.isValid == False

        assert self.classChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.classChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.classChecksumVerified._readOnly = True
        assert self.classChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.classChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.classChecksumVerified.update(updateData) == True
        assert self.classChecksumVerified.id == 99
        assert self.classChecksumVerified.isValid == True
        assert self.classChecksumVerified.accessorName == "security_guard"

        assert self.classChecksumVerified.update(False) == False
        assert self.classChecksumVerified.update({"unknownOnly": 123}) == False

        self.classChecksumVerified._readOnly = True
        assert self.classChecksumVerified.update(updateData) == False
        self.classChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.classChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classChecksumVerified, 'check_conformity', return_value=False):
            assert self.classChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.classChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.classChecksumVerified.from_dict(data) == True
        assert self.classChecksumVerified.isValid == True

        assert self.classChecksumVerified.from_dict(False) == False
        assert self.classChecksumVerified.from_dict({"bad": "dict"}) == False

        self.classChecksumVerified._readOnly = True
        assert self.classChecksumVerified.from_dict(data) == False
        self.classChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.classChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.classChecksumVerified) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classAccessEvent_identity",
            event="class checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassChecksumVerified_identity",
            description="instance of class checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class checksum verified event_identity",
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
                ClassChecksumVerified.__init_from_dict__(instance.to_dict()),
                ClassChecksumVerified.__init_from_json__(instance.to_json()),
                ClassChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
