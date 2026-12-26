"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.bytesLogFileLifeCycleError import *

class Test_bytesLogFileLifeCycleError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileLifeCycleError

            attribute:
                bytesLogFileLifeCycleError: class to test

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
        self.bytesLogFileLifeCycleError = BytesLogFileLifeCycleError(
            id=1,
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
            eventType="bytesLogFileLifeCycleError",
            event="bytes log file life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileLifeCycleError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileLifeCycleError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileLifeCycleError, BytesLogFileLifeCycleError)
        assert isinstance(self.bytesLogFileLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.bytesLogFileLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, ClassError)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesLogFileError)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, ClassEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, Error)
        assert isinstance(self.bytesLogFileLifeCycleError, Event)
        assert isinstance(self.bytesLogFileLifeCycleError, MainClass)
        assert isinstance(self.bytesLogFileLifeCycleError, Exception)

        assert self.bytesLogFileLifeCycleError.id == 1
        assert self.bytesLogFileLifeCycleError.targetId == 42
        assert self.bytesLogFileLifeCycleError.eventType == "bytesLogFileLifeCycleError"
        assert self.bytesLogFileLifeCycleError.event == "bytes log file life cycle error"
        assert self.bytesLogFileLifeCycleError.eventCode == 500
        assert self.bytesLogFileLifeCycleError.classType == "BytesLogFileLifeCycleError"
        assert self.bytesLogFileLifeCycleError.className == "BytesLogFileLifeCycleError"
        assert self.bytesLogFileLifeCycleError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileLifeCycleError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileLifeCycleError"
        assert defaultErr.event == "bytes log file life cycle error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileLifeCycleError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            BytesLogFileLifeCycleError(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileLifeCycleError.to_dict()
        createdError = BytesLogFileLifeCycleError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLifeCycleError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileLifeCycleError.to_json()
        createdError = BytesLogFileLifeCycleError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileLifeCycleError)
        assert isinstance(createdError, BytesLogFileError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLifeCycleError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileLifeCycleError.to_bytes()
        createdError = BytesLogFileLifeCycleError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileLifeCycleError)
        assert isinstance(createdError, BytesLogFileError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesLogFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLifeCycleError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileLifeCycleError.set_target_from_file, self.bytesLogFileLifeCycleError.set_target_from_instance):
            self.bytesLogFileLifeCycleError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLifeCycleError.targetId == 55
            assert self.bytesLogFileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLifeCycleError.targetClassName == "CustomFile"
            assert self.bytesLogFileLifeCycleError.targetClassId == 12
            assert self.bytesLogFileLifeCycleError.targetClassCode == 0x120
            assert self.bytesLogFileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLifeCycleError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileLifeCycleError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileLifeCycleError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileLifeCycleError.targetId == 55
            assert self.bytesLogFileLifeCycleError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileLifeCycleError.lock()
        assert self.bytesLogFileLifeCycleError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileLifeCycleError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileLifeCycleError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileLifeCycleError.update({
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
        assert self.bytesLogFileLifeCycleError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileLifeCycleError.targetFileName == "updated.log"
        assert self.bytesLogFileLifeCycleError.targetFileSize == 88
        assert self.bytesLogFileLifeCycleError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileLifeCycleError.targetId == 43
        assert self.bytesLogFileLifeCycleError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileLifeCycleError, attrName, new=badValue):
                assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == False
                assert self.bytesLogFileLifeCycleError.to_dict() == {}
                assert str(self.bytesLogFileLifeCycleError) == "class not conform"

        with patch.object(ClassLifeCycleError, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileLifeCycleError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesLogFileLifeCycleError.to_dict()
        checksum = self.bytesLogFileLifeCycleError.checksum

        assert self.bytesLogFileLifeCycleError.update(False) == False
        assert self.bytesLogFileLifeCycleError.update({"unknownOnly": 123}) == False
        assert self.bytesLogFileLifeCycleError.from_dict(False) == False
        assert self.bytesLogFileLifeCycleError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileLifeCycleError, 'from_dict', return_value=False):
            assert self.bytesLogFileLifeCycleError.from_dict(data) == False

        with patch.object(BytesFileLifeCycleError, 'to_dict', return_value=False):
            assert self.bytesLogFileLifeCycleError.to_dict() == {}

        assert self.bytesLogFileLifeCycleError.checksum == checksum

        self.bytesLogFileLifeCycleError.lock()
        checksum = self.bytesLogFileLifeCycleError.checksum
        assert self.bytesLogFileLifeCycleError.update({"targetFileSize": 999}) == False
        assert self.bytesLogFileLifeCycleError.from_dict(data) == False
        assert self.bytesLogFileLifeCycleError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileLifeCycleError(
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
            eventType="fileLifeCycleError_identity",
            event="bytes log file life cycle error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLifeCycleError_identity",
            description="instance of bytes log file life cycle error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes log file life cycle error of the core_identity",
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
                BytesLogFileLifeCycleError.__init_from_dict__(instance.to_dict()),
                BytesLogFileLifeCycleError.__init_from_json__(instance.to_json()),
                BytesLogFileLifeCycleError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileLifeCycleError, FileEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, FileError)
        assert isinstance(self.bytesLogFileLifeCycleError, FileLifeCycleError)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesFileError)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesFileLifeCycleError)
        assert isinstance(self.bytesLogFileLifeCycleError, LogFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, LogFileError)
        assert isinstance(self.bytesLogFileLifeCycleError, LogFileLifeCycleError)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLifeCycleError, BytesLogFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileLifeCycleError.set_target_from_file, self.bytesLogFileLifeCycleError.set_target_from_instance):
            self.bytesLogFileLifeCycleError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLifeCycleError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileLifeCycleError.targetBytesFormat == "png"
            assert self.bytesLogFileLifeCycleError.targetBytesIsBinary == True

            checksum = self.bytesLogFileLifeCycleError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLifeCycleError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileLifeCycleError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileLifeCycleError, attrName, newValue)
            assert getattr(self.bytesLogFileLifeCycleError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLifeCycleError, attrName, badValue)

            assert getattr(self.bytesLogFileLifeCycleError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileLifeCycleError, attrName)
            assert getattr(self.bytesLogFileLifeCycleError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLifeCycleError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLifeCycleError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == False
            assert self.bytesLogFileLifeCycleError.to_dict() == {}
            assert str(self.bytesLogFileLifeCycleError) == "class not conform"

            setattr(self.bytesLogFileLifeCycleError, f"_{attrName}", goodValue)
            assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileLifeCycleError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileLifeCycleError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLifeCycleError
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

        for setTarget in (self.bytesLogFileLifeCycleError.set_target_from_file, self.bytesLogFileLifeCycleError.set_target_from_instance):
            self.bytesLogFileLifeCycleError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLifeCycleError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLifeCycleError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLifeCycleError.targetLogIsValid == True
            assert self.bytesLogFileLifeCycleError.targetLogEntryCount == 2
            assert self.bytesLogFileLifeCycleError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileLifeCycleError.targetLogIsValid == False
            assert self.bytesLogFileLifeCycleError.targetLogEntryCount == 2
            assert self.bytesLogFileLifeCycleError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileLifeCycleError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLifeCycleError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileLifeCycleError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLifeCycleError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileLifeCycleError, attrName, newValue)
            assert getattr(self.bytesLogFileLifeCycleError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLifeCycleError, attrName, badValue)

            assert getattr(self.bytesLogFileLifeCycleError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileLifeCycleError, attrName)
            assert getattr(self.bytesLogFileLifeCycleError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLifeCycleError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLifeCycleError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == False
            assert self.bytesLogFileLifeCycleError.to_dict() == {}
            assert str(self.bytesLogFileLifeCycleError) == "class not conform"

            setattr(self.bytesLogFileLifeCycleError, f"_{attrName}", goodValue)
            assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileLifeCycleError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileLifeCycleError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLifeCycleError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileLifeCycleError.to_dict()
        checksum = self.bytesLogFileLifeCycleError.checksum

        assert self.bytesLogFileLifeCycleError.update("not_a_dict") == False
        assert self.bytesLogFileLifeCycleError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileLifeCycleError.from_dict("not_a_dict") == False
        assert self.bytesLogFileLifeCycleError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLifeCycleError.checksum == checksum

        with mock.patch.object(BytesFileLifeCycleError, "to_dict", return_value=False):
            assert self.bytesLogFileLifeCycleError.to_dict() == {}
        with mock.patch.object(BytesFileLifeCycleError, "from_dict", return_value=False):
            assert self.bytesLogFileLifeCycleError.from_dict(data) == False
        with mock.patch.object(BytesFileLifeCycleError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileLifeCycleError.check_attributes_conformity() == False

        self.bytesLogFileLifeCycleError.lock()
        assert self.bytesLogFileLifeCycleError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLifeCycleError.from_dict(data) == False