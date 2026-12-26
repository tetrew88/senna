"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileDirectory import *

class Test_failedGetJsonLogFileDirectory_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileDirectory

            attribute:
                failedGetJsonLogFileDirectory: class to test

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
        self.failedGetJsonLogFileDirectory = FailedGetJsonLogFileDirectory(
            id=1,
            accessorName="testAccessor",
            accessType="get",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileInformationError",
            event="failed get json log file directory",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonLogFileDirectory",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonLogFileDirectory",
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
        assert isinstance(self.failedGetJsonLogFileDirectory, FailedGetJsonLogFileDirectory)
        assert isinstance(self.failedGetJsonLogFileDirectory, FileInformationError)
        assert isinstance(self.failedGetJsonLogFileDirectory, FileAccessError)
        assert isinstance(self.failedGetJsonLogFileDirectory, ClassAccessError)
        assert isinstance(self.failedGetJsonLogFileDirectory, ClassAccessEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, ClassError)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, ClassEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, Error)
        assert isinstance(self.failedGetJsonLogFileDirectory, Event)
        assert isinstance(self.failedGetJsonLogFileDirectory, MainClass)
        assert isinstance(self.failedGetJsonLogFileDirectory, Exception)

        assert self.failedGetJsonLogFileDirectory.id == 1
        assert self.failedGetJsonLogFileDirectory.accessorName == "testAccessor"
        assert self.failedGetJsonLogFileDirectory.accessType == "get"
        assert self.failedGetJsonLogFileDirectory.targetId == 42
        assert self.failedGetJsonLogFileDirectory.eventType == "jsonLogFileInformationError"
        assert self.failedGetJsonLogFileDirectory.event == "failed get json log file directory"
        assert self.failedGetJsonLogFileDirectory.eventCode == 500
        assert self.failedGetJsonLogFileDirectory.classType == "FailedGetJsonLogFileDirectory"
        assert self.failedGetJsonLogFileDirectory.className == "FailedGetJsonLogFileDirectory"
        assert self.failedGetJsonLogFileDirectory.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonLogFileDirectory(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileInformationError"
        assert defaultErr.event == "failed get json log file directory"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonLogFileDirectory"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonLogFileDirectory):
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
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(JsonLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonLogFileDirectory.to_dict()
        createdError = FailedGetJsonLogFileDirectory.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonLogFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileDirectory.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonLogFileDirectory.to_json()
        createdError = FailedGetJsonLogFileDirectory.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonLogFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileDirectory.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonLogFileDirectory.to_bytes()
        createdError = FailedGetJsonLogFileDirectory.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonLogFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileDirectory.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedGetJsonLogFileDirectory.set_target_from_file, self.failedGetJsonLogFileDirectory.set_target_from_instance):
            self.failedGetJsonLogFileDirectory.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileDirectory.targetId == 55
            assert self.failedGetJsonLogFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileDirectory.targetClassName == "CustomFile"
            assert self.failedGetJsonLogFileDirectory.targetClassId == 12
            assert self.failedGetJsonLogFileDirectory.targetClassCode == 0x120
            assert self.failedGetJsonLogFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileDirectory.targetFileName == sourceFile.fileName
            assert self.failedGetJsonLogFileDirectory.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonLogFileDirectory.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonLogFileDirectory.targetId == 55
            assert self.failedGetJsonLogFileDirectory.targetFileSize == sourceFile.fileSize

        self.failedGetJsonLogFileDirectory.lock()
        assert self.failedGetJsonLogFileDirectory.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonLogFileDirectory.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonLogFileDirectory.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonLogFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonLogFileDirectory.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.failedGetJsonLogFileDirectory.targetFilePath == "data/updated.log"
        assert self.failedGetJsonLogFileDirectory.targetFileName == "updated.log"
        assert self.failedGetJsonLogFileDirectory.targetFileSize == 88
        assert self.failedGetJsonLogFileDirectory.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonLogFileDirectory.targetId == 43
        assert self.failedGetJsonLogFileDirectory.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonLogFileDirectory(
            accessorName="_identity",
            accessType="get_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed get json log file directory_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileDirectory_identity",
            description="instance of failed get json log file directory error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileDirectory_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json log file directory error_identity",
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
                FailedGetJsonLogFileDirectory.__init_from_dict__(instance.to_dict()),
                FailedGetJsonLogFileDirectory.__init_from_json__(instance.to_json()),
                FailedGetJsonLogFileDirectory.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedGetJsonLogFileDirectory, FileEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, FileError)
        assert isinstance(self.failedGetJsonLogFileDirectory, FileAccessError)
        assert isinstance(self.failedGetJsonLogFileDirectory, FileInformationError)
        assert isinstance(self.failedGetJsonLogFileDirectory, FailedGetFileDirectory)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonFileEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonFileError)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonFileAccessError)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonFileInformationError)
        assert isinstance(self.failedGetJsonLogFileDirectory, FailedGetJsonFileDirectory)
        assert isinstance(self.failedGetJsonLogFileDirectory, LogFileEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, LogFileError)
        assert isinstance(self.failedGetJsonLogFileDirectory, LogFileAccessError)
        assert isinstance(self.failedGetJsonLogFileDirectory, LogFileInformationError)
        assert isinstance(self.failedGetJsonLogFileDirectory, FailedGetLogFileDirectory)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonLogFileAccessError)
        assert isinstance(self.failedGetJsonLogFileDirectory, JsonLogFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonLogFileDirectory.set_target_from_file, self.failedGetJsonLogFileDirectory.set_target_from_instance):
            self.failedGetJsonLogFileDirectory.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileDirectory.targetJsonIsValid == True
            assert self.failedGetJsonLogFileDirectory.targetJsonRootType == "lines"
            assert self.failedGetJsonLogFileDirectory.targetJsonLength == 2

            checksum = self.failedGetJsonLogFileDirectory.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFileDirectory.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonLogFileDirectory()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFileDirectory, attrName, newValue)
            assert getattr(self.failedGetJsonLogFileDirectory, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFileDirectory, attrName, badValue)

            assert getattr(self.failedGetJsonLogFileDirectory, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFileDirectory, attrName)
            assert getattr(self.failedGetJsonLogFileDirectory, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFileDirectory, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFileDirectory, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFileDirectory.check_attributes_conformity() == False
            assert self.failedGetJsonLogFileDirectory.to_dict() == {}
            assert str(self.failedGetJsonLogFileDirectory) == "class not conform"

            setattr(self.failedGetJsonLogFileDirectory, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFileDirectory.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonLogFileDirectory.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonLogFileDirectory.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonLogFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFileDirectory
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.failedGetJsonLogFileDirectory.set_target_from_file, self.failedGetJsonLogFileDirectory.set_target_from_instance):
            self.failedGetJsonLogFileDirectory.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileDirectory.targetLogIsValid == True
            assert self.failedGetJsonLogFileDirectory.targetLogEntryCount == 2
            assert self.failedGetJsonLogFileDirectory.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetJsonLogFileDirectory.targetLogIsValid == False
            assert self.failedGetJsonLogFileDirectory.targetLogEntryCount == 2
            assert self.failedGetJsonLogFileDirectory.targetLogDamagedLineCount == 1

            checksum = self.failedGetJsonLogFileDirectory.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFileDirectory.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetJsonLogFileDirectory()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileDirectory(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFileDirectory, attrName, newValue)
            assert getattr(self.failedGetJsonLogFileDirectory, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFileDirectory, attrName, badValue)

            assert getattr(self.failedGetJsonLogFileDirectory, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFileDirectory, attrName)
            assert getattr(self.failedGetJsonLogFileDirectory, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFileDirectory, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFileDirectory, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFileDirectory.check_attributes_conformity() == False
            assert self.failedGetJsonLogFileDirectory.to_dict() == {}
            assert str(self.failedGetJsonLogFileDirectory) == "class not conform"

            setattr(self.failedGetJsonLogFileDirectory, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFileDirectory.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetJsonLogFileDirectory.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetJsonLogFileDirectory.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetJsonLogFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFileDirectory
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetJsonLogFileDirectory.to_dict()
        checksum = self.failedGetJsonLogFileDirectory.checksum

        assert self.failedGetJsonLogFileDirectory.update("not_a_dict") == False
        assert self.failedGetJsonLogFileDirectory.update({"unknownKey": 1}) == False
        assert self.failedGetJsonLogFileDirectory.from_dict("not_a_dict") == False
        assert self.failedGetJsonLogFileDirectory.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFileDirectory.checksum == checksum

        with mock.patch.object(FailedGetJsonFileDirectory, "to_dict", return_value=False):
            assert self.failedGetJsonLogFileDirectory.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileDirectory, "from_dict", return_value=False):
            assert self.failedGetJsonLogFileDirectory.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileDirectory, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonLogFileDirectory.check_attributes_conformity() == False

        self.failedGetJsonLogFileDirectory.lock()
        assert self.failedGetJsonLogFileDirectory.update({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFileDirectory.from_dict(data) == False