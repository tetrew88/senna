"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFilePath import *

class Test_failedGetJsonLogFilePath_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFilePath

            attribute:
                failedGetJsonLogFilePath: class to test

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
        self.failedGetJsonLogFilePath = FailedGetJsonLogFilePath(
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
            event="failed get json log file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonLogFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonLogFilePath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFilePathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonLogFilePath, FailedGetJsonLogFilePath)
        assert isinstance(self.failedGetJsonLogFilePath, FileInformationError)
        assert isinstance(self.failedGetJsonLogFilePath, FileAccessError)
        assert isinstance(self.failedGetJsonLogFilePath, ClassAccessError)
        assert isinstance(self.failedGetJsonLogFilePath, ClassAccessEvent)
        assert isinstance(self.failedGetJsonLogFilePath, ClassError)
        assert isinstance(self.failedGetJsonLogFilePath, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFilePath, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFilePath, ClassEvent)
        assert isinstance(self.failedGetJsonLogFilePath, Error)
        assert isinstance(self.failedGetJsonLogFilePath, Event)
        assert isinstance(self.failedGetJsonLogFilePath, MainClass)
        assert isinstance(self.failedGetJsonLogFilePath, Exception)

        assert self.failedGetJsonLogFilePath.id == 1
        assert self.failedGetJsonLogFilePath.accessorName == "testAccessor"
        assert self.failedGetJsonLogFilePath.accessType == "get"
        assert self.failedGetJsonLogFilePath.targetId == 42
        assert self.failedGetJsonLogFilePath.eventType == "jsonLogFileInformationError"
        assert self.failedGetJsonLogFilePath.event == "failed get json log file path"
        assert self.failedGetJsonLogFilePath.eventCode == 500
        assert self.failedGetJsonLogFilePath.classType == "FailedGetJsonLogFilePath"
        assert self.failedGetJsonLogFilePath.className == "FailedGetJsonLogFilePath"
        assert self.failedGetJsonLogFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonLogFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileInformationError"
        assert defaultErr.event == "failed get json log file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonLogFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonLogFilePath):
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
            FailedGetJsonLogFilePath(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonLogFilePath.to_dict()
        createdError = FailedGetJsonLogFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonLogFilePath)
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
            FailedGetJsonLogFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFilePath.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonLogFilePath.to_json()
        createdError = FailedGetJsonLogFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonLogFilePath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFilePath.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonLogFilePath.to_bytes()
        createdError = FailedGetJsonLogFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonLogFilePath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFilePath.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonLogFilePath.set_target_from_file, self.failedGetJsonLogFilePath.set_target_from_instance):
            self.failedGetJsonLogFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFilePath.targetId == 55
            assert self.failedGetJsonLogFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFilePath.targetClassName == "CustomFile"
            assert self.failedGetJsonLogFilePath.targetClassId == 12
            assert self.failedGetJsonLogFilePath.targetClassCode == 0x120
            assert self.failedGetJsonLogFilePath.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFilePath.targetFileName == sourceFile.fileName
            assert self.failedGetJsonLogFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonLogFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonLogFilePath.targetId == 55
            assert self.failedGetJsonLogFilePath.targetFileSize == sourceFile.fileSize

        self.failedGetJsonLogFilePath.lock()
        assert self.failedGetJsonLogFilePath.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonLogFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonLogFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonLogFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonLogFilePath.update({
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
        assert self.failedGetJsonLogFilePath.targetFilePath == "data/updated.log"
        assert self.failedGetJsonLogFilePath.targetFileName == "updated.log"
        assert self.failedGetJsonLogFilePath.targetFileSize == 88
        assert self.failedGetJsonLogFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonLogFilePath.targetId == 43
        assert self.failedGetJsonLogFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonLogFilePath(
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
            event="failed get json log file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFilePath_identity",
            description="instance of failed get json log file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json log file path error_identity",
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
                FailedGetJsonLogFilePath.__init_from_dict__(instance.to_dict()),
                FailedGetJsonLogFilePath.__init_from_json__(instance.to_json()),
                FailedGetJsonLogFilePath.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonLogFilePath, FileEvent)
        assert isinstance(self.failedGetJsonLogFilePath, FileError)
        assert isinstance(self.failedGetJsonLogFilePath, FileAccessError)
        assert isinstance(self.failedGetJsonLogFilePath, FileInformationError)
        assert isinstance(self.failedGetJsonLogFilePath, FailedGetFilePath)
        assert isinstance(self.failedGetJsonLogFilePath, JsonFileEvent)
        assert isinstance(self.failedGetJsonLogFilePath, JsonFileError)
        assert isinstance(self.failedGetJsonLogFilePath, JsonFileAccessError)
        assert isinstance(self.failedGetJsonLogFilePath, JsonFileInformationError)
        assert isinstance(self.failedGetJsonLogFilePath, FailedGetJsonFilePath)
        assert isinstance(self.failedGetJsonLogFilePath, LogFileEvent)
        assert isinstance(self.failedGetJsonLogFilePath, LogFileError)
        assert isinstance(self.failedGetJsonLogFilePath, LogFileAccessError)
        assert isinstance(self.failedGetJsonLogFilePath, LogFileInformationError)
        assert isinstance(self.failedGetJsonLogFilePath, FailedGetLogFilePath)
        assert isinstance(self.failedGetJsonLogFilePath, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFilePath, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFilePath, JsonLogFileAccessError)
        assert isinstance(self.failedGetJsonLogFilePath, JsonLogFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonLogFilePath.set_target_from_file, self.failedGetJsonLogFilePath.set_target_from_instance):
            self.failedGetJsonLogFilePath.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFilePath.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFilePath.targetJsonIsValid == True
            assert self.failedGetJsonLogFilePath.targetJsonRootType == "lines"
            assert self.failedGetJsonLogFilePath.targetJsonLength == 2

            checksum = self.failedGetJsonLogFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFilePath.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonLogFilePath()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFilePath, attrName, newValue)
            assert getattr(self.failedGetJsonLogFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFilePath, attrName, badValue)

            assert getattr(self.failedGetJsonLogFilePath, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFilePath, attrName)
            assert getattr(self.failedGetJsonLogFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFilePath.check_attributes_conformity() == False
            assert self.failedGetJsonLogFilePath.to_dict() == {}
            assert str(self.failedGetJsonLogFilePath) == "class not conform"

            setattr(self.failedGetJsonLogFilePath, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFilePath.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonLogFilePath.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonLogFilePath.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonLogFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFilePath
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

        for setTarget in (self.failedGetJsonLogFilePath.set_target_from_file, self.failedGetJsonLogFilePath.set_target_from_instance):
            self.failedGetJsonLogFilePath.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFilePath.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFilePath.targetLogIsValid == True
            assert self.failedGetJsonLogFilePath.targetLogEntryCount == 2
            assert self.failedGetJsonLogFilePath.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetJsonLogFilePath.targetLogIsValid == False
            assert self.failedGetJsonLogFilePath.targetLogEntryCount == 2
            assert self.failedGetJsonLogFilePath.targetLogDamagedLineCount == 1

            checksum = self.failedGetJsonLogFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFilePath.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetJsonLogFilePath()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFilePath(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFilePath, attrName, newValue)
            assert getattr(self.failedGetJsonLogFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFilePath, attrName, badValue)

            assert getattr(self.failedGetJsonLogFilePath, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFilePath, attrName)
            assert getattr(self.failedGetJsonLogFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFilePath.check_attributes_conformity() == False
            assert self.failedGetJsonLogFilePath.to_dict() == {}
            assert str(self.failedGetJsonLogFilePath) == "class not conform"

            setattr(self.failedGetJsonLogFilePath, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFilePath.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetJsonLogFilePath.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetJsonLogFilePath.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetJsonLogFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFilePath
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetJsonLogFilePath.to_dict()
        checksum = self.failedGetJsonLogFilePath.checksum

        assert self.failedGetJsonLogFilePath.update("not_a_dict") == False
        assert self.failedGetJsonLogFilePath.update({"unknownKey": 1}) == False
        assert self.failedGetJsonLogFilePath.from_dict("not_a_dict") == False
        assert self.failedGetJsonLogFilePath.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFilePath.checksum == checksum

        with mock.patch.object(FailedGetJsonFilePath, "to_dict", return_value=False):
            assert self.failedGetJsonLogFilePath.to_dict() == {}
        with mock.patch.object(FailedGetJsonFilePath, "from_dict", return_value=False):
            assert self.failedGetJsonLogFilePath.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonLogFilePath.check_attributes_conformity() == False

        self.failedGetJsonLogFilePath.lock()
        assert self.failedGetJsonLogFilePath.update({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFilePath.from_dict(data) == False