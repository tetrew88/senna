"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.failedWriteFile import *

class Test_failedWriteFile_u(unittest.TestCase):
    """
        testing class of the FailedWriteFile

            attribute:
                failedWriteFile: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedWriteFile = FailedWriteFile(
            id=1,
            targetFilePath="data/report.txt",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.txt",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileWriteError",
            event="failed write file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedWriteFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedWriteFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedWriteFile, FailedWriteFile)
        assert isinstance(self.failedWriteFile, FileWriteError)
        assert isinstance(self.failedWriteFile, FileWriteEvent)
        assert isinstance(self.failedWriteFile, FileOperationError)
        assert isinstance(self.failedWriteFile, FileOperationEvent)
        assert isinstance(self.failedWriteFile, FileError)
        assert isinstance(self.failedWriteFile, FileEvent)
        assert isinstance(self.failedWriteFile, ClassError)
        assert isinstance(self.failedWriteFile, ClassEvent)
        assert isinstance(self.failedWriteFile, Error)
        assert isinstance(self.failedWriteFile, Event)
        assert isinstance(self.failedWriteFile, MainClass)
        assert isinstance(self.failedWriteFile, Exception)

        assert self.failedWriteFile.id == 1
        assert self.failedWriteFile.targetFilePath == "data/report.txt"
        assert self.failedWriteFile.fileAction == "write"
        assert self.failedWriteFile.targetId == 42
        assert self.failedWriteFile.eventType == "fileWriteError"
        assert self.failedWriteFile.event == "failed write file"
        assert self.failedWriteFile.eventCode == 500
        assert self.failedWriteFile.classType == "FailedWriteFile"
        assert self.failedWriteFile.className == "FailedWriteFile"
        assert self.failedWriteFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedWriteFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileWriteError"
        assert defaultErr.event == "failed write file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedWriteFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedWriteFile):
            raise defaultErr
        with self.assertRaises(FileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(FileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedWriteFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedWriteFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedWriteFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedWriteFile.to_dict()
        createdError = FailedWriteFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedWriteFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, FileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.txt"
        assert createdError.fileAction == "write"
        assert createdError.eventType == "fileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedWriteFile.__init_from_dict__({"targetFilePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedWriteFile.to_json()
        createdError = FailedWriteFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedWriteFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, FileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.txt"
        assert createdError.eventType == "fileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedWriteFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedWriteFile.to_bytes()
        createdError = FailedWriteFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedWriteFile)
        assert isinstance(createdError, FileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, FileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.txt"
        assert createdError.eventType == "fileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedWriteFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedWriteFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.txt"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedWriteFile.set_target_from_file, self.failedWriteFile.set_target_from_instance):
            self.failedWriteFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedWriteFile.targetId == 55
            assert self.failedWriteFile.targetClassUuid == sourceFile.uuid
            assert self.failedWriteFile.targetClassName == "CustomFile"
            assert self.failedWriteFile.targetClassId == 12
            assert self.failedWriteFile.targetClassCode == 0x120
            assert self.failedWriteFile.targetFileSize == sourceFile.fileSize
            assert self.failedWriteFile.targetFilePath == sourceFile.filePath
            assert self.failedWriteFile.targetFileName == sourceFile.fileName
            assert self.failedWriteFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedWriteFile.lock()
        assert self.failedWriteFile.set_target_from_file(sourceFile) == False
        assert self.failedWriteFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedWriteFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedWriteFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedWriteFile.update({
            "targetFileSize": 88,
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedWriteFile.targetFileSize == 88
        assert self.failedWriteFile.targetFilePath == "data/updated.txt"
        assert self.failedWriteFile.targetFileName == "updated.txt"
        assert self.failedWriteFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedWriteFile.targetId == 43
        assert self.failedWriteFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedWriteFile(
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of failed write file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed write file error_identity",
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
                FailedWriteFile.__init_from_dict__(instance.to_dict()),
                FailedWriteFile.__init_from_json__(instance.to_json()),
                FailedWriteFile.__init_from_bytes__(instance.to_bytes())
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
