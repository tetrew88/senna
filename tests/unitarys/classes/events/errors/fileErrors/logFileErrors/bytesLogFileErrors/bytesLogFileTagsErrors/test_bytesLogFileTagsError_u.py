"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.bytesLogFileTagsError import *

class Test_bytesLogFileTagsError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileTagsError

            attribute:
                bytesLogFileTagsError: class to test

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
        self.bytesLogFileTagsError = BytesLogFileTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="bytesLogFileTagsError",
            event="bytes log file tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileTagsError, BytesLogFileTagsError)
        assert isinstance(self.bytesLogFileTagsError, ClassTagsError)
        assert isinstance(self.bytesLogFileTagsError, ClassTagsEvent)
        assert isinstance(self.bytesLogFileTagsError, ClassError)
        assert isinstance(self.bytesLogFileTagsError, BytesLogFileError)
        assert isinstance(self.bytesLogFileTagsError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTagsError, ClassEvent)
        assert isinstance(self.bytesLogFileTagsError, Error)
        assert isinstance(self.bytesLogFileTagsError, Event)
        assert isinstance(self.bytesLogFileTagsError, MainClass)
        assert isinstance(self.bytesLogFileTagsError, Exception)

        assert self.bytesLogFileTagsError.id == 1
        assert self.bytesLogFileTagsError.tagAction == "add"
        assert self.bytesLogFileTagsError.targetTag == "critical"
        assert self.bytesLogFileTagsError.targetId == 42
        assert self.bytesLogFileTagsError.eventType == "bytesLogFileTagsError"
        assert self.bytesLogFileTagsError.event == "bytes log file tags error"
        assert self.bytesLogFileTagsError.eventCode == 500
        assert self.bytesLogFileTagsError.classType == "BytesLogFileTagsError"
        assert self.bytesLogFileTagsError.className == "BytesLogFileTagsError"
        assert self.bytesLogFileTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileTagsError"
        assert defaultErr.event == "bytes log file tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesLogFileTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            BytesLogFileTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileTagsError.to_dict()
        createdError = BytesLogFileTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileTagsError.to_json()
        createdError = BytesLogFileTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileTagsError)
        assert isinstance(createdError, BytesLogFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileTagsError.to_bytes()
        createdError = BytesLogFileTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileTagsError)
        assert isinstance(createdError, BytesLogFileError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileTagsError.set_target_from_file, self.bytesLogFileTagsError.set_target_from_instance):
            self.bytesLogFileTagsError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagsError.targetId == 55
            assert self.bytesLogFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagsError.targetClassName == "CustomFile"
            assert self.bytesLogFileTagsError.targetClassId == 12
            assert self.bytesLogFileTagsError.targetClassCode == 0x120
            assert self.bytesLogFileTagsError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagsError.targetFileName == sourceFile.fileName
            assert self.bytesLogFileTagsError.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileTagsError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileTagsError.targetId == 55
            assert self.bytesLogFileTagsError.targetFileSize == sourceFile.fileSize

        self.bytesLogFileTagsError.lock()
        assert self.bytesLogFileTagsError.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileTagsError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileTagsError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileTagsError.update({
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
        assert self.bytesLogFileTagsError.targetFilePath == "data/updated.log"
        assert self.bytesLogFileTagsError.targetFileName == "updated.log"
        assert self.bytesLogFileTagsError.targetFileSize == 88
        assert self.bytesLogFileTagsError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileTagsError.targetId == 43
        assert self.bytesLogFileTagsError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileTagsError, attrName, new=badValue):
                assert self.bytesLogFileTagsError.check_attributes_conformity() == False
                assert self.bytesLogFileTagsError.to_dict() == {}
                assert str(self.bytesLogFileTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileTagsError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileTagsError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesLogFileTagsError.to_dict()
        checksum = self.bytesLogFileTagsError.checksum

        assert self.bytesLogFileTagsError.update(False) == False
        assert self.bytesLogFileTagsError.update({"unknownOnly": 123}) == False
        assert self.bytesLogFileTagsError.from_dict(False) == False
        assert self.bytesLogFileTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileTagsError, 'from_dict', return_value=False):
            assert self.bytesLogFileTagsError.from_dict(data) == False

        with patch.object(BytesFileTagsError, 'to_dict', return_value=False):
            assert self.bytesLogFileTagsError.to_dict() == {}

        assert self.bytesLogFileTagsError.checksum == checksum

        self.bytesLogFileTagsError.lock()
        checksum = self.bytesLogFileTagsError.checksum
        assert self.bytesLogFileTagsError.update({"targetFileSize": 999}) == False
        assert self.bytesLogFileTagsError.from_dict(data) == False
        assert self.bytesLogFileTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsError_identity",
            event="bytes log file tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileTagsError_identity",
            description="instance of bytes log file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes log file tags error of the core_identity",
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
                BytesLogFileTagsError.__init_from_dict__(instance.to_dict()),
                BytesLogFileTagsError.__init_from_json__(instance.to_json()),
                BytesLogFileTagsError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileTagsError, FileEvent)
        assert isinstance(self.bytesLogFileTagsError, FileError)
        assert isinstance(self.bytesLogFileTagsError, FileTagsError)
        assert isinstance(self.bytesLogFileTagsError, BytesFileEvent)
        assert isinstance(self.bytesLogFileTagsError, BytesFileError)
        assert isinstance(self.bytesLogFileTagsError, BytesFileTagsError)
        assert isinstance(self.bytesLogFileTagsError, LogFileEvent)
        assert isinstance(self.bytesLogFileTagsError, LogFileError)
        assert isinstance(self.bytesLogFileTagsError, LogFileTagsError)
        assert isinstance(self.bytesLogFileTagsError, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTagsError, BytesLogFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTagsError.set_target_from_file, self.bytesLogFileTagsError.set_target_from_instance):
            self.bytesLogFileTagsError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagsError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagsError.targetBytesIsAnalyzed == True
            assert self.bytesLogFileTagsError.targetBytesFormat == "png"
            assert self.bytesLogFileTagsError.targetBytesIsBinary == True

            checksum = self.bytesLogFileTagsError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTagsError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileTagsError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileTagsError, attrName, newValue)
            assert getattr(self.bytesLogFileTagsError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTagsError, attrName, badValue)

            assert getattr(self.bytesLogFileTagsError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileTagsError, attrName)
            assert getattr(self.bytesLogFileTagsError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTagsError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTagsError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTagsError.check_attributes_conformity() == False
            assert self.bytesLogFileTagsError.to_dict() == {}
            assert str(self.bytesLogFileTagsError) == "class not conform"

            setattr(self.bytesLogFileTagsError, f"_{attrName}", goodValue)
            assert self.bytesLogFileTagsError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileTagsError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileTagsError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTagsError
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

        for setTarget in (self.bytesLogFileTagsError.set_target_from_file, self.bytesLogFileTagsError.set_target_from_instance):
            self.bytesLogFileTagsError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTagsError.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTagsError.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTagsError.targetLogIsValid == True
            assert self.bytesLogFileTagsError.targetLogEntryCount == 2
            assert self.bytesLogFileTagsError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileTagsError.targetLogIsValid == False
            assert self.bytesLogFileTagsError.targetLogEntryCount == 2
            assert self.bytesLogFileTagsError.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileTagsError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTagsError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileTagsError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTagsError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileTagsError, attrName, newValue)
            assert getattr(self.bytesLogFileTagsError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTagsError, attrName, badValue)

            assert getattr(self.bytesLogFileTagsError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileTagsError, attrName)
            assert getattr(self.bytesLogFileTagsError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTagsError, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTagsError, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTagsError.check_attributes_conformity() == False
            assert self.bytesLogFileTagsError.to_dict() == {}
            assert str(self.bytesLogFileTagsError) == "class not conform"

            setattr(self.bytesLogFileTagsError, f"_{attrName}", goodValue)
            assert self.bytesLogFileTagsError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileTagsError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileTagsError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTagsError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileTagsError.to_dict()
        checksum = self.bytesLogFileTagsError.checksum

        assert self.bytesLogFileTagsError.update("not_a_dict") == False
        assert self.bytesLogFileTagsError.update({"unknownKey": 1}) == False
        assert self.bytesLogFileTagsError.from_dict("not_a_dict") == False
        assert self.bytesLogFileTagsError.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTagsError.checksum == checksum

        with mock.patch.object(BytesFileTagsError, "to_dict", return_value=False):
            assert self.bytesLogFileTagsError.to_dict() == {}
        with mock.patch.object(BytesFileTagsError, "from_dict", return_value=False):
            assert self.bytesLogFileTagsError.from_dict(data) == False
        with mock.patch.object(BytesFileTagsError, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileTagsError.check_attributes_conformity() == False

        self.bytesLogFileTagsError.lock()
        assert self.bytesLogFileTagsError.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTagsError.from_dict(data) == False