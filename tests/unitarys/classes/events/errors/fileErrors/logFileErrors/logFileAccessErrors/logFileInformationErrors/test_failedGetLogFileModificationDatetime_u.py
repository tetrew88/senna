"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileModificationDatetime import *

class Test_failedGetLogFileModificationDatetime_u(unittest.TestCase):
    """
        testing class of the FailedGetLogFileModificationDatetime

            attribute:
                failedGetLogFileModificationDatetime: class to test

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
        self.failedGetLogFileModificationDatetime = FailedGetLogFileModificationDatetime(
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
            event="failed get log file modification datetime",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetLogFileModificationDatetime",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetLogFileModificationDatetime",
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
        assert isinstance(self.failedGetLogFileModificationDatetime, FailedGetLogFileModificationDatetime)
        assert isinstance(self.failedGetLogFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetLogFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetLogFileModificationDatetime, ClassAccessError)
        assert isinstance(self.failedGetLogFileModificationDatetime, ClassAccessEvent)
        assert isinstance(self.failedGetLogFileModificationDatetime, ClassError)
        assert isinstance(self.failedGetLogFileModificationDatetime, LogFileError)
        assert isinstance(self.failedGetLogFileModificationDatetime, LogFileEvent)
        assert isinstance(self.failedGetLogFileModificationDatetime, ClassEvent)
        assert isinstance(self.failedGetLogFileModificationDatetime, Error)
        assert isinstance(self.failedGetLogFileModificationDatetime, Event)
        assert isinstance(self.failedGetLogFileModificationDatetime, MainClass)
        assert isinstance(self.failedGetLogFileModificationDatetime, Exception)

        assert self.failedGetLogFileModificationDatetime.id == 1
        assert self.failedGetLogFileModificationDatetime.accessorName == "testAccessor"
        assert self.failedGetLogFileModificationDatetime.accessType == "get"
        assert self.failedGetLogFileModificationDatetime.targetId == 42
        assert self.failedGetLogFileModificationDatetime.eventType == "logFileInformationError"
        assert self.failedGetLogFileModificationDatetime.event == "failed get log file modification datetime"
        assert self.failedGetLogFileModificationDatetime.eventCode == 500
        assert self.failedGetLogFileModificationDatetime.classType == "FailedGetLogFileModificationDatetime"
        assert self.failedGetLogFileModificationDatetime.className == "FailedGetLogFileModificationDatetime"
        assert self.failedGetLogFileModificationDatetime.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetLogFileModificationDatetime(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileInformationError"
        assert defaultErr.event == "failed get log file modification datetime"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetLogFileModificationDatetime"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetLogFileModificationDatetime):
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
            FailedGetLogFileModificationDatetime(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetLogFileModificationDatetime.to_dict()
        createdError = FailedGetLogFileModificationDatetime.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetLogFileModificationDatetime)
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
            FailedGetLogFileModificationDatetime.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileModificationDatetime.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetLogFileModificationDatetime.to_json()
        createdError = FailedGetLogFileModificationDatetime.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetLogFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileModificationDatetime.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetLogFileModificationDatetime.to_bytes()
        createdError = FailedGetLogFileModificationDatetime.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetLogFileModificationDatetime)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetLogFileModificationDatetime.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetLogFileModificationDatetime.set_target_from_file, self.failedGetLogFileModificationDatetime.set_target_from_instance):
            self.failedGetLogFileModificationDatetime.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetLogFileModificationDatetime.targetId == 55
            assert self.failedGetLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetLogFileModificationDatetime.targetClassName == "CustomFile"
            assert self.failedGetLogFileModificationDatetime.targetClassId == 12
            assert self.failedGetLogFileModificationDatetime.targetClassCode == 0x120
            assert self.failedGetLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetLogFileModificationDatetime.targetFileName == sourceFile.fileName
            assert self.failedGetLogFileModificationDatetime.targetFileSize == sourceFile.fileSize
            assert self.failedGetLogFileModificationDatetime.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetLogFileModificationDatetime.targetId == 55
            assert self.failedGetLogFileModificationDatetime.targetFileSize == sourceFile.fileSize

        self.failedGetLogFileModificationDatetime.lock()
        assert self.failedGetLogFileModificationDatetime.set_target_from_file(sourceFile) == False
        assert self.failedGetLogFileModificationDatetime.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetLogFileModificationDatetime.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetLogFileModificationDatetime.update({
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
        assert self.failedGetLogFileModificationDatetime.targetFilePath == "data/updated.log"
        assert self.failedGetLogFileModificationDatetime.targetFileName == "updated.log"
        assert self.failedGetLogFileModificationDatetime.targetFileSize == 88
        assert self.failedGetLogFileModificationDatetime.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetLogFileModificationDatetime.targetId == 43
        assert self.failedGetLogFileModificationDatetime.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetLogFileModificationDatetime(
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
            event="failed get log file modification datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileModificationDatetime_identity",
            description="instance of failed get log file modification datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileModificationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get log file modification datetime error_identity",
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
                FailedGetLogFileModificationDatetime.__init_from_dict__(instance.to_dict()),
                FailedGetLogFileModificationDatetime.__init_from_json__(instance.to_json()),
                FailedGetLogFileModificationDatetime.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetLogFileModificationDatetime, FileEvent)
        assert isinstance(self.failedGetLogFileModificationDatetime, FileError)
        assert isinstance(self.failedGetLogFileModificationDatetime, FileAccessError)
        assert isinstance(self.failedGetLogFileModificationDatetime, FileInformationError)
        assert isinstance(self.failedGetLogFileModificationDatetime, FailedGetFileModificationDatetime)
        assert isinstance(self.failedGetLogFileModificationDatetime, LogFileEvent)
        assert isinstance(self.failedGetLogFileModificationDatetime, LogFileError)
        assert isinstance(self.failedGetLogFileModificationDatetime, LogFileAccessError)
        assert isinstance(self.failedGetLogFileModificationDatetime, LogFileInformationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetLogFileModificationDatetime.set_target_from_file, self.failedGetLogFileModificationDatetime.set_target_from_instance):
            self.failedGetLogFileModificationDatetime.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedGetLogFileModificationDatetime.targetClassUuid == sourceFile.uuid
            assert self.failedGetLogFileModificationDatetime.targetFilePath == sourceFile.filePath
            assert self.failedGetLogFileModificationDatetime.targetLogIsValid == True
            assert self.failedGetLogFileModificationDatetime.targetLogEntryCount == 2
            assert self.failedGetLogFileModificationDatetime.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedGetLogFileModificationDatetime.targetLogIsValid == False
            assert self.failedGetLogFileModificationDatetime.targetLogEntryCount == 2
            assert self.failedGetLogFileModificationDatetime.targetLogDamagedLineCount == 1

            checksum = self.failedGetLogFileModificationDatetime.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetLogFileModificationDatetime.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedGetLogFileModificationDatetime()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedGetLogFileModificationDatetime(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedGetLogFileModificationDatetime, attrName, newValue)
            assert getattr(self.failedGetLogFileModificationDatetime, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetLogFileModificationDatetime, attrName, badValue)

            assert getattr(self.failedGetLogFileModificationDatetime, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedGetLogFileModificationDatetime, attrName)
            assert getattr(self.failedGetLogFileModificationDatetime, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetLogFileModificationDatetime, f"_{attrName}", badValue)
            assert getattr(self.failedGetLogFileModificationDatetime, f"check_{attrName}_conformity")() == False
            assert self.failedGetLogFileModificationDatetime.check_attributes_conformity() == False
            assert self.failedGetLogFileModificationDatetime.to_dict() == {}
            assert str(self.failedGetLogFileModificationDatetime) == "class not conform"

            setattr(self.failedGetLogFileModificationDatetime, f"_{attrName}", goodValue)
            assert self.failedGetLogFileModificationDatetime.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedGetLogFileModificationDatetime.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedGetLogFileModificationDatetime.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedGetLogFileModificationDatetime(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetLogFileModificationDatetime
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedGetLogFileModificationDatetime.to_dict()
        checksum = self.failedGetLogFileModificationDatetime.checksum

        assert self.failedGetLogFileModificationDatetime.update("not_a_dict") == False
        assert self.failedGetLogFileModificationDatetime.update({"unknownKey": 1}) == False
        assert self.failedGetLogFileModificationDatetime.from_dict("not_a_dict") == False
        assert self.failedGetLogFileModificationDatetime.from_dict({"targetLogIsValid": False}) == False
        assert self.failedGetLogFileModificationDatetime.checksum == checksum

        with mock.patch.object(FailedGetFileModificationDatetime, "to_dict", return_value=False):
            assert self.failedGetLogFileModificationDatetime.to_dict() == {}
        with mock.patch.object(FailedGetFileModificationDatetime, "from_dict", return_value=False):
            assert self.failedGetLogFileModificationDatetime.from_dict(data) == False
        with mock.patch.object(FailedGetFileModificationDatetime, "check_attributes_conformity", return_value=False):
            assert self.failedGetLogFileModificationDatetime.check_attributes_conformity() == False

        self.failedGetLogFileModificationDatetime.lock()
        assert self.failedGetLogFileModificationDatetime.update({"targetLogIsValid": False}) == False
        assert self.failedGetLogFileModificationDatetime.from_dict(data) == False