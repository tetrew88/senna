"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileLockedError import *

class Test_bytesLogFileLockedError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileLockedError

            attribute:
                bytesLogFileLockedError: class to test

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
        self.bytesLogFileLockedError = BytesLogFileLockedError(
            id=1,
            stateName="readOnly",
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
            event="bytes log file locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=423,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileLockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileLockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileLockedError, BytesLogFileLockedError)
        assert isinstance(self.bytesLogFileLockedError, FileStateError)
        assert isinstance(self.bytesLogFileLockedError, ClassStateError)
        assert isinstance(self.bytesLogFileLockedError, ClassStateEvent)
        assert isinstance(self.bytesLogFileLockedError, ClassError)
        assert isinstance(self.bytesLogFileLockedError, BytesLogFileError)
        assert isinstance(self.bytesLogFileLockedError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLockedError, ClassEvent)
        assert isinstance(self.bytesLogFileLockedError, Error)
        assert isinstance(self.bytesLogFileLockedError, Event)
        assert isinstance(self.bytesLogFileLockedError, MainClass)
        assert isinstance(self.bytesLogFileLockedError, Exception)

        assert self.bytesLogFileLockedError.id == 1
        assert self.bytesLogFileLockedError.stateName == "readOnly"
        assert self.bytesLogFileLockedError.oldState == "True"
        assert self.bytesLogFileLockedError.newState == "False"
        assert self.bytesLogFileLockedError.targetId == 42
        assert self.bytesLogFileLockedError.eventType == "bytesLogFileStateError"
        assert self.bytesLogFileLockedError.event == "bytes log file locked error"
        assert self.bytesLogFileLockedError.eventCode == 423
        assert self.bytesLogFileLockedError.classType == "BytesLogFileLockedError"
        assert self.bytesLogFileLockedError.className == "BytesLogFileLockedError"
        assert self.bytesLogFileLockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileLockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileStateError"
        assert defaultErr.event == "bytes log file locked error"
        assert defaultErr.eventCode == 423
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileLockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileLockedError):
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
            BytesLogFileLockedError(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileLockedError.to_dict()
        createdError = BytesLogFileLockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileLockedError.to_json()
        createdError = BytesLogFileLockedError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileLockedError.to_bytes()
        createdError = BytesLogFileLockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileLockedError.set_target_from_file, self.bytesLogFileLockedError.set_target_from_instance):
            self.bytesLogFileLockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLockedError.targetId == 55
            assert self.bytesLogFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLockedError.targetClassName == "CustomFile"
            assert self.bytesLogFileLockedError.targetClassId == 12
            assert self.bytesLogFileLockedError.targetClassCode == 0x120
            assert self.bytesLogFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLockedError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileLockedError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileLockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileLockedError.targetId == 55
            assert self.bytesLogFileLockedError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileLockedError.lock()
        assert self.bytesLogFileLockedError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileLockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileLockedError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileLockedError.update({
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
        assert self.bytesLogFileLockedError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileLockedError.targetFileName == "updated.log"
        assert self.bytesLogFileLockedError.targetFileSize == 88
        assert self.bytesLogFileLockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileLockedError.targetId == 43
        assert self.bytesLogFileLockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileLockedError(
            stateName="readOnly_identity",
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
            event="bytes log file locked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=424,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLockedError_identity",
            description="instance of bytes log file locked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file locked error_identity",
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
                BytesLogFileLockedError.__init_from_dict__(instance.to_dict()),
                BytesLogFileLockedError.__init_from_json__(instance.to_json()),
                BytesLogFileLockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileLockedError, FileEvent)
        assert isinstance(self.bytesLogFileLockedError, FileError)
        assert isinstance(self.bytesLogFileLockedError, FileStateError)
        assert isinstance(self.bytesLogFileLockedError, FileLockedError)
        assert isinstance(self.bytesLogFileLockedError, BytesFileEvent)
        assert isinstance(self.bytesLogFileLockedError, BytesFileError)
        assert isinstance(self.bytesLogFileLockedError, BytesFileStateError)
        assert isinstance(self.bytesLogFileLockedError, BytesFileLockedError)
        assert isinstance(self.bytesLogFileLockedError, LogFileEvent)
        assert isinstance(self.bytesLogFileLockedError, LogFileError)
        assert isinstance(self.bytesLogFileLockedError, LogFileStateError)
        assert isinstance(self.bytesLogFileLockedError, LogFileLockedError)
        assert isinstance(self.bytesLogFileLockedError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLockedError, BytesLogFileError)
        assert isinstance(self.bytesLogFileLockedError, BytesLogFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileLockedError.set_target_from_file, self.bytesLogFileLockedError.set_target_from_instance):
            self.bytesLogFileLockedError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLockedError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileLockedError.targetBytesFormat == "png"
            assert self.bytesLogFileLockedError.targetBytesIsBinary == True

            checksum = self.bytesLogFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLockedError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileLockedError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileLockedError, attrName, newValue)
            assert getattr(self.bytesLogFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLockedError, attrName, badValue)

            assert getattr(self.bytesLogFileLockedError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileLockedError, attrName)
            assert getattr(self.bytesLogFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLockedError.check_attributes_conformity() == False
            assert self.bytesLogFileLockedError.to_dict() == {}
            assert str(self.bytesLogFileLockedError) == "class not conform"

            setattr(self.bytesLogFileLockedError, f"_{attrName}", goodValue)
            assert self.bytesLogFileLockedError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileLockedError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileLockedError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLockedError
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

        for setTarget in (self.bytesLogFileLockedError.set_target_from_file, self.bytesLogFileLockedError.set_target_from_instance):
            self.bytesLogFileLockedError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLockedError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLockedError.targetLogIsValid == True
            assert self.bytesLogFileLockedError.targetLogEntryCount == 2
            assert self.bytesLogFileLockedError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileLockedError.targetLogIsValid == False
            assert self.bytesLogFileLockedError.targetLogEntryCount == 2
            assert self.bytesLogFileLockedError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLockedError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileLockedError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLockedError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileLockedError, attrName, newValue)
            assert getattr(self.bytesLogFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLockedError, attrName, badValue)

            assert getattr(self.bytesLogFileLockedError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileLockedError, attrName)
            assert getattr(self.bytesLogFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLockedError.check_attributes_conformity() == False
            assert self.bytesLogFileLockedError.to_dict() == {}
            assert str(self.bytesLogFileLockedError) == "class not conform"

            setattr(self.bytesLogFileLockedError, f"_{attrName}", goodValue)
            assert self.bytesLogFileLockedError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileLockedError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileLockedError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLockedError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileLockedError.to_dict()
        checksum = self.bytesLogFileLockedError.checksum

        assert self.bytesLogFileLockedError.update("not_a_dict") == False
        assert self.bytesLogFileLockedError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileLockedError.from_dict("not_a_dict") == False
        assert self.bytesLogFileLockedError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLockedError.checksum == checksum

        with mock.patch.object(BytesFileLockedError, "to_dict", return_value=False):
            assert self.bytesLogFileLockedError.to_dict() == {}
        with mock.patch.object(BytesFileLockedError, "from_dict", return_value=False):
            assert self.bytesLogFileLockedError.from_dict(data) == False
        with mock.patch.object(BytesFileLockedError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileLockedError.check_attributes_conformity() == False

        self.bytesLogFileLockedError.lock()
        assert self.bytesLogFileLockedError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLockedError.from_dict(data) == False