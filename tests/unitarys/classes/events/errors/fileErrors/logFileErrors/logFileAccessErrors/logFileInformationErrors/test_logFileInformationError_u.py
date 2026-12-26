"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.logFileInformationError import *

class Test_logFileInformationError_u(unittest.TestCase):
    """
        testing class of the LogFileInformationError

            attribute:
                logFileInformationError: class to test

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
        self.logFileInformationError = LogFileInformationError(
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
            event="log file information",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileInformationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileInformationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInformationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileInformationError, LogFileInformationError)
        assert isinstance(self.logFileInformationError, FileAccessError)
        assert isinstance(self.logFileInformationError, ClassAccessError)
        assert isinstance(self.logFileInformationError, ClassAccessEvent)
        assert isinstance(self.logFileInformationError, ClassError)
        assert isinstance(self.logFileInformationError, LogFileError)
        assert isinstance(self.logFileInformationError, LogFileEvent)
        assert isinstance(self.logFileInformationError, ClassEvent)
        assert isinstance(self.logFileInformationError, Error)
        assert isinstance(self.logFileInformationError, Event)
        assert isinstance(self.logFileInformationError, MainClass)
        assert isinstance(self.logFileInformationError, Exception)

        assert self.logFileInformationError.id == 1
        assert self.logFileInformationError.accessorName == "testAccessor"
        assert self.logFileInformationError.accessType == "get"
        assert self.logFileInformationError.targetId == 42
        assert self.logFileInformationError.eventType == "logFileInformationError"
        assert self.logFileInformationError.event == "log file information"
        assert self.logFileInformationError.eventCode == 500
        assert self.logFileInformationError.classType == "LogFileInformationError"
        assert self.logFileInformationError.className == "LogFileInformationError"
        assert self.logFileInformationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileInformationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileInformationError"
        assert defaultErr.event == "log file information"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "LogFileInformationError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileInformationError):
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
            LogFileInformationError(accessorName=123)
        with self.assertRaises(TypeError):
            LogFileInformationError(accessType=123)
        with self.assertRaises(TypeError):
            LogFileInformationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileInformationError.to_dict()
        createdError = LogFileInformationError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileInformationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileInformationError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileInformationError.to_json()
        createdError = LogFileInformationError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileInformationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileInformationError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileInformationError.to_bytes()
        createdError = LogFileInformationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "logFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileInformationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileInformationError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileInformationError.set_target_from_file, self.logFileInformationError.set_target_from_instance):
            self.logFileInformationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileInformationError.targetId == 55
            assert self.logFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.logFileInformationError.targetClassName == "CustomFile"
            assert self.logFileInformationError.targetClassId == 12
            assert self.logFileInformationError.targetClassCode == 0x120
            assert self.logFileInformationError.targetFilePath == sourceFile.filePath
            assert self.logFileInformationError.targetFileName == sourceFile.fileName
            assert self.logFileInformationError.targetFileSize == sourceFile.fileSize
            assert self.logFileInformationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileInformationError.targetId == 55
            assert self.logFileInformationError.targetFileSize == sourceFile.fileSize

        self.logFileInformationError.lock()
        assert self.logFileInformationError.set_target_from_file(sourceFile) == False
        assert self.logFileInformationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileInformationError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileInformationError.update({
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
        assert self.logFileInformationError.targetFilePath == "data/updated.log"
        assert self.logFileInformationError.targetFileName == "updated.log"
        assert self.logFileInformationError.targetFileSize == 88
        assert self.logFileInformationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileInformationError.targetId == 43
        assert self.logFileInformationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileInformationError(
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
            event="log file information_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInformationError_identity",
            description="instance of log file information error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInformationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file information error_identity",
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
                LogFileInformationError.__init_from_dict__(instance.to_dict()),
                LogFileInformationError.__init_from_json__(instance.to_json()),
                LogFileInformationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileInformationError, FileEvent)
        assert isinstance(self.logFileInformationError, FileError)
        assert isinstance(self.logFileInformationError, FileAccessError)
        assert isinstance(self.logFileInformationError, FileInformationError)
        assert isinstance(self.logFileInformationError, LogFileEvent)
        assert isinstance(self.logFileInformationError, LogFileError)
        assert isinstance(self.logFileInformationError, LogFileAccessError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileInformationError.set_target_from_file, self.logFileInformationError.set_target_from_instance):
            self.logFileInformationError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.logFileInformationError.targetFilePath == sourceFile.filePath
            assert self.logFileInformationError.targetLogIsValid == True
            assert self.logFileInformationError.targetLogEntryCount == 2
            assert self.logFileInformationError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileInformationError.targetLogIsValid == False
            assert self.logFileInformationError.targetLogEntryCount == 2
            assert self.logFileInformationError.targetLogDamagedLineCount == 1

            checksum = self.logFileInformationError.checksum
            assert setTarget(basicFile) == False
            assert self.logFileInformationError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileInformationError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileInformationError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileInformationError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileInformationError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileInformationError, attrName, newValue)
            assert getattr(self.logFileInformationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileInformationError, attrName, badValue)

            assert getattr(self.logFileInformationError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileInformationError, attrName)
            assert getattr(self.logFileInformationError, f"check_{attrName}_conformity")() == True

            setattr(self.logFileInformationError, f"_{attrName}", badValue)
            assert getattr(self.logFileInformationError, f"check_{attrName}_conformity")() == False
            assert self.logFileInformationError.check_attributes_conformity() == False
            assert self.logFileInformationError.to_dict() == {}
            assert str(self.logFileInformationError) == "class not conform"

            setattr(self.logFileInformationError, f"_{attrName}", goodValue)
            assert self.logFileInformationError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileInformationError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileInformationError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileInformationError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileInformationError.to_dict()
        checksum = self.logFileInformationError.checksum

        assert self.logFileInformationError.update("not_a_dict") == False
        assert self.logFileInformationError.update({"unknownKey": 1}) == False
        assert self.logFileInformationError.from_dict("not_a_dict") == False
        assert self.logFileInformationError.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileInformationError.checksum == checksum

        with mock.patch.object(FileInformationError, "to_dict", return_value=False):
            assert self.logFileInformationError.to_dict() == {}
        with mock.patch.object(FileInformationError, "from_dict", return_value=False):
            assert self.logFileInformationError.from_dict(data) == False
        with mock.patch.object(FileInformationError, "check_attributes_conformity", return_value=False):
            assert self.logFileInformationError.check_attributes_conformity() == False

        self.logFileInformationError.lock()
        assert self.logFileInformationError.update({"targetLogIsValid": False}) == False
        assert self.logFileInformationError.from_dict(data) == False