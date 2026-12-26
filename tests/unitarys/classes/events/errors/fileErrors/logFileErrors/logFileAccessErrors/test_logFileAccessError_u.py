"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessError import *

class Test_logFileAccessError_u(unittest.TestCase):
    """
        testing class of the LogFileAccessError

            attribute:
                logFileAccessError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileAccessError = LogFileAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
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
            eventType="logFileAccessError",
            event="log file access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileAccessError, LogFileAccessError)
        assert isinstance(self.logFileAccessError, ClassAccessError)
        assert isinstance(self.logFileAccessError, ClassAccessEvent)
        assert isinstance(self.logFileAccessError, ClassError)
        assert isinstance(self.logFileAccessError, LogFileError)
        assert isinstance(self.logFileAccessError, LogFileEvent)
        assert isinstance(self.logFileAccessError, ClassEvent)
        assert isinstance(self.logFileAccessError, Error)
        assert isinstance(self.logFileAccessError, Event)
        assert isinstance(self.logFileAccessError, MainClass)
        assert isinstance(self.logFileAccessError, Exception)

        assert self.logFileAccessError.id == 1
        assert self.logFileAccessError.accessorName == "testAccessor"
        assert self.logFileAccessError.accessType == "inspect"
        assert self.logFileAccessError.targetId == 42
        assert self.logFileAccessError.eventType == "logFileAccessError"
        assert self.logFileAccessError.event == "log file access error"
        assert self.logFileAccessError.eventCode == 403
        assert self.logFileAccessError.classType == "LogFileAccessError"
        assert self.logFileAccessError.className == "LogFileAccessError"
        assert self.logFileAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileAccessError"
        assert defaultErr.event == "log file access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFileAccessError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileAccessError):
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
            LogFileAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileAccessError(accessType=123)
        with self.assertRaises(TypeError):
            LogFileAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileAccessError.to_dict()
        createdError = LogFileAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileAccessError)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileAccessError.to_json()
        createdError = LogFileAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileAccessError)
        assert isinstance(createdError, LogFileError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileAccessError.to_bytes()
        createdError = LogFileAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileAccessError)
        assert isinstance(createdError, LogFileError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileAccessError.set_target_from_file, self.logFileAccessError.set_target_from_instance):
            self.logFileAccessError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileAccessError.targetId == 55
            assert self.logFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.logFileAccessError.targetClassName == "CustomFile"
            assert self.logFileAccessError.targetClassId == 12
            assert self.logFileAccessError.targetClassCode == 0x120
            assert self.logFileAccessError.targetFilePath == sourceFile.filePath
            assert self.logFileAccessError.targetFileName == sourceFile.fileName
            assert self.logFileAccessError.targetFileSize == sourceFile.fileSize
            assert self.logFileAccessError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileAccessError.targetId == 55
            assert self.logFileAccessError.targetFileSize == sourceFile.fileSize

        self.logFileAccessError.lock()
        assert self.logFileAccessError.set_target_from_file(sourceFile) == False
        assert self.logFileAccessError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileAccessError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileAccessError.update({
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
        assert self.logFileAccessError.targetFilePath == "data/updated.log"
        assert self.logFileAccessError.targetFileName == "updated.log"
        assert self.logFileAccessError.targetFileSize == 88
        assert self.logFileAccessError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileAccessError.targetId == 43
        assert self.logFileAccessError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileAccessError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileAccessError(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileAccessError(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileAccessError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileAccessError, attrName, new=badValue):
                assert self.logFileAccessError.check_attributes_conformity() == False
                assert self.logFileAccessError.to_dict() == {}
                assert str(self.logFileAccessError) == "class not conform"

        with patch.object(ClassAccessError, 'check_attributes_conformity', return_value=False):
            assert self.logFileAccessError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileAccessError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.logFileAccessError.to_dict()
        checksum = self.logFileAccessError.checksum

        assert self.logFileAccessError.update(False) == False
        assert self.logFileAccessError.update({"unknownOnly": 123}) == False
        assert self.logFileAccessError.from_dict(False) == False
        assert self.logFileAccessError.from_dict({"bad": "dict"}) == False

        with patch.object(FileAccessError, 'from_dict', return_value=False):
            assert self.logFileAccessError.from_dict(data) == False

        with patch.object(FileAccessError, 'to_dict', return_value=False):
            assert self.logFileAccessError.to_dict() == {}

        assert self.logFileAccessError.checksum == checksum

        self.logFileAccessError.lock()
        checksum = self.logFileAccessError.checksum
        assert self.logFileAccessError.update({"targetFileSize": 999}) == False
        assert self.logFileAccessError.from_dict(data) == False
        assert self.logFileAccessError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileAccessError(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessError_identity",
            event="log file access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAccessError_identity",
            description="instance of log file access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all log file access error of the core_identity",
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
                LogFileAccessError.__init_from_dict__(instance.to_dict()),
                LogFileAccessError.__init_from_json__(instance.to_json()),
                LogFileAccessError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileAccessError, FileEvent)
        assert isinstance(self.logFileAccessError, FileError)
        assert isinstance(self.logFileAccessError, FileAccessError)
        assert isinstance(self.logFileAccessError, LogFileEvent)
        assert isinstance(self.logFileAccessError, LogFileError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileAccessError.set_target_from_file, self.logFileAccessError.set_target_from_instance):
            self.logFileAccessError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.logFileAccessError.targetFilePath == sourceFile.filePath
            assert self.logFileAccessError.targetLogIsValid == True
            assert self.logFileAccessError.targetLogEntryCount == 2
            assert self.logFileAccessError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileAccessError.targetLogIsValid == False
            assert self.logFileAccessError.targetLogEntryCount == 2
            assert self.logFileAccessError.targetLogDamagedLineCount == 1

            checksum = self.logFileAccessError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileAccessError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileAccessError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileAccessError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileAccessError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileAccessError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileAccessError, attrName, newValue)
            assert getattr(self.logFileAccessError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileAccessError, attrName, badValue)

            assert getattr(self.logFileAccessError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileAccessError, attrName)
            assert getattr(self.logFileAccessError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileAccessError, f"_{attrName}", badValue)
            assert getattr(self.logFileAccessError, f"check_{attrName}_conformity")() == False
            assert self.logFileAccessError.check_attributes_conformity() == False
            assert self.logFileAccessError.to_dict() == {}
            assert str(self.logFileAccessError) == "class not conform"

            setattr(self.logFileAccessError, f"_{attrName}", goodValue)
            assert self.logFileAccessError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileAccessError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileAccessError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileAccessError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileAccessError.to_dict()
        checksum = self.logFileAccessError.checksum

        assert self.logFileAccessError.update("not_a_dict") == False
        assert self.logFileAccessError.update({"unknownKey": 1}) == False
        assert self.logFileAccessError.from_dict("not_a_dict") == False
        assert self.logFileAccessError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileAccessError.checksum == checksum

        with mock.patch.object(FileAccessError, "to_dict", return_value=False):
            assert self.logFileAccessError.to_dict() == {}
        with mock.patch.object(FileAccessError, "from_dict", return_value=False):
            assert self.logFileAccessError.from_dict(data) == False
        with mock.patch.object(FileAccessError, "check_attributes_conformity", return_value=False):
            assert self.logFileAccessError.check_attributes_conformity() == False

        self.logFileAccessError.lock()
        assert self.logFileAccessError.update({"targetLogIsValid": False}) == False
        assert self.logFileAccessError.from_dict(data) == False