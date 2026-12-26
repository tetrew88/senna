"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileModificationDatetime import *

class Test_failedGetJsonLogFileModificationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileModificationDatetime

            attribute:
                failedGetJsonLogFileModificationDatetime: class to test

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
        self.failedGetJsonLogFileModificationDatetime = FailedGetJsonLogFileModificationDatetime(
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
            event="failed get json log file modification datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetJsonLogFileModificationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetJsonLogFileModificationDatetime",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileModificationDatetimeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FailedGetJsonLogFileModificationDatetime)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, ClassAccessError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, ClassError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, ClassEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, Error)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, Event)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, MainClass)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, Exception)

        assert self.failedGetJsonLogFileModificationDatetime.id == 1
        assert self.failedGetJsonLogFileModificationDatetime.accessorName == "testAccessor"
        assert self.failedGetJsonLogFileModificationDatetime.accessType == "get"
        assert self.failedGetJsonLogFileModificationDatetime.targetId == 42
        assert self.failedGetJsonLogFileModificationDatetime.eventType == "jsonLogFileInformationError"
        assert self.failedGetJsonLogFileModificationDatetime.event == "failed get json log file modification datetime"
        assert self.failedGetJsonLogFileModificationDatetime.eventCode == 500
        assert self.failedGetJsonLogFileModificationDatetime.classType == "FailedGetJsonLogFileModificationDatetime"
        assert self.failedGetJsonLogFileModificationDatetime.className == "FailedGetJsonLogFileModificationDatetime"
        assert self.failedGetJsonLogFileModificationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileInformationError"
        assert defaultErr.event == "failed get json log file modification datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetJsonLogFileModificationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetJsonLogFileModificationDatetime):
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
            FailedGetJsonLogFileModificationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetJsonLogFileModificationDatetime.to_dict()
        createdError = FailedGetJsonLogFileModificationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetJsonLogFileModificationDatetime)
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
            FailedGetJsonLogFileModificationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileModificationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetJsonLogFileModificationDatetime.to_json()
        createdError = FailedGetJsonLogFileModificationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetJsonLogFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileModificationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetJsonLogFileModificationDatetime.to_bytes()
        createdError = FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetJsonLogFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetJsonLogFileModificationDatetime.set_target_from_file, self.failedGetJsonLogFileModificationDatetime.set_target_from_instance):
            self.failedGetJsonLogFileModificationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileModificationDatetime.targetId == 55
            assert self.failedGetJsonLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileModificationDatetime.targetClassName == "CustomFile"
            assert self.failedGetJsonLogFileModificationDatetime.targetClassId == 12
            assert self.failedGetJsonLogFileModificationDatetime.targetClassCode == 0x120
            assert self.failedGetJsonLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileModificationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetJsonLogFileModificationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetJsonLogFileModificationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetJsonLogFileModificationDatetime.targetId == 55
            assert self.failedGetJsonLogFileModificationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetJsonLogFileModificationDatetime.lock()
        assert self.failedGetJsonLogFileModificationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetJsonLogFileModificationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetJsonLogFileModificationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetJsonLogFileModificationDatetime.update({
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
        assert self.failedGetJsonLogFileModificationDatetime.targetFilePath == "data/updated.log"
        assert self.failedGetJsonLogFileModificationDatetime.targetFileName == "updated.log"
        assert self.failedGetJsonLogFileModificationDatetime.targetFileSize == 88
        assert self.failedGetJsonLogFileModificationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetJsonLogFileModificationDatetime.targetId == 43
        assert self.failedGetJsonLogFileModificationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonLogFileModificationDatetime(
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
            event="failed get json log file modification datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileModificationDatetime_identity",
            description="instance of failed get json log file modification datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileModificationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json log file modification datetime error_identity",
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
                FailedGetJsonLogFileModificationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetJsonLogFileModificationDatetime.__init_from_json__(instance.to_json()),
                FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FileEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FileError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FailedGetFileModificationDatetime)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonFileEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonFileError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonFileAccessError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonFileInformationError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FailedGetJsonFileModificationDatetime)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, LogFileEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, LogFileError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, LogFileAccessError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, LogFileInformationError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, FailedGetLogFileModificationDatetime)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonLogFileEvent)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonLogFileError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonLogFileAccessError)
        assert isinstance(self.failedGetJsonLogFileModificationDatetime, JsonLogFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedGetJsonLogFileModificationDatetime.set_target_from_file, self.failedGetJsonLogFileModificationDatetime.set_target_from_instance):
            self.failedGetJsonLogFileModificationDatetime.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileModificationDatetime.targetJsonIsValid == True
            assert self.failedGetJsonLogFileModificationDatetime.targetJsonRootType == "lines"
            assert self.failedGetJsonLogFileModificationDatetime.targetJsonLength == 2

            checksum = self.failedGetJsonLogFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFileModificationDatetime.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedGetJsonLogFileModificationDatetime()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonLogFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonLogFileModificationDatetime, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFileModificationDatetime, attrName)
            assert getattr(self.failedGetJsonLogFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonLogFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetJsonLogFileModificationDatetime) == "class not conform"

            setattr(self.failedGetJsonLogFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFileModificationDatetime.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedGetJsonLogFileModificationDatetime.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedGetJsonLogFileModificationDatetime.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFileModificationDatetime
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

        for setTarget in (self.failedGetJsonLogFileModificationDatetime.set_target_from_file, self.failedGetJsonLogFileModificationDatetime.set_target_from_instance):
            self.failedGetJsonLogFileModificationDatetime.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetJsonLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetJsonLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetJsonLogFileModificationDatetime.targetLogIsValid == True
            assert self.failedGetJsonLogFileModificationDatetime.targetLogEntryCount == 2
            assert self.failedGetJsonLogFileModificationDatetime.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetJsonLogFileModificationDatetime.targetLogIsValid == False
            assert self.failedGetJsonLogFileModificationDatetime.targetLogEntryCount == 2
            assert self.failedGetJsonLogFileModificationDatetime.targetLogDamagedLineCount == 1

            checksum = self.failedGetJsonLogFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetJsonLogFileModificationDatetime.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetJsonLogFileModificationDatetime()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetJsonLogFileModificationDatetime(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetJsonLogFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetJsonLogFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetJsonLogFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetJsonLogFileModificationDatetime, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetJsonLogFileModificationDatetime, attrName)
            assert getattr(self.failedGetJsonLogFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetJsonLogFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetJsonLogFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetJsonLogFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetJsonLogFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetJsonLogFileModificationDatetime) == "class not conform"

            setattr(self.failedGetJsonLogFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetJsonLogFileModificationDatetime.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetJsonLogFileModificationDatetime.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetJsonLogFileModificationDatetime.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetJsonLogFileModificationDatetime
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetJsonLogFileModificationDatetime.to_dict()
        checksum = self.failedGetJsonLogFileModificationDatetime.checksum

        assert self.failedGetJsonLogFileModificationDatetime.update("not_a_dict") == False
        assert self.failedGetJsonLogFileModificationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetJsonLogFileModificationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetJsonLogFileModificationDatetime.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFileModificationDatetime.checksum == checksum

        with mock.patch.object(FailedGetJsonFileModificationDatetime, "to_dict", return_value=False):
            assert self.failedGetJsonLogFileModificationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetJsonFileModificationDatetime, "from_dict", return_value=False):
            assert self.failedGetJsonLogFileModificationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetJsonFileModificationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetJsonLogFileModificationDatetime.check_attributes_conformity() == False

        self.failedGetJsonLogFileModificationDatetime.lock()
        assert self.failedGetJsonLogFileModificationDatetime.update({"targetLogIsValid": False}) == False
        assert self.failedGetJsonLogFileModificationDatetime.from_dict(data) == False