"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedDisableBytesLogFile import *

class Test_failedDisableBytesLogFile_u(unittest.TestCase):
    """
        testing class of the FailedDisableBytesLogFile

            attribute:
                failedDisableBytesLogFile: class to test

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
        self.failedDisableBytesLogFile = FailedDisableBytesLogFile(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileStateError",
            event="failed disable bytes log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDisableBytesLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDisableBytesLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDisableFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDisableBytesLogFile, FailedDisableBytesLogFile)
        assert isinstance(self.failedDisableBytesLogFile, FileStateError)
        assert isinstance(self.failedDisableBytesLogFile, ClassStateError)
        assert isinstance(self.failedDisableBytesLogFile, ClassStateEvent)
        assert isinstance(self.failedDisableBytesLogFile, ClassError)
        assert isinstance(self.failedDisableBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedDisableBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedDisableBytesLogFile, ClassEvent)
        assert isinstance(self.failedDisableBytesLogFile, Error)
        assert isinstance(self.failedDisableBytesLogFile, Event)
        assert isinstance(self.failedDisableBytesLogFile, MainClass)
        assert isinstance(self.failedDisableBytesLogFile, Exception)

        assert self.failedDisableBytesLogFile.id == 1
        assert self.failedDisableBytesLogFile.stateName == "isActive"
        assert self.failedDisableBytesLogFile.oldState == "True"
        assert self.failedDisableBytesLogFile.newState == "False"
        assert self.failedDisableBytesLogFile.targetId == 42
        assert self.failedDisableBytesLogFile.eventType == "bytesLogFileStateError"
        assert self.failedDisableBytesLogFile.event == "failed disable bytes log file"
        assert self.failedDisableBytesLogFile.eventCode == 500
        assert self.failedDisableBytesLogFile.classType == "FailedDisableBytesLogFile"
        assert self.failedDisableBytesLogFile.className == "FailedDisableBytesLogFile"
        assert self.failedDisableBytesLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDisableBytesLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "failed disable bytes log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDisableBytesLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDisableBytesLogFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(newState=123)
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDisableBytesLogFile.to_dict()
        createdError = FailedDisableBytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDisableBytesLogFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableBytesLogFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDisableBytesLogFile.to_json()
        createdError = FailedDisableBytesLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDisableBytesLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableBytesLogFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDisableBytesLogFile.to_bytes()
        createdError = FailedDisableBytesLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDisableBytesLogFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableBytesLogFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedDisableBytesLogFile.set_target_from_file, self.failedDisableBytesLogFile.set_target_from_instance):
            self.failedDisableBytesLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDisableBytesLogFile.targetId == 55
            assert self.failedDisableBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDisableBytesLogFile.targetClassName == "CustomFile"
            assert self.failedDisableBytesLogFile.targetClassId == 12
            assert self.failedDisableBytesLogFile.targetClassCode == 0x120
            assert self.failedDisableBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDisableBytesLogFile.targetFileName == sourceFile.fileName
            assert self.failedDisableBytesLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedDisableBytesLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDisableBytesLogFile.targetId == 55
            assert self.failedDisableBytesLogFile.targetFileSize == sourceFile.fileSize

        self.failedDisableBytesLogFile.lock()
        assert self.failedDisableBytesLogFile.set_target_from_file(sourceFile) == False
        assert self.failedDisableBytesLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDisableBytesLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDisableBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDisableBytesLogFile.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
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
        assert self.failedDisableBytesLogFile.targetFilePath == "data/updated.log"
        assert self.failedDisableBytesLogFile.targetFileName == "updated.log"
        assert self.failedDisableBytesLogFile.targetFileSize == 88
        assert self.failedDisableBytesLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDisableBytesLogFile.targetId == 43
        assert self.failedDisableBytesLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDisableBytesLogFile(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed disable file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDisableFile_identity",
            description="instance of failed disable bytes log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDisableFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed disable bytes log file error_identity",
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
                FailedDisableBytesLogFile.__init_from_dict__(instance.to_dict()),
                FailedDisableBytesLogFile.__init_from_json__(instance.to_json()),
                FailedDisableBytesLogFile.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedDisableBytesLogFile, FileEvent)
        assert isinstance(self.failedDisableBytesLogFile, FileError)
        assert isinstance(self.failedDisableBytesLogFile, FileStateError)
        assert isinstance(self.failedDisableBytesLogFile, FailedDisableFile)
        assert isinstance(self.failedDisableBytesLogFile, BytesFileEvent)
        assert isinstance(self.failedDisableBytesLogFile, BytesFileError)
        assert isinstance(self.failedDisableBytesLogFile, BytesFileStateError)
        assert isinstance(self.failedDisableBytesLogFile, FailedDisableBytesFile)
        assert isinstance(self.failedDisableBytesLogFile, LogFileEvent)
        assert isinstance(self.failedDisableBytesLogFile, LogFileError)
        assert isinstance(self.failedDisableBytesLogFile, LogFileStateError)
        assert isinstance(self.failedDisableBytesLogFile, FailedDisableLogFile)
        assert isinstance(self.failedDisableBytesLogFile, BytesLogFileEvent)
        assert isinstance(self.failedDisableBytesLogFile, BytesLogFileError)
        assert isinstance(self.failedDisableBytesLogFile, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedDisableBytesLogFile.set_target_from_file, self.failedDisableBytesLogFile.set_target_from_instance):
            self.failedDisableBytesLogFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedDisableBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDisableBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDisableBytesLogFile.targetBytesIsAnalyzed == True
            assert self.failedDisableBytesLogFile.targetBytesFormat == "png"
            assert self.failedDisableBytesLogFile.targetBytesIsBinary == True

            checksum = self.failedDisableBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDisableBytesLogFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedDisableBytesLogFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedDisableBytesLogFile, attrName, newValue)
            assert getattr(self.failedDisableBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableBytesLogFile, attrName, badValue)

            assert getattr(self.failedDisableBytesLogFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedDisableBytesLogFile, attrName)
            assert getattr(self.failedDisableBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDisableBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedDisableBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedDisableBytesLogFile.check_attributes_conformity() == False
            assert self.failedDisableBytesLogFile.to_dict() == {}
            assert str(self.failedDisableBytesLogFile) == "class not conform"

            setattr(self.failedDisableBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedDisableBytesLogFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedDisableBytesLogFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedDisableBytesLogFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedDisableBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDisableBytesLogFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.failedDisableBytesLogFile.set_target_from_file, self.failedDisableBytesLogFile.set_target_from_instance):
            self.failedDisableBytesLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDisableBytesLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDisableBytesLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDisableBytesLogFile.targetLogIsValid == True
            assert self.failedDisableBytesLogFile.targetLogEntryCount == 2
            assert self.failedDisableBytesLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedDisableBytesLogFile.targetLogIsValid == False
            assert self.failedDisableBytesLogFile.targetLogEntryCount == 2
            assert self.failedDisableBytesLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedDisableBytesLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDisableBytesLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedDisableBytesLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedDisableBytesLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedDisableBytesLogFile, attrName, newValue)
            assert getattr(self.failedDisableBytesLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableBytesLogFile, attrName, badValue)

            assert getattr(self.failedDisableBytesLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedDisableBytesLogFile, attrName)
            assert getattr(self.failedDisableBytesLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDisableBytesLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedDisableBytesLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedDisableBytesLogFile.check_attributes_conformity() == False
            assert self.failedDisableBytesLogFile.to_dict() == {}
            assert str(self.failedDisableBytesLogFile) == "class not conform"

            setattr(self.failedDisableBytesLogFile, f"_{attrName}", goodValue)
            assert self.failedDisableBytesLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedDisableBytesLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedDisableBytesLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedDisableBytesLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDisableBytesLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedDisableBytesLogFile.to_dict()
        checksum = self.failedDisableBytesLogFile.checksum

        assert self.failedDisableBytesLogFile.update("not_a_dict") == False
        assert self.failedDisableBytesLogFile.update({"unknownKey": 1}) == False
        assert self.failedDisableBytesLogFile.from_dict("not_a_dict") == False
        assert self.failedDisableBytesLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedDisableBytesLogFile.checksum == checksum

        with mock.patch.object(FailedDisableBytesFile, "to_dict", return_value=False):
            assert self.failedDisableBytesLogFile.to_dict() == {}
        with mock.patch.object(FailedDisableBytesFile, "from_dict", return_value=False):
            assert self.failedDisableBytesLogFile.from_dict(data) == False
        with mock.patch.object(FailedDisableBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedDisableBytesLogFile.check_attributes_conformity() == False

        self.failedDisableBytesLogFile.lock()
        assert self.failedDisableBytesLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedDisableBytesLogFile.from_dict(data) == False