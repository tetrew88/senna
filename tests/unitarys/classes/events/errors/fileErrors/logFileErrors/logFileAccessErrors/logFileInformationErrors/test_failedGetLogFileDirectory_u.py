"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileDirectory import *

class Test_failedGetLogFileDirectory_u(unittest.TestCase):
    """
        testing class of the FailedGetLogFileDirectory

            attribute:
                failedGetLogFileDirectory: class to test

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
        self.failedGetLogFileDirectory = FailedGetLogFileDirectory(
            id=1,
            accessorName="testAccessor",
            accessType="get",
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileInformationError",
            event="failed get log file directory",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetLogFileDirectory",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetLogFileDirectory",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileDirectoryTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetLogFileDirectory, FailedGetLogFileDirectory)
        assert isinstance(self.failedGetLogFileDirectory, FileInformationError)
        assert isinstance(self.failedGetLogFileDirectory, FileAccessError)
        assert isinstance(self.failedGetLogFileDirectory, ClassAccessError)
        assert isinstance(self.failedGetLogFileDirectory, ClassAccessEvent)
        assert isinstance(self.failedGetLogFileDirectory, ClassError)
        assert isinstance(self.failedGetLogFileDirectory, LogFileError)
        assert isinstance(self.failedGetLogFileDirectory, LogFileEvent)
        assert isinstance(self.failedGetLogFileDirectory, ClassEvent)
        assert isinstance(self.failedGetLogFileDirectory, Error)
        assert isinstance(self.failedGetLogFileDirectory, Event)
        assert isinstance(self.failedGetLogFileDirectory, MainClass)
        assert isinstance(self.failedGetLogFileDirectory, Exception)

        assert self.failedGetLogFileDirectory.id == 1
        assert self.failedGetLogFileDirectory.accessorName == "testAccessor"
        assert self.failedGetLogFileDirectory.accessType == "get"
        assert self.failedGetLogFileDirectory.targetId == 42
        assert self.failedGetLogFileDirectory.eventType == "logFileInformationError"
        assert self.failedGetLogFileDirectory.event == "failed get log file directory"
        assert self.failedGetLogFileDirectory.eventCode == 500
        assert self.failedGetLogFileDirectory.classType == "FailedGetLogFileDirectory"
        assert self.failedGetLogFileDirectory.className == "FailedGetLogFileDirectory"
        assert self.failedGetLogFileDirectory.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetLogFileDirectory(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileInformationError"
        assert defaultErr.event == "failed get log file directory"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetLogFileDirectory"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetLogFileDirectory):
            raise defaultErr
        with self.assertRaises(FileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetLogFileDirectory.to_dict()
        createdError = FailedGetLogFileDirectory.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetLogFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileDirectory.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetLogFileDirectory.to_json()
        createdError = FailedGetLogFileDirectory.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetLogFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileDirectory.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetLogFileDirectory.to_bytes()
        createdError = FailedGetLogFileDirectory.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetLogFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileDirectory.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedGetLogFileDirectory.set_target_from_file, self.failedGetLogFileDirectory.set_target_from_instance):
            self.failedGetLogFileDirectory.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetLogFileDirectory.targetId == 55
            assert self.failedGetLogFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetLogFileDirectory.targetClassName == "CustomFile"
            assert self.failedGetLogFileDirectory.targetClassId == 12
            assert self.failedGetLogFileDirectory.targetClassCode == 0x120
            assert self.failedGetLogFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetLogFileDirectory.targetFileName == sourceFile.fileName
            assert self.failedGetLogFileDirectory.targetFileSize == sourceFile.fileSize
            assert self.failedGetLogFileDirectory.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetLogFileDirectory.targetId == 55
            assert self.failedGetLogFileDirectory.targetFileSize == sourceFile.fileSize

        self.failedGetLogFileDirectory.lock()
        assert self.failedGetLogFileDirectory.set_target_from_file(sourceFile) == False
        assert self.failedGetLogFileDirectory.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetLogFileDirectory.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetLogFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetLogFileDirectory.update({
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetLogFileDirectory.targetFilePath == "data/updated.log"
        assert self.failedGetLogFileDirectory.targetFileName == "updated.log"
        assert self.failedGetLogFileDirectory.targetFileSize == 88
        assert self.failedGetLogFileDirectory.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetLogFileDirectory.targetId == 43
        assert self.failedGetLogFileDirectory.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetLogFileDirectory(
            accessorName="_identity",
            accessType="get_identity",
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            eventType="fileInformationError_identity",
            event="failed get log file directory_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileDirectory_identity",
            description="instance of failed get log file directory error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileDirectory_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get log file directory error_identity",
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
                FailedGetLogFileDirectory.__init_from_dict__(instance.to_dict()),
                FailedGetLogFileDirectory.__init_from_json__(instance.to_json()),
                FailedGetLogFileDirectory.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedGetLogFileDirectory, FileEvent)
        assert isinstance(self.failedGetLogFileDirectory, FileError)
        assert isinstance(self.failedGetLogFileDirectory, FileAccessError)
        assert isinstance(self.failedGetLogFileDirectory, FileInformationError)
        assert isinstance(self.failedGetLogFileDirectory, FailedGetFileDirectory)
        assert isinstance(self.failedGetLogFileDirectory, LogFileEvent)
        assert isinstance(self.failedGetLogFileDirectory, LogFileError)
        assert isinstance(self.failedGetLogFileDirectory, LogFileAccessError)
        assert isinstance(self.failedGetLogFileDirectory, LogFileInformationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetLogFileDirectory.set_target_from_file, self.failedGetLogFileDirectory.set_target_from_instance):
            self.failedGetLogFileDirectory.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetLogFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetLogFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetLogFileDirectory.targetLogIsValid == True
            assert self.failedGetLogFileDirectory.targetLogEntryCount == 2
            assert self.failedGetLogFileDirectory.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetLogFileDirectory.targetLogIsValid == False
            assert self.failedGetLogFileDirectory.targetLogEntryCount == 2
            assert self.failedGetLogFileDirectory.targetLogDamagedLineCount == 1

            checksum = self.failedGetLogFileDirectory.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetLogFileDirectory.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetLogFileDirectory()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetLogFileDirectory(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetLogFileDirectory, attrName, newValue)
            assert getattr(self.failedGetLogFileDirectory, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetLogFileDirectory, attrName, badValue)

            assert getattr(self.failedGetLogFileDirectory, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetLogFileDirectory, attrName)
            assert getattr(self.failedGetLogFileDirectory, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetLogFileDirectory, f"_{attrName}", badValue)
            assert getattr(self.failedGetLogFileDirectory, f"check_{attrName}_conformity")() == False
            assert self.failedGetLogFileDirectory.check_attributes_conformity() == False
            assert self.failedGetLogFileDirectory.to_dict() == {}
            assert str(self.failedGetLogFileDirectory) == "class not conform"

            setattr(self.failedGetLogFileDirectory, f"_{attrName}", goodValue)
            assert self.failedGetLogFileDirectory.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetLogFileDirectory.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetLogFileDirectory.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetLogFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetLogFileDirectory
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetLogFileDirectory.to_dict()
        checksum = self.failedGetLogFileDirectory.checksum

        assert self.failedGetLogFileDirectory.update("not_a_dict") == False
        assert self.failedGetLogFileDirectory.update({"unknownKey": 1}) == False
        assert self.failedGetLogFileDirectory.from_dict("not_a_dict") == False
        assert self.failedGetLogFileDirectory.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetLogFileDirectory.checksum == checksum

        with mock.patch.object(FailedGetFileDirectory, "to_dict", return_value=False):
            assert self.failedGetLogFileDirectory.to_dict() == {}
        with mock.patch.object(FailedGetFileDirectory, "from_dict", return_value=False):
            assert self.failedGetLogFileDirectory.from_dict(data) == False
        with mock.patch.object(FailedGetFileDirectory, "check_attributes_conformity", return_value=False):
            assert self.failedGetLogFileDirectory.check_attributes_conformity() == False

        self.failedGetLogFileDirectory.lock()
        assert self.failedGetLogFileDirectory.update({"targetLogIsValid": False}) == False
        assert self.failedGetLogFileDirectory.from_dict(data) == False