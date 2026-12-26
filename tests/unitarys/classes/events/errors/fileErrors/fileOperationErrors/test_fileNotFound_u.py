"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileNotFound import *

class Test_fileNotFound_u(unittest.TestCase):
    """
        testing class of the FileNotFound

            attribute:
                fileNotFound: class to test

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
        self.fileNotFound = FileNotFound(
            id=1,
            targetFilePath="data/report.txt",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.txt",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileOperationError",
            event="file not found",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileNotFound",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileNotFound",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileNotFoundTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileNotFound, FileNotFound)
        assert isinstance(self.fileNotFound, FileOperationError)
        assert isinstance(self.fileNotFound, FileOperationEvent)
        assert isinstance(self.fileNotFound, FileError)
        assert isinstance(self.fileNotFound, FileEvent)
        assert isinstance(self.fileNotFound, ClassError)
        assert isinstance(self.fileNotFound, ClassEvent)
        assert isinstance(self.fileNotFound, Error)
        assert isinstance(self.fileNotFound, Event)
        assert isinstance(self.fileNotFound, MainClass)
        assert isinstance(self.fileNotFound, Exception)

        assert self.fileNotFound.id == 1
        assert self.fileNotFound.targetFilePath == "data/report.txt"
        assert self.fileNotFound.fileAction == "read"
        assert self.fileNotFound.targetId == 42
        assert self.fileNotFound.eventType == "fileOperationError"
        assert self.fileNotFound.event == "file not found"
        assert self.fileNotFound.eventCode == 404
        assert self.fileNotFound.classType == "FileNotFound"
        assert self.fileNotFound.className == "FileNotFound"
        assert self.fileNotFound.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileNotFound(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileOperationError"
        assert defaultErr.event == "file not found"
        assert defaultErr.eventCode == 404
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileNotFound"
        assert defaultErr.isConform == True

        with self.assertRaises(FileNotFound):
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
            FileNotFound(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileNotFound(fileAction=123)
        with self.assertRaises(TypeError):
            FileNotFound(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileNotFound.to_dict()
        createdError = FileNotFound.__init_from_dict__(validDict)

        assert isinstance(createdError, FileNotFound)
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
        assert createdError.fileAction == "read"
        assert createdError.eventType == "fileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileNotFound.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileNotFound.__init_from_dict__({"targetFilePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileNotFound.to_json()
        createdError = FileNotFound.__init_from_json__(validJson)

        assert isinstance(createdError, FileNotFound)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, FileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.txt"
        assert createdError.eventType == "fileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileNotFound.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileNotFound.__init_from_json__(json.dumps({"targetFilePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileNotFound.to_bytes()
        createdError = FileNotFound.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileNotFound)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, FileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.txt"
        assert createdError.eventType == "fileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileNotFound.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileNotFound.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.txt"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileNotFound.set_target_from_file, self.fileNotFound.set_target_from_instance):
            self.fileNotFound.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileNotFound.targetId == 55
            assert self.fileNotFound.targetClassUuid == sourceFile.uuid
            assert self.fileNotFound.targetClassName == "CustomFile"
            assert self.fileNotFound.targetClassId == 12
            assert self.fileNotFound.targetClassCode == 0x120
            assert self.fileNotFound.targetFileSize == sourceFile.fileSize
            assert self.fileNotFound.targetFilePath == sourceFile.filePath
            assert self.fileNotFound.targetFileName == sourceFile.fileName
            assert self.fileNotFound.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.fileNotFound.lock()
        assert self.fileNotFound.set_target_from_file(sourceFile) == False
        assert self.fileNotFound.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileNotFound.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileNotFound(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileNotFound.update({
            "targetFileSize": 88,
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileNotFound.targetFileSize == 88
        assert self.fileNotFound.targetFilePath == "data/updated.txt"
        assert self.fileNotFound.targetFileName == "updated.txt"
        assert self.fileNotFound.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileNotFound.targetId == 43
        assert self.fileNotFound.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileNotFound(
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
            eventType="fileOperationError_identity",
            event="file not found_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileNotFound_identity",
            description="instance of file not found error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileNotFound_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file not found error_identity",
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
                FileNotFound.__init_from_dict__(instance.to_dict()),
                FileNotFound.__init_from_json__(instance.to_json()),
                FileNotFound.__init_from_bytes__(instance.to_bytes())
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
