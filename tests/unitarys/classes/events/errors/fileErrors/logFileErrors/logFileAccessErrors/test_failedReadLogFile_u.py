"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedReadLogFile import *

class Test_failedReadLogFile_u(unittest.TestCase):
    """
        testing class of the FailedReadLogFile

            attribute:
                failedReadLogFile: class to test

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
        self.failedReadLogFile = FailedReadLogFile(
            id=1,
            accessorName="testInspector",
            accessType="read",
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
            event="failed read log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedReadLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedReadLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedReadFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedReadLogFile, FailedReadLogFile)
        assert isinstance(self.failedReadLogFile, FileAccessError)
        assert isinstance(self.failedReadLogFile, ClassAccessError)
        assert isinstance(self.failedReadLogFile, ClassAccessEvent)
        assert isinstance(self.failedReadLogFile, ClassError)
        assert isinstance(self.failedReadLogFile, LogFileError)
        assert isinstance(self.failedReadLogFile, LogFileEvent)
        assert isinstance(self.failedReadLogFile, ClassEvent)
        assert isinstance(self.failedReadLogFile, Error)
        assert isinstance(self.failedReadLogFile, Event)
        assert isinstance(self.failedReadLogFile, MainClass)
        assert isinstance(self.failedReadLogFile, Exception)

        assert self.failedReadLogFile.id == 1
        assert self.failedReadLogFile.accessorName == "testInspector"
        assert self.failedReadLogFile.accessType == "read"
        assert self.failedReadLogFile.targetId == 42
        assert self.failedReadLogFile.eventType == "logFileAccessError"
        assert self.failedReadLogFile.event == "failed read log file"
        assert self.failedReadLogFile.eventCode == 500
        assert self.failedReadLogFile.classType == "FailedReadLogFile"
        assert self.failedReadLogFile.className == "FailedReadLogFile"
        assert self.failedReadLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedReadLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileAccessError"
        assert defaultErr.event == "failed read log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedReadLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedReadLogFile):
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
            FailedReadLogFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedReadLogFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedReadLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedReadLogFile.to_dict()
        createdError = FailedReadLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedReadLogFile)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "read"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedReadLogFile.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedReadLogFile.to_json()
        createdError = FailedReadLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedReadLogFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedReadLogFile.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedReadLogFile.to_bytes()
        createdError = FailedReadLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedReadLogFile)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "logFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedReadLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedReadLogFile.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedReadLogFile.set_target_from_file, self.failedReadLogFile.set_target_from_instance):
            self.failedReadLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedReadLogFile.targetId == 55
            assert self.failedReadLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadLogFile.targetClassName == "CustomFile"
            assert self.failedReadLogFile.targetClassId == 12
            assert self.failedReadLogFile.targetClassCode == 0x120
            assert self.failedReadLogFile.targetFilePath == sourceFile.filePath
            assert self.failedReadLogFile.targetFileName == sourceFile.fileName
            assert self.failedReadLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedReadLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedReadLogFile.targetId == 55
            assert self.failedReadLogFile.targetFileSize == sourceFile.fileSize

        self.failedReadLogFile.lock()
        assert self.failedReadLogFile.set_target_from_file(sourceFile) == False
        assert self.failedReadLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedReadLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedReadLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedReadLogFile.update({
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
        assert self.failedReadLogFile.targetFilePath == "data/updated.log"
        assert self.failedReadLogFile.targetFileName == "updated.log"
        assert self.failedReadLogFile.targetFileSize == 88
        assert self.failedReadLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedReadLogFile.targetId == 43
        assert self.failedReadLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedReadLogFile(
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
            event="failed read file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedReadFile_identity",
            description="instance of failed read log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedReadFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed read log file error_identity",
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
                FailedReadLogFile.__init_from_dict__(instance.to_dict()),
                FailedReadLogFile.__init_from_json__(instance.to_json()),
                FailedReadLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedReadLogFile, FileEvent)
        assert isinstance(self.failedReadLogFile, FileError)
        assert isinstance(self.failedReadLogFile, FileAccessError)
        assert isinstance(self.failedReadLogFile, FailedReadFile)
        assert isinstance(self.failedReadLogFile, LogFileEvent)
        assert isinstance(self.failedReadLogFile, LogFileError)
        assert isinstance(self.failedReadLogFile, LogFileAccessError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedReadLogFile.set_target_from_file, self.failedReadLogFile.set_target_from_instance):
            self.failedReadLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedReadLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedReadLogFile.targetFilePath == sourceFile.filePath
            assert self.failedReadLogFile.targetLogIsValid == True
            assert self.failedReadLogFile.targetLogEntryCount == 2
            assert self.failedReadLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedReadLogFile.targetLogIsValid == False
            assert self.failedReadLogFile.targetLogEntryCount == 2
            assert self.failedReadLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedReadLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedReadLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedReadLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedReadLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedReadLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedReadLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedReadLogFile, attrName, newValue)
            assert getattr(self.failedReadLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedReadLogFile, attrName, badValue)

            assert getattr(self.failedReadLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedReadLogFile, attrName)
            assert getattr(self.failedReadLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedReadLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedReadLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedReadLogFile.check_attributes_conformity() == False
            assert self.failedReadLogFile.to_dict() == {}
            assert str(self.failedReadLogFile) == "class not conform"

            setattr(self.failedReadLogFile, f"_{attrName}", goodValue)
            assert self.failedReadLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedReadLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedReadLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedReadLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedReadLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedReadLogFile.to_dict()
        checksum = self.failedReadLogFile.checksum

        assert self.failedReadLogFile.update("not_a_dict") == False
        assert self.failedReadLogFile.update({"unknownKey": 1}) == False
        assert self.failedReadLogFile.from_dict("not_a_dict") == False
        assert self.failedReadLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedReadLogFile.checksum == checksum

        with mock.patch.object(FailedReadFile, "to_dict", return_value=False):
            assert self.failedReadLogFile.to_dict() == {}
        with mock.patch.object(FailedReadFile, "from_dict", return_value=False):
            assert self.failedReadLogFile.from_dict(data) == False
        with mock.patch.object(FailedReadFile, "check_attributes_conformity", return_value=False):
            assert self.failedReadLogFile.check_attributes_conformity() == False

        self.failedReadLogFile.lock()
        assert self.failedReadLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedReadLogFile.from_dict(data) == False