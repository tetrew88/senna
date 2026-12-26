"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.fileTagsError import *

class Test_fileTagsError_u(unittest.TestCase):
    """
        testing class of the FileTagsError

            attribute:
                fileTagsError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileTagsError = FileTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="fileTagsError",
            event="file tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileTagsError, FileTagsError)
        assert isinstance(self.fileTagsError, ClassTagsError)
        assert isinstance(self.fileTagsError, ClassTagsEvent)
        assert isinstance(self.fileTagsError, ClassError)
        assert isinstance(self.fileTagsError, FileError)
        assert isinstance(self.fileTagsError, FileEvent)
        assert isinstance(self.fileTagsError, ClassEvent)
        assert isinstance(self.fileTagsError, Error)
        assert isinstance(self.fileTagsError, Event)
        assert isinstance(self.fileTagsError, MainClass)
        assert isinstance(self.fileTagsError, Exception)

        assert self.fileTagsError.id == 1
        assert self.fileTagsError.tagAction == "add"
        assert self.fileTagsError.targetTag == "critical"
        assert self.fileTagsError.targetId == 42
        assert self.fileTagsError.eventType == "fileTagsError"
        assert self.fileTagsError.event == "file tags error"
        assert self.fileTagsError.eventCode == 500
        assert self.fileTagsError.classType == "FileTagsError"
        assert self.fileTagsError.className == "FileTagsError"
        assert self.fileTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileTagsError"
        assert defaultErr.event == "file tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(FileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FileTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            FileTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            FileTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTagsError.to_dict()
        createdError = FileTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileTagsError.to_json()
        createdError = FileTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, FileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileTagsError.to_bytes()
        createdError = FileTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, FileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "fileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileTagsError.set_target_from_file, self.fileTagsError.set_target_from_instance):
            self.fileTagsError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileTagsError.targetId == 55
            assert self.fileTagsError.targetClassUuid == sourceFile.uuid
            assert self.fileTagsError.targetClassName == "CustomFile"
            assert self.fileTagsError.targetClassId == 12
            assert self.fileTagsError.targetClassCode == 0x120
            assert self.fileTagsError.targetFilePath == sourceFile.filePath
            assert self.fileTagsError.targetFileName == sourceFile.fileName
            assert self.fileTagsError.targetFileSize == sourceFile.fileSize
            assert self.fileTagsError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileTagsError.targetId == 55
            assert self.fileTagsError.targetFileSize == sourceFile.fileSize

        self.fileTagsError.lock()
        assert self.fileTagsError.set_target_from_file(sourceFile) == False
        assert self.fileTagsError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileTagsError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileTagsError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileTagsError.targetFilePath == "data/updated.txt"
        assert self.fileTagsError.targetFileName == "updated.txt"
        assert self.fileTagsError.targetFileSize == 88
        assert self.fileTagsError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileTagsError.targetId == 43
        assert self.fileTagsError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileTagsError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileTagsError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileTagsError(targetFileName=123)
        with self.assertRaises(TypeError):
            FileTagsError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileTagsError, attrName, new=badValue):
                assert self.fileTagsError.check_attributes_conformity() == False
                assert self.fileTagsError.to_dict() == {}
                assert str(self.fileTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.fileTagsError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileTagsError)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileTagsError.to_dict()
        checksum = self.fileTagsError.checksum

        assert self.fileTagsError.update(False) == False
        assert self.fileTagsError.update({"unknownOnly": 123}) == False
        assert self.fileTagsError.from_dict(False) == False
        assert self.fileTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassTagsError, 'from_dict', return_value=False):
            assert self.fileTagsError.from_dict(data) == False

        with patch.object(ClassTagsError, 'to_dict', return_value=False):
            assert self.fileTagsError.to_dict() == {}

        assert self.fileTagsError.checksum == checksum

        self.fileTagsError.lock()
        checksum = self.fileTagsError.checksum
        assert self.fileTagsError.update({"targetFileSize": 999}) == False
        assert self.fileTagsError.from_dict(data) == False
        assert self.fileTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsError_identity",
            event="file tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileTagsError_identity",
            description="instance of file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all file tags error of the core_identity",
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
                FileTagsError.__init_from_dict__(instance.to_dict()),
                FileTagsError.__init_from_json__(instance.to_json()),
                FileTagsError.__init_from_bytes__(instance.to_bytes())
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
