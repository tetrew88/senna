"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.fileWriteError import *

class Test_fileWriteError_u(unittest.TestCase):
    """
        testing class of the FileWriteError

            attribute:
                fileWriteError: class to test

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
        self.fileWriteError = FileWriteError(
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
            event="file write error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileWriteError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileWriteError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileWriteError, FileWriteError)
        assert isinstance(self.fileWriteError, FileWriteEvent)
        assert isinstance(self.fileWriteError, FileOperationError)
        assert isinstance(self.fileWriteError, FileOperationEvent)
        assert isinstance(self.fileWriteError, FileError)
        assert isinstance(self.fileWriteError, FileEvent)
        assert isinstance(self.fileWriteError, ClassError)
        assert isinstance(self.fileWriteError, ClassEvent)
        assert isinstance(self.fileWriteError, Error)
        assert isinstance(self.fileWriteError, Event)
        assert isinstance(self.fileWriteError, MainClass)
        assert isinstance(self.fileWriteError, Exception)

        assert self.fileWriteError.id == 1
        assert self.fileWriteError.targetFilePath == "data/report.txt"
        assert self.fileWriteError.fileAction == "write"
        assert self.fileWriteError.targetId == 42
        assert self.fileWriteError.eventType == "fileWriteError"
        assert self.fileWriteError.event == "file write error"
        assert self.fileWriteError.eventCode == 500
        assert self.fileWriteError.classType == "FileWriteError"
        assert self.fileWriteError.className == "FileWriteError"
        assert self.fileWriteError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileWriteError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileWriteError"
        assert defaultErr.event == "file write error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileWriteError"
        assert defaultErr.isConform == True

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
            FileWriteError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileWriteError(fileAction=123)
        with self.assertRaises(TypeError):
            FileWriteError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileWriteError.to_dict()
        createdError = FileWriteError.__init_from_dict__(validDict)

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
            FileWriteError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileWriteError.__init_from_dict__({"targetFilePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileWriteError.to_json()
        createdError = FileWriteError.__init_from_json__(validJson)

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
            FileWriteError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileWriteError.__init_from_json__(json.dumps({"targetFilePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileWriteError.to_bytes()
        createdError = FileWriteError.__init_from_bytes__(validBytes)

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
            FileWriteError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileWriteError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.txt"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileWriteError.set_target_from_file, self.fileWriteError.set_target_from_instance):
            self.fileWriteError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileWriteError.targetId == 55
            assert self.fileWriteError.targetClassUuid == sourceFile.uuid
            assert self.fileWriteError.targetClassName == "CustomFile"
            assert self.fileWriteError.targetClassId == 12
            assert self.fileWriteError.targetClassCode == 0x120
            assert self.fileWriteError.targetFileSize == sourceFile.fileSize
            assert self.fileWriteError.targetFilePath == sourceFile.filePath
            assert self.fileWriteError.targetFileName == sourceFile.fileName
            assert self.fileWriteError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.fileWriteError.lock()
        assert self.fileWriteError.set_target_from_file(sourceFile) == False
        assert self.fileWriteError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileWriteError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileWriteError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileWriteError.update({
            "targetFileSize": 88,
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileWriteError.targetFileSize == 88
        assert self.fileWriteError.targetFilePath == "data/updated.txt"
        assert self.fileWriteError.targetFileName == "updated.txt"
        assert self.fileWriteError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileWriteError.targetId == 43
        assert self.fileWriteError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileWriteError(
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
            event="file write error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileWriteError_identity",
            description="instance of file write error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file write error_identity",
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
                FileWriteError.__init_from_dict__(instance.to_dict()),
                FileWriteError.__init_from_json__(instance.to_json()),
                FileWriteError.__init_from_bytes__(instance.to_bytes())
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
