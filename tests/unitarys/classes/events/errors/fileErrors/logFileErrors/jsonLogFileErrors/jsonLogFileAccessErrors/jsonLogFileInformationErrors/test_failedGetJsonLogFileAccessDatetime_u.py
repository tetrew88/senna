"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileAccessDatetime import *

class Test_failedGetJsonLogFileAccessDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileAccessDatetime

            attribute:
                failedGetJsonLogFileAccessDatetime: class to test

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
        self.failedGetJsonLogFileAccessDatetime = FailedGetJsonLogFileAccessDatetime(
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
            event="failed get json log file access datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonLogFileAccessDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonLogFileAccessDatetime",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileAccessDatetimeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FailedGetJsonLogFileAccessDatetime)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, ClassAccessError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, ClassError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, ClassEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, Error)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, Event)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, MainClass)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, Exception)

        assert self.failedGetJsonLogFileAccessDatetime.id == 1
        assert self.failedGetJsonLogFileAccessDatetime.accessorName == "testAccessor"
        assert self.failedGetJsonLogFileAccessDatetime.accessType == "get"
        assert self.failedGetJsonLogFileAccessDatetime.targetId == 42
        assert self.failedGetJsonLogFileAccessDatetime.eventType == "jsonLogFileInformationError"
        assert self.failedGetJsonLogFileAccessDatetime.event == "failed get json log file access datetime"
        assert self.failedGetJsonLogFileAccessDatetime.eventCode == 500
        assert self.failedGetJsonLogFileAccessDatetime.classType == "FailedGetJsonLogFileAccessDatetime"
        assert self.failedGetJsonLogFileAccessDatetime.className == "FailedGetJsonLogFileAccessDatetime"
        assert self.failedGetJsonLogFileAccessDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonLogFileAccessDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileInformationError"
        assert defaultErr.event == "failed get json log file access datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonLogFileAccessDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonLogFileAccessDatetime):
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
            FailedGetJsonLogFileAccessDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonLogFileAccessDatetime.to_dict()
        createdError = FailedGetJsonLogFileAccessDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonLogFileAccessDatetime)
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
            FailedGetJsonLogFileAccessDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileAccessDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonLogFileAccessDatetime.to_json()
        createdError = FailedGetJsonLogFileAccessDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonLogFileAccessDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileAccessDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonLogFileAccessDatetime.to_bytes()
        createdError = FailedGetJsonLogFileAccessDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonLogFileAccessDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileAccessDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonLogFileAccessDatetime.set_target_from_file, self.failedGetJsonLogFileAccessDatetime.set_target_from_instance):
            self.failedGetJsonLogFileAccessDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileAccessDatetime.targetId == 55
            assert self.failedGetJsonLogFileAccessDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileAccessDatetime.targetClassName == "CustomFile"
            assert self.failedGetJsonLogFileAccessDatetime.targetClassId == 12
            assert self.failedGetJsonLogFileAccessDatetime.targetClassCode == 0x120
            assert self.failedGetJsonLogFileAccessDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileAccessDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetJsonLogFileAccessDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonLogFileAccessDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonLogFileAccessDatetime.targetId == 55
            assert self.failedGetJsonLogFileAccessDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetJsonLogFileAccessDatetime.lock()
        assert self.failedGetJsonLogFileAccessDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonLogFileAccessDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonLogFileAccessDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonLogFileAccessDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonLogFileAccessDatetime.update({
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
        assert self.failedGetJsonLogFileAccessDatetime.targetFilePath == "data/updated.log"
        assert self.failedGetJsonLogFileAccessDatetime.targetFileName == "updated.log"
        assert self.failedGetJsonLogFileAccessDatetime.targetFileSize == 88
        assert self.failedGetJsonLogFileAccessDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonLogFileAccessDatetime.targetId == 43
        assert self.failedGetJsonLogFileAccessDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonLogFileAccessDatetime(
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
            event="failed get json log file access datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileAccessDatetime_identity",
            description="instance of failed get json log file access datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileAccessDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json log file access datetime error_identity",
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
                FailedGetJsonLogFileAccessDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetJsonLogFileAccessDatetime.__init_from_json__(instance.to_json()),
                FailedGetJsonLogFileAccessDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FileEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FileError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FailedGetFileAccessDatetime)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonFileEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonFileError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonFileAccessError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonFileInformationError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FailedGetJsonFileAccessDatetime)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, LogFileEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, LogFileError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, LogFileAccessError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, LogFileInformationError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, FailedGetLogFileAccessDatetime)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonLogFileAccessError)
        assert isinstance(self.failedGetJsonLogFileAccessDatetime, JsonLogFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonLogFileAccessDatetime.set_target_from_file, self.failedGetJsonLogFileAccessDatetime.set_target_from_instance):
            self.failedGetJsonLogFileAccessDatetime.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileAccessDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileAccessDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileAccessDatetime.targetJsonIsValid == True
            assert self.failedGetJsonLogFileAccessDatetime.targetJsonRootType == "lines"
            assert self.failedGetJsonLogFileAccessDatetime.targetJsonLength == 2

            checksum = self.failedGetJsonLogFileAccessDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFileAccessDatetime.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonLogFileAccessDatetime()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFileAccessDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonLogFileAccessDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFileAccessDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonLogFileAccessDatetime, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFileAccessDatetime, attrName)
            assert getattr(self.failedGetJsonLogFileAccessDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFileAccessDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFileAccessDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFileAccessDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonLogFileAccessDatetime.to_dict() == {}
            assert str(self.failedGetJsonLogFileAccessDatetime) == "class not conform"

            setattr(self.failedGetJsonLogFileAccessDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFileAccessDatetime.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonLogFileAccessDatetime.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonLogFileAccessDatetime.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonLogFileAccessDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFileAccessDatetime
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

        for setTarget in (self.failedGetJsonLogFileAccessDatetime.set_target_from_file, self.failedGetJsonLogFileAccessDatetime.set_target_from_instance):
            self.failedGetJsonLogFileAccessDatetime.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileAccessDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileAccessDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileAccessDatetime.targetLogIsValid == True
            assert self.failedGetJsonLogFileAccessDatetime.targetLogEntryCount == 2
            assert self.failedGetJsonLogFileAccessDatetime.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetJsonLogFileAccessDatetime.targetLogIsValid == False
            assert self.failedGetJsonLogFileAccessDatetime.targetLogEntryCount == 2
            assert self.failedGetJsonLogFileAccessDatetime.targetLogDamagedLineCount == 1

            checksum = self.failedGetJsonLogFileAccessDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFileAccessDatetime.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetJsonLogFileAccessDatetime()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileAccessDatetime(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFileAccessDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonLogFileAccessDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFileAccessDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonLogFileAccessDatetime, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFileAccessDatetime, attrName)
            assert getattr(self.failedGetJsonLogFileAccessDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFileAccessDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFileAccessDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFileAccessDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonLogFileAccessDatetime.to_dict() == {}
            assert str(self.failedGetJsonLogFileAccessDatetime) == "class not conform"

            setattr(self.failedGetJsonLogFileAccessDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFileAccessDatetime.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetJsonLogFileAccessDatetime.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetJsonLogFileAccessDatetime.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetJsonLogFileAccessDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFileAccessDatetime
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetJsonLogFileAccessDatetime.to_dict()
        checksum = self.failedGetJsonLogFileAccessDatetime.checksum

        assert self.failedGetJsonLogFileAccessDatetime.update("not_a_dict") == False
        assert self.failedGetJsonLogFileAccessDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetJsonLogFileAccessDatetime.from_dict("not_a_dict") == False
        assert self.failedGetJsonLogFileAccessDatetime.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFileAccessDatetime.checksum == checksum

        with mock.patch.object(FailedGetJsonFileAccessDatetime, "to_dict", return_value=False):
            assert self.failedGetJsonLogFileAccessDatetime.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileAccessDatetime, "from_dict", return_value=False):
            assert self.failedGetJsonLogFileAccessDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileAccessDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonLogFileAccessDatetime.check_attributes_conformity() == False

        self.failedGetJsonLogFileAccessDatetime.lock()
        assert self.failedGetJsonLogFileAccessDatetime.update({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFileAccessDatetime.from_dict(data) == False