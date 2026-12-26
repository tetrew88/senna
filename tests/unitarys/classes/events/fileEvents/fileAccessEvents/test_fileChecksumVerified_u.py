"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumVerified import *

class Test_fileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the FileChecksumVerified

            attribute:
                fileChecksumVerified: class to test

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

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileChecksumVerified = FileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileAccessEvent",
            event="file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.fileChecksumVerified, FileAccessEvent)
        assert isinstance(self.fileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.fileChecksumVerified, FileEvent)
        assert isinstance(self.fileChecksumVerified, ClassEvent)
        assert isinstance(self.fileChecksumVerified, Event)
        assert isinstance(self.fileChecksumVerified, MainClass)
        assert isinstance(self.fileChecksumVerified, Exception)

        assert self.fileChecksumVerified.id == 1
        assert self.fileChecksumVerified.isValid == False
        assert self.fileChecksumVerified.accessorName == "integrity_checker"
        assert self.fileChecksumVerified.accessType == "verify"
        assert self.fileChecksumVerified.targetFilePath == "data/report.txt"
        assert self.fileChecksumVerified.targetFileName == "report.txt"
        assert self.fileChecksumVerified.targetFileSize == 100
        assert self.fileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileChecksumVerified.targetId == 42
        assert self.fileChecksumVerified.eventType == "fileAccessEvent"
        assert self.fileChecksumVerified.classType == "FileChecksumVerified"
        assert self.fileChecksumVerified.className == "FileChecksumVerified"
        assert self.fileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileAccessEvent"
        assert defaultEvt.event == "file checksum verified"
        assert defaultEvt.classType == "FileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            FileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            FileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileChecksumVerified.to_dict()
        createdEvent = FileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileChecksumVerified.to_json()
        createdEvent = FileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileChecksumVerified)
        assert createdEvent.isValid == self.fileChecksumVerified.isValid
        assert createdEvent.accessorName == self.fileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileChecksumVerified.to_bytes()
        createdEvent = FileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileChecksumVerified)
        assert createdEvent.isValid == self.fileChecksumVerified.isValid
        assert createdEvent.accessorName == self.fileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.fileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.fileChecksumVerified.isValid = True
        assert self.fileChecksumVerified.isValid == True

        self.fileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileChecksumVerified.isValid = False
        self.fileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.fileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.fileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.fileChecksumVerified, "_isValid", new="bad"):
            assert self.fileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.fileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.fileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = File(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.fileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.fileChecksumVerified.targetId == 202
        assert self.fileChecksumVerified.isValid == True

        assert self.fileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.fileChecksumVerified.isValid == False

        assert self.fileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.fileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.fileChecksumVerified._readOnly = True
        assert self.fileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.fileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.fileChecksumVerified.update(updateData) == True
        assert self.fileChecksumVerified.id == 99
        assert self.fileChecksumVerified.isValid == True
        assert self.fileChecksumVerified.accessorName == "security_guard"

        assert self.fileChecksumVerified.update(False) == False
        assert self.fileChecksumVerified.update({"unknownOnly": 123}) == False

        self.fileChecksumVerified._readOnly = True
        assert self.fileChecksumVerified.update(updateData) == False
        self.fileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.fileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileChecksumVerified, 'check_conformity', return_value=False):
            assert self.fileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.fileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.fileChecksumVerified.from_dict(data) == True
        assert self.fileChecksumVerified.isValid == True

        assert self.fileChecksumVerified.from_dict(False) == False
        assert self.fileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.fileChecksumVerified._readOnly = True
        assert self.fileChecksumVerified.from_dict(data) == False
        self.fileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.fileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.fileChecksumVerified) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileChecksumVerified.set_target_from_file, self.fileChecksumVerified.set_target_from_instance):
            self.fileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileChecksumVerified.targetId == 55
            assert self.fileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.fileChecksumVerified.targetClassName == "CustomFile"
            assert self.fileChecksumVerified.targetClassId == 12
            assert self.fileChecksumVerified.targetClassCode == 0x120
            assert self.fileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.fileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.fileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.fileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileChecksumVerified.targetId == 55
            assert self.fileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.fileChecksumVerified.lock()
        assert self.fileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.fileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileChecksumVerified.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileChecksumVerified.targetFilePath == "data/updated.txt"
        assert self.fileChecksumVerified.targetFileName == "updated.txt"
        assert self.fileChecksumVerified.targetFileSize == 88
        assert self.fileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileChecksumVerified.targetId == 43
        assert self.fileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.fileChecksumVerified.checksum

        assert self.fileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.fileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileAccessEvent_identity",
            event="file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file checksum verified event_identity",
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
                FileChecksumVerified.__init_from_dict__(instance.to_dict()),
                FileChecksumVerified.__init_from_json__(instance.to_json()),
                FileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
