"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileUnlockedError import *

class Test_bytesLogFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileUnlockedError

            attribute:
                bytesLogFileUnlockedError: class to test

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
        self.bytesLogFileUnlockedError = BytesLogFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            event="bytes log file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileUnlockedError, BytesLogFileUnlockedError)
        assert isinstance(self.bytesLogFileUnlockedError, FileStateError)
        assert isinstance(self.bytesLogFileUnlockedError, ClassStateError)
        assert isinstance(self.bytesLogFileUnlockedError, ClassStateEvent)
        assert isinstance(self.bytesLogFileUnlockedError, ClassError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesLogFileError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileUnlockedError, ClassEvent)
        assert isinstance(self.bytesLogFileUnlockedError, Error)
        assert isinstance(self.bytesLogFileUnlockedError, Event)
        assert isinstance(self.bytesLogFileUnlockedError, MainClass)
        assert isinstance(self.bytesLogFileUnlockedError, Exception)

        assert self.bytesLogFileUnlockedError.id == 1
        assert self.bytesLogFileUnlockedError.stateName == "readOnly"
        assert self.bytesLogFileUnlockedError.oldState == "False"
        assert self.bytesLogFileUnlockedError.newState == "True"
        assert self.bytesLogFileUnlockedError.targetId == 42
        assert self.bytesLogFileUnlockedError.eventType == "bytesLogFileStateError"
        assert self.bytesLogFileUnlockedError.event == "bytes log file unlocked error"
        assert self.bytesLogFileUnlockedError.eventCode == 409
        assert self.bytesLogFileUnlockedError.classType == "BytesLogFileUnlockedError"
        assert self.bytesLogFileUnlockedError.className == "BytesLogFileUnlockedError"
        assert self.bytesLogFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "bytes log file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileUnlockedError):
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
            BytesLogFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileUnlockedError.to_dict()
        createdError = BytesLogFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileUnlockedError.to_json()
        createdError = BytesLogFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileUnlockedError.to_bytes()
        createdError = BytesLogFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileUnlockedError.set_target_from_file, self.bytesLogFileUnlockedError.set_target_from_instance):
            self.bytesLogFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileUnlockedError.targetId == 55
            assert self.bytesLogFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileUnlockedError.targetClassName == "CustomFile"
            assert self.bytesLogFileUnlockedError.targetClassId == 12
            assert self.bytesLogFileUnlockedError.targetClassCode == 0x120
            assert self.bytesLogFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileUnlockedError.targetId == 55
            assert self.bytesLogFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileUnlockedError.lock()
        assert self.bytesLogFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileUnlockedError.update({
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
        assert self.bytesLogFileUnlockedError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileUnlockedError.targetFileName == "updated.log"
        assert self.bytesLogFileUnlockedError.targetFileSize == 88
        assert self.bytesLogFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileUnlockedError.targetId == 43
        assert self.bytesLogFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="bytes log file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of bytes log file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file unlocked error_identity",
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
                BytesLogFileUnlockedError.__init_from_dict__(instance.to_dict()),
                BytesLogFileUnlockedError.__init_from_json__(instance.to_json()),
                BytesLogFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileUnlockedError, FileEvent)
        assert isinstance(self.bytesLogFileUnlockedError, FileError)
        assert isinstance(self.bytesLogFileUnlockedError, FileStateError)
        assert isinstance(self.bytesLogFileUnlockedError, FileUnlockedError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesFileEvent)
        assert isinstance(self.bytesLogFileUnlockedError, BytesFileError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesFileStateError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesFileUnlockedError)
        assert isinstance(self.bytesLogFileUnlockedError, LogFileEvent)
        assert isinstance(self.bytesLogFileUnlockedError, LogFileError)
        assert isinstance(self.bytesLogFileUnlockedError, LogFileStateError)
        assert isinstance(self.bytesLogFileUnlockedError, LogFileUnlockedError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileUnlockedError, BytesLogFileError)
        assert isinstance(self.bytesLogFileUnlockedError, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileUnlockedError.set_target_from_file, self.bytesLogFileUnlockedError.set_target_from_instance):
            self.bytesLogFileUnlockedError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileUnlockedError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileUnlockedError.targetBytesFormat == "png"
            assert self.bytesLogFileUnlockedError.targetBytesIsBinary == True

            checksum = self.bytesLogFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileUnlockedError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileUnlockedError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileUnlockedError, attrName, newValue)
            assert getattr(self.bytesLogFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileUnlockedError, attrName, badValue)

            assert getattr(self.bytesLogFileUnlockedError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileUnlockedError, attrName)
            assert getattr(self.bytesLogFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileUnlockedError.check_attributes_conformity() == False
            assert self.bytesLogFileUnlockedError.to_dict() == {}
            assert str(self.bytesLogFileUnlockedError) == "class not conform"

            setattr(self.bytesLogFileUnlockedError, f"_{attrName}", goodValue)
            assert self.bytesLogFileUnlockedError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileUnlockedError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileUnlockedError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileUnlockedError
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

        for setTarget in (self.bytesLogFileUnlockedError.set_target_from_file, self.bytesLogFileUnlockedError.set_target_from_instance):
            self.bytesLogFileUnlockedError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileUnlockedError.targetLogIsValid == True
            assert self.bytesLogFileUnlockedError.targetLogEntryCount == 2
            assert self.bytesLogFileUnlockedError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileUnlockedError.targetLogIsValid == False
            assert self.bytesLogFileUnlockedError.targetLogEntryCount == 2
            assert self.bytesLogFileUnlockedError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileUnlockedError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileUnlockedError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileUnlockedError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileUnlockedError, attrName, newValue)
            assert getattr(self.bytesLogFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileUnlockedError, attrName, badValue)

            assert getattr(self.bytesLogFileUnlockedError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileUnlockedError, attrName)
            assert getattr(self.bytesLogFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileUnlockedError.check_attributes_conformity() == False
            assert self.bytesLogFileUnlockedError.to_dict() == {}
            assert str(self.bytesLogFileUnlockedError) == "class not conform"

            setattr(self.bytesLogFileUnlockedError, f"_{attrName}", goodValue)
            assert self.bytesLogFileUnlockedError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileUnlockedError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileUnlockedError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileUnlockedError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileUnlockedError.to_dict()
        checksum = self.bytesLogFileUnlockedError.checksum

        assert self.bytesLogFileUnlockedError.update("not_a_dict") == False
        assert self.bytesLogFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileUnlockedError.from_dict("not_a_dict") == False
        assert self.bytesLogFileUnlockedError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileUnlockedError.checksum == checksum

        with mock.patch.object(BytesFileUnlockedError, "to_dict", return_value=False):
            assert self.bytesLogFileUnlockedError.to_dict() == {}
        with mock.patch.object(BytesFileUnlockedError, "from_dict", return_value=False):
            assert self.bytesLogFileUnlockedError.from_dict(data) == False
        with mock.patch.object(BytesFileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileUnlockedError.check_attributes_conformity() == False

        self.bytesLogFileUnlockedError.lock()
        assert self.bytesLogFileUnlockedError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileUnlockedError.from_dict(data) == False