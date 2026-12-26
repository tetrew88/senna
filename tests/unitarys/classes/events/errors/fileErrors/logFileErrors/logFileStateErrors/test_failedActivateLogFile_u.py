"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedActivateLogFile import *

class Test_failedActivateLogFile_u(unittest.TestCase):
    """
        testing class of the FailedActivateLogFile

            attribute:
                failedActivateLogFile: class to test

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
        self.failedActivateLogFile = FailedActivateLogFile(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="logFileStateError",
            event="failed activate log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedActivateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedActivateLogFile, FailedActivateLogFile)
        assert isinstance(self.failedActivateLogFile, FileStateError)
        assert isinstance(self.failedActivateLogFile, ClassStateError)
        assert isinstance(self.failedActivateLogFile, ClassStateEvent)
        assert isinstance(self.failedActivateLogFile, ClassError)
        assert isinstance(self.failedActivateLogFile, LogFileError)
        assert isinstance(self.failedActivateLogFile, LogFileEvent)
        assert isinstance(self.failedActivateLogFile, ClassEvent)
        assert isinstance(self.failedActivateLogFile, Error)
        assert isinstance(self.failedActivateLogFile, Event)
        assert isinstance(self.failedActivateLogFile, MainClass)
        assert isinstance(self.failedActivateLogFile, Exception)

        assert self.failedActivateLogFile.id == 1
        assert self.failedActivateLogFile.stateName == "isActive"
        assert self.failedActivateLogFile.oldState == "False"
        assert self.failedActivateLogFile.newState == "True"
        assert self.failedActivateLogFile.targetId == 42
        assert self.failedActivateLogFile.eventType == "logFileStateError"
        assert self.failedActivateLogFile.event == "failed activate log file"
        assert self.failedActivateLogFile.eventCode == 500
        assert self.failedActivateLogFile.classType == "FailedActivateLogFile"
        assert self.failedActivateLogFile.className == "FailedActivateLogFile"
        assert self.failedActivateLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileStateError"
        assert defaultErr.event == "failed activate log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateLogFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedActivateLogFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateLogFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateLogFile(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateLogFile.to_dict()
        createdError = FailedActivateLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateLogFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateLogFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateLogFile.to_json()
        createdError = FailedActivateLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateLogFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateLogFile.to_bytes()
        createdError = FailedActivateLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "logFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateLogFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedActivateLogFile.set_target_from_file, self.failedActivateLogFile.set_target_from_instance):
            self.failedActivateLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedActivateLogFile.targetId == 55
            assert self.failedActivateLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateLogFile.targetClassName == "CustomFile"
            assert self.failedActivateLogFile.targetClassId == 12
            assert self.failedActivateLogFile.targetClassCode == 0x120
            assert self.failedActivateLogFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateLogFile.targetFileName == sourceFile.fileName
            assert self.failedActivateLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedActivateLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedActivateLogFile.targetId == 55
            assert self.failedActivateLogFile.targetFileSize == sourceFile.fileSize

        self.failedActivateLogFile.lock()
        assert self.failedActivateLogFile.set_target_from_file(sourceFile) == False
        assert self.failedActivateLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedActivateLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedActivateLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedActivateLogFile.update({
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
        assert self.failedActivateLogFile.targetFilePath == "data/updated.log"
        assert self.failedActivateLogFile.targetFileName == "updated.log"
        assert self.failedActivateLogFile.targetFileSize == 88
        assert self.failedActivateLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedActivateLogFile.targetId == 43
        assert self.failedActivateLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateLogFile(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed activate file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedActivateFile_identity",
            description="instance of failed activate log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate log file error_identity",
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
                FailedActivateLogFile.__init_from_dict__(instance.to_dict()),
                FailedActivateLogFile.__init_from_json__(instance.to_json()),
                FailedActivateLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedActivateLogFile, FileEvent)
        assert isinstance(self.failedActivateLogFile, FileError)
        assert isinstance(self.failedActivateLogFile, FileStateError)
        assert isinstance(self.failedActivateLogFile, FailedActivateFile)
        assert isinstance(self.failedActivateLogFile, LogFileEvent)
        assert isinstance(self.failedActivateLogFile, LogFileError)
        assert isinstance(self.failedActivateLogFile, LogFileStateError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedActivateLogFile.set_target_from_file, self.failedActivateLogFile.set_target_from_instance):
            self.failedActivateLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedActivateLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateLogFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateLogFile.targetLogIsValid == True
            assert self.failedActivateLogFile.targetLogEntryCount == 2
            assert self.failedActivateLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedActivateLogFile.targetLogIsValid == False
            assert self.failedActivateLogFile.targetLogEntryCount == 2
            assert self.failedActivateLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedActivateLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedActivateLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedActivateLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedActivateLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedActivateLogFile, attrName, newValue)
            assert getattr(self.failedActivateLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateLogFile, attrName, badValue)

            assert getattr(self.failedActivateLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedActivateLogFile, attrName)
            assert getattr(self.failedActivateLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateLogFile.check_attributes_conformity() == False
            assert self.failedActivateLogFile.to_dict() == {}
            assert str(self.failedActivateLogFile) == "class not conform"

            setattr(self.failedActivateLogFile, f"_{attrName}", goodValue)
            assert self.failedActivateLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedActivateLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedActivateLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedActivateLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedActivateLogFile.to_dict()
        checksum = self.failedActivateLogFile.checksum

        assert self.failedActivateLogFile.update("not_a_dict") == False
        assert self.failedActivateLogFile.update({"unknownKey": 1}) == False
        assert self.failedActivateLogFile.from_dict("not_a_dict") == False
        assert self.failedActivateLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedActivateLogFile.checksum == checksum

        with mock.patch.object(FailedActivateFile, "to_dict", return_value=False):
            assert self.failedActivateLogFile.to_dict() == {}
        with mock.patch.object(FailedActivateFile, "from_dict", return_value=False):
            assert self.failedActivateLogFile.from_dict(data) == False
        with mock.patch.object(FailedActivateFile, "check_attributes_conformity", return_value=False):
            assert self.failedActivateLogFile.check_attributes_conformity() == False

        self.failedActivateLogFile.lock()
        assert self.failedActivateLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedActivateLogFile.from_dict(data) == False