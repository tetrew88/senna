"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileExecutability import *

class Test_failedCheckBytesLogFileExecutability_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileExecutability

            attribute:
                failedCheckBytesLogFileExecutability: class to test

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
        self.failedCheckBytesLogFileExecutability = FailedCheckBytesLogFileExecutability(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            eventType="bytesLogFileInformationError",
            event="failed check bytes log file executability",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesLogFileExecutability",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesLogFileExecutability",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileExecutabilityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesLogFileExecutability, FailedCheckBytesLogFileExecutability)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, ClassAccessError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, ClassError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, ClassEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, Error)
        assert isinstance(self.failedCheckBytesLogFileExecutability, Event)
        assert isinstance(self.failedCheckBytesLogFileExecutability, MainClass)
        assert isinstance(self.failedCheckBytesLogFileExecutability, Exception)

        assert self.failedCheckBytesLogFileExecutability.id == 1
        assert self.failedCheckBytesLogFileExecutability.accessorName == "testAccessor"
        assert self.failedCheckBytesLogFileExecutability.accessType == "check"
        assert self.failedCheckBytesLogFileExecutability.targetId == 42
        assert self.failedCheckBytesLogFileExecutability.eventType == "bytesLogFileInformationError"
        assert self.failedCheckBytesLogFileExecutability.event == "failed check bytes log file executability"
        assert self.failedCheckBytesLogFileExecutability.eventCode == 500
        assert self.failedCheckBytesLogFileExecutability.classType == "FailedCheckBytesLogFileExecutability"
        assert self.failedCheckBytesLogFileExecutability.className == "FailedCheckBytesLogFileExecutability"
        assert self.failedCheckBytesLogFileExecutability.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesLogFileExecutability(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileInformationError"
        assert defaultErr.event == "failed check bytes log file executability"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesLogFileExecutability"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesLogFileExecutability):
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
            FailedCheckBytesLogFileExecutability(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesLogFileExecutability.to_dict()
        createdError = FailedCheckBytesLogFileExecutability.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesLogFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileExecutability.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesLogFileExecutability.to_json()
        createdError = FailedCheckBytesLogFileExecutability.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesLogFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileExecutability.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesLogFileExecutability.to_bytes()
        createdError = FailedCheckBytesLogFileExecutability.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesLogFileExecutability)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileExecutability.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesLogFileExecutability.set_target_from_file, self.failedCheckBytesLogFileExecutability.set_target_from_instance):
            self.failedCheckBytesLogFileExecutability.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileExecutability.targetId == 55
            assert self.failedCheckBytesLogFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileExecutability.targetClassName == "CustomFile"
            assert self.failedCheckBytesLogFileExecutability.targetClassId == 12
            assert self.failedCheckBytesLogFileExecutability.targetClassCode == 0x120
            assert self.failedCheckBytesLogFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileExecutability.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesLogFileExecutability.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesLogFileExecutability.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesLogFileExecutability.targetId == 55
            assert self.failedCheckBytesLogFileExecutability.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesLogFileExecutability.lock()
        assert self.failedCheckBytesLogFileExecutability.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesLogFileExecutability.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesLogFileExecutability.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesLogFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesLogFileExecutability.update({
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
        assert self.failedCheckBytesLogFileExecutability.targetFilePath == "data/updated.log"
        assert self.failedCheckBytesLogFileExecutability.targetFileName == "updated.log"
        assert self.failedCheckBytesLogFileExecutability.targetFileSize == 88
        assert self.failedCheckBytesLogFileExecutability.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesLogFileExecutability.targetId == 43
        assert self.failedCheckBytesLogFileExecutability.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesLogFileExecutability(
            accessorName="_identity",
            accessType="check_identity",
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
            eventType="fileInformationError_identity",
            event="failed check bytes log file executability_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileExecutability_identity",
            description="instance of failed check bytes log file executability error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileExecutability_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes log file executability error_identity",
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
                FailedCheckBytesLogFileExecutability.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesLogFileExecutability.__init_from_json__(instance.to_json()),
                FailedCheckBytesLogFileExecutability.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesLogFileExecutability, FileEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FileError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FileAccessError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FileInformationError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FailedCheckFileExecutability)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesFileEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesFileError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesFileInformationError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FailedCheckBytesFileExecutability)
        assert isinstance(self.failedCheckBytesLogFileExecutability, LogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, LogFileError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, LogFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, LogFileInformationError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, FailedCheckLogFileExecutability)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesLogFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileExecutability, BytesLogFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesLogFileExecutability.set_target_from_file, self.failedCheckBytesLogFileExecutability.set_target_from_instance):
            self.failedCheckBytesLogFileExecutability.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileExecutability.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesLogFileExecutability.targetBytesFormat == "png"
            assert self.failedCheckBytesLogFileExecutability.targetBytesIsBinary == True

            checksum = self.failedCheckBytesLogFileExecutability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileExecutability.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesLogFileExecutability()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesLogFileExecutability, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileExecutability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileExecutability, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileExecutability, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileExecutability, attrName)
            assert getattr(self.failedCheckBytesLogFileExecutability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileExecutability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileExecutability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileExecutability.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileExecutability.to_dict() == {}
            assert str(self.failedCheckBytesLogFileExecutability) == "class not conform"

            setattr(self.failedCheckBytesLogFileExecutability, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileExecutability.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesLogFileExecutability.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesLogFileExecutability.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesLogFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileExecutability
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

        for setTarget in (self.failedCheckBytesLogFileExecutability.set_target_from_file, self.failedCheckBytesLogFileExecutability.set_target_from_instance):
            self.failedCheckBytesLogFileExecutability.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileExecutability.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileExecutability.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileExecutability.targetLogIsValid == True
            assert self.failedCheckBytesLogFileExecutability.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileExecutability.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckBytesLogFileExecutability.targetLogIsValid == False
            assert self.failedCheckBytesLogFileExecutability.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileExecutability.targetLogDamagedLineCount == 1

            checksum = self.failedCheckBytesLogFileExecutability.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileExecutability.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckBytesLogFileExecutability()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileExecutability(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckBytesLogFileExecutability, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileExecutability, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileExecutability, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileExecutability, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileExecutability, attrName)
            assert getattr(self.failedCheckBytesLogFileExecutability, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileExecutability, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileExecutability, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileExecutability.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileExecutability.to_dict() == {}
            assert str(self.failedCheckBytesLogFileExecutability) == "class not conform"

            setattr(self.failedCheckBytesLogFileExecutability, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileExecutability.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckBytesLogFileExecutability.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckBytesLogFileExecutability.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckBytesLogFileExecutability(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileExecutability
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckBytesLogFileExecutability.to_dict()
        checksum = self.failedCheckBytesLogFileExecutability.checksum

        assert self.failedCheckBytesLogFileExecutability.update("not_a_dict") == False
        assert self.failedCheckBytesLogFileExecutability.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesLogFileExecutability.from_dict("not_a_dict") == False
        assert self.failedCheckBytesLogFileExecutability.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileExecutability.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileExecutability, "to_dict", return_value=False):
            assert self.failedCheckBytesLogFileExecutability.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileExecutability, "from_dict", return_value=False):
            assert self.failedCheckBytesLogFileExecutability.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileExecutability, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesLogFileExecutability.check_attributes_conformity() == False

        self.failedCheckBytesLogFileExecutability.lock()
        assert self.failedCheckBytesLogFileExecutability.update({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileExecutability.from_dict(data) == False