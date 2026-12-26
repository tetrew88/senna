"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileRealPath import *

class Test_failedGetLogFileRealPath_u(unittest.TestCase):
    """
        testing class of the FailedGetLogFileRealPath

            attribute:
                failedGetLogFileRealPath: class to test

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
        self.failedGetLogFileRealPath = FailedGetLogFileRealPath(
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
            event="failed get log file real path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetLogFileRealPath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetLogFileRealPath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileRealPathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetLogFileRealPath, FailedGetLogFileRealPath)
        assert isinstance(self.failedGetLogFileRealPath, FileInformationError)
        assert isinstance(self.failedGetLogFileRealPath, FileAccessError)
        assert isinstance(self.failedGetLogFileRealPath, ClassAccessError)
        assert isinstance(self.failedGetLogFileRealPath, ClassAccessEvent)
        assert isinstance(self.failedGetLogFileRealPath, ClassError)
        assert isinstance(self.failedGetLogFileRealPath, LogFileError)
        assert isinstance(self.failedGetLogFileRealPath, LogFileEvent)
        assert isinstance(self.failedGetLogFileRealPath, ClassEvent)
        assert isinstance(self.failedGetLogFileRealPath, Error)
        assert isinstance(self.failedGetLogFileRealPath, Event)
        assert isinstance(self.failedGetLogFileRealPath, MainClass)
        assert isinstance(self.failedGetLogFileRealPath, Exception)

        assert self.failedGetLogFileRealPath.id == 1
        assert self.failedGetLogFileRealPath.accessorName == "testAccessor"
        assert self.failedGetLogFileRealPath.accessType == "get"
        assert self.failedGetLogFileRealPath.targetId == 42
        assert self.failedGetLogFileRealPath.eventType == "logFileInformationError"
        assert self.failedGetLogFileRealPath.event == "failed get log file real path"
        assert self.failedGetLogFileRealPath.eventCode == 500
        assert self.failedGetLogFileRealPath.classType == "FailedGetLogFileRealPath"
        assert self.failedGetLogFileRealPath.className == "FailedGetLogFileRealPath"
        assert self.failedGetLogFileRealPath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetLogFileRealPath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileInformationError"
        assert defaultErr.event == "failed get log file real path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetLogFileRealPath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetLogFileRealPath):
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
            FailedGetLogFileRealPath(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetLogFileRealPath.to_dict()
        createdError = FailedGetLogFileRealPath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetLogFileRealPath)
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
            FailedGetLogFileRealPath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileRealPath.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetLogFileRealPath.to_json()
        createdError = FailedGetLogFileRealPath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetLogFileRealPath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileRealPath.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetLogFileRealPath.to_bytes()
        createdError = FailedGetLogFileRealPath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetLogFileRealPath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileRealPath.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetLogFileRealPath.set_target_from_file, self.failedGetLogFileRealPath.set_target_from_instance):
            self.failedGetLogFileRealPath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetLogFileRealPath.targetId == 55
            assert self.failedGetLogFileRealPath.targetClassUuid == sourceFile.uuid
            assert self.failedGetLogFileRealPath.targetClassName == "CustomFile"
            assert self.failedGetLogFileRealPath.targetClassId == 12
            assert self.failedGetLogFileRealPath.targetClassCode == 0x120
            assert self.failedGetLogFileRealPath.targetFilePath == sourceFile.filePath
            assert self.failedGetLogFileRealPath.targetFileName == sourceFile.fileName
            assert self.failedGetLogFileRealPath.targetFileSize == sourceFile.fileSize
            assert self.failedGetLogFileRealPath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetLogFileRealPath.targetId == 55
            assert self.failedGetLogFileRealPath.targetFileSize == sourceFile.fileSize

        self.failedGetLogFileRealPath.lock()
        assert self.failedGetLogFileRealPath.set_target_from_file(sourceFile) == False
        assert self.failedGetLogFileRealPath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetLogFileRealPath.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetLogFileRealPath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetLogFileRealPath.update({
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
        assert self.failedGetLogFileRealPath.targetFilePath == "data/updated.log"
        assert self.failedGetLogFileRealPath.targetFileName == "updated.log"
        assert self.failedGetLogFileRealPath.targetFileSize == 88
        assert self.failedGetLogFileRealPath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetLogFileRealPath.targetId == 43
        assert self.failedGetLogFileRealPath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetLogFileRealPath(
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
            event="failed get log file real path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileRealPath_identity",
            description="instance of failed get log file real path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileRealPath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get log file real path error_identity",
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
                FailedGetLogFileRealPath.__init_from_dict__(instance.to_dict()),
                FailedGetLogFileRealPath.__init_from_json__(instance.to_json()),
                FailedGetLogFileRealPath.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetLogFileRealPath, FileEvent)
        assert isinstance(self.failedGetLogFileRealPath, FileError)
        assert isinstance(self.failedGetLogFileRealPath, FileAccessError)
        assert isinstance(self.failedGetLogFileRealPath, FileInformationError)
        assert isinstance(self.failedGetLogFileRealPath, FailedGetFileRealPath)
        assert isinstance(self.failedGetLogFileRealPath, LogFileEvent)
        assert isinstance(self.failedGetLogFileRealPath, LogFileError)
        assert isinstance(self.failedGetLogFileRealPath, LogFileAccessError)
        assert isinstance(self.failedGetLogFileRealPath, LogFileInformationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetLogFileRealPath.set_target_from_file, self.failedGetLogFileRealPath.set_target_from_instance):
            self.failedGetLogFileRealPath.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetLogFileRealPath.targetClassUuid == sourceFile.uuid
            assert self.failedGetLogFileRealPath.targetFilePath == sourceFile.filePath
            assert self.failedGetLogFileRealPath.targetLogIsValid == True
            assert self.failedGetLogFileRealPath.targetLogEntryCount == 2
            assert self.failedGetLogFileRealPath.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetLogFileRealPath.targetLogIsValid == False
            assert self.failedGetLogFileRealPath.targetLogEntryCount == 2
            assert self.failedGetLogFileRealPath.targetLogDamagedLineCount == 1

            checksum = self.failedGetLogFileRealPath.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetLogFileRealPath.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetLogFileRealPath()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetLogFileRealPath(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetLogFileRealPath, attrName, newValue)
            assert getattr(self.failedGetLogFileRealPath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetLogFileRealPath, attrName, badValue)

            assert getattr(self.failedGetLogFileRealPath, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetLogFileRealPath, attrName)
            assert getattr(self.failedGetLogFileRealPath, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetLogFileRealPath, f"_{attrName}", badValue)
            assert getattr(self.failedGetLogFileRealPath, f"check_{attrName}_conformity")() == False
            assert self.failedGetLogFileRealPath.check_attributes_conformity() == False
            assert self.failedGetLogFileRealPath.to_dict() == {}
            assert str(self.failedGetLogFileRealPath) == "class not conform"

            setattr(self.failedGetLogFileRealPath, f"_{attrName}", goodValue)
            assert self.failedGetLogFileRealPath.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetLogFileRealPath.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetLogFileRealPath.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetLogFileRealPath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetLogFileRealPath
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetLogFileRealPath.to_dict()
        checksum = self.failedGetLogFileRealPath.checksum

        assert self.failedGetLogFileRealPath.update("not_a_dict") == False
        assert self.failedGetLogFileRealPath.update({"unknownKey": 1}) == False
        assert self.failedGetLogFileRealPath.from_dict("not_a_dict") == False
        assert self.failedGetLogFileRealPath.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetLogFileRealPath.checksum == checksum

        with mock.patch.object(FailedGetFileRealPath, "to_dict", return_value=False):
            assert self.failedGetLogFileRealPath.to_dict() == {}
        with mock.patch.object(FailedGetFileRealPath, "from_dict", return_value=False):
            assert self.failedGetLogFileRealPath.from_dict(data) == False
        with mock.patch.object(FailedGetFileRealPath, "check_attributes_conformity", return_value=False):
            assert self.failedGetLogFileRealPath.check_attributes_conformity() == False

        self.failedGetLogFileRealPath.lock()
        assert self.failedGetLogFileRealPath.update({"targetLogIsValid": False}) == False
        assert self.failedGetLogFileRealPath.from_dict(data) == False