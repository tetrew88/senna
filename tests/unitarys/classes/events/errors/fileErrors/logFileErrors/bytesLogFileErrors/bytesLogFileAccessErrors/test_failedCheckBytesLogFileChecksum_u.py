"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedCheckBytesLogFileChecksum import *

class Test_failedCheckBytesLogFileChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileChecksum

            attribute:
                failedCheckBytesLogFileChecksum: class to test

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
        self.failedCheckBytesLogFileChecksum = FailedCheckBytesLogFileChecksum(
            id=1,
            accessorName="testVerifier",
            accessType="verify",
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
            eventType="bytesLogFileAccessError",
            event="failed check bytes log file checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesLogFileChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesLogFileChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesLogFileChecksum, FailedCheckBytesLogFileChecksum)
        assert isinstance(self.failedCheckBytesLogFileChecksum, FileAccessError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, ClassAccessError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, ClassError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, ClassEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, Error)
        assert isinstance(self.failedCheckBytesLogFileChecksum, Event)
        assert isinstance(self.failedCheckBytesLogFileChecksum, MainClass)
        assert isinstance(self.failedCheckBytesLogFileChecksum, Exception)

        assert self.failedCheckBytesLogFileChecksum.id == 1
        assert self.failedCheckBytesLogFileChecksum.accessorName == "testVerifier"
        assert self.failedCheckBytesLogFileChecksum.accessType == "verify"
        assert self.failedCheckBytesLogFileChecksum.targetId == 42
        assert self.failedCheckBytesLogFileChecksum.eventType == "bytesLogFileAccessError"
        assert self.failedCheckBytesLogFileChecksum.event == "failed check bytes log file checksum"
        assert self.failedCheckBytesLogFileChecksum.eventCode == 500
        assert self.failedCheckBytesLogFileChecksum.classType == "FailedCheckBytesLogFileChecksum"
        assert self.failedCheckBytesLogFileChecksum.className == "FailedCheckBytesLogFileChecksum"
        assert self.failedCheckBytesLogFileChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesLogFileChecksum(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileAccessError"
        assert defaultErr.event == "failed check bytes log file checksum"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesLogFileChecksum"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesLogFileChecksum):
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
            FailedCheckBytesLogFileChecksum(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesLogFileChecksum.to_dict()
        createdError = FailedCheckBytesLogFileChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesLogFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testVerifier"
        assert createdError.accessType == "verify"
        assert createdError.eventType == "bytesLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileChecksum.__init_from_dict__({"accessorName": "testVerifier"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesLogFileChecksum.to_json()
        createdError = FailedCheckBytesLogFileChecksum.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesLogFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "bytesLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileChecksum.__init_from_json__(json.dumps({"accessorName": "testVerifier"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesLogFileChecksum.to_bytes()
        createdError = FailedCheckBytesLogFileChecksum.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesLogFileChecksum)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testVerifier"
        assert createdError.eventType == "bytesLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileChecksum.__init_from_bytes__(json.dumps({"accessorName": "testVerifier"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesLogFileChecksum.set_target_from_file, self.failedCheckBytesLogFileChecksum.set_target_from_instance):
            self.failedCheckBytesLogFileChecksum.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileChecksum.targetId == 55
            assert self.failedCheckBytesLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileChecksum.targetClassName == "CustomFile"
            assert self.failedCheckBytesLogFileChecksum.targetClassId == 12
            assert self.failedCheckBytesLogFileChecksum.targetClassCode == 0x120
            assert self.failedCheckBytesLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileChecksum.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesLogFileChecksum.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesLogFileChecksum.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesLogFileChecksum.targetId == 55
            assert self.failedCheckBytesLogFileChecksum.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesLogFileChecksum.lock()
        assert self.failedCheckBytesLogFileChecksum.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesLogFileChecksum.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesLogFileChecksum.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesLogFileChecksum.update({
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
        assert self.failedCheckBytesLogFileChecksum.targetFilePath == "data/updated.log"
        assert self.failedCheckBytesLogFileChecksum.targetFileName == "updated.log"
        assert self.failedCheckBytesLogFileChecksum.targetFileSize == 88
        assert self.failedCheckBytesLogFileChecksum.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesLogFileChecksum.targetId == 43
        assert self.failedCheckBytesLogFileChecksum.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesLogFileChecksum(
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessError_identity",
            event="failed check bytes log file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileChecksum_identity",
            description="instance of failed check bytes log file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes log file checksum error_identity",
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
                FailedCheckBytesLogFileChecksum.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesLogFileChecksum.__init_from_json__(instance.to_json()),
                FailedCheckBytesLogFileChecksum.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesLogFileChecksum, FileEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, FileError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, FileAccessError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, FailedCheckFileChecksum)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesFileEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesFileError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, FailedCheckBytesFileChecksum)
        assert isinstance(self.failedCheckBytesLogFileChecksum, LogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, LogFileError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, LogFileAccessError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, FailedCheckLogFileChecksum)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileChecksum, BytesLogFileAccessError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesLogFileChecksum.set_target_from_file, self.failedCheckBytesLogFileChecksum.set_target_from_instance):
            self.failedCheckBytesLogFileChecksum.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileChecksum.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesLogFileChecksum.targetBytesFormat == "png"
            assert self.failedCheckBytesLogFileChecksum.targetBytesIsBinary == True

            checksum = self.failedCheckBytesLogFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileChecksum.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesLogFileChecksum()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesLogFileChecksum, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileChecksum, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileChecksum, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileChecksum, attrName)
            assert getattr(self.failedCheckBytesLogFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileChecksum.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileChecksum.to_dict() == {}
            assert str(self.failedCheckBytesLogFileChecksum) == "class not conform"

            setattr(self.failedCheckBytesLogFileChecksum, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileChecksum.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesLogFileChecksum.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesLogFileChecksum.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileChecksum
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

        for setTarget in (self.failedCheckBytesLogFileChecksum.set_target_from_file, self.failedCheckBytesLogFileChecksum.set_target_from_instance):
            self.failedCheckBytesLogFileChecksum.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileChecksum.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileChecksum.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileChecksum.targetLogIsValid == True
            assert self.failedCheckBytesLogFileChecksum.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileChecksum.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckBytesLogFileChecksum.targetLogIsValid == False
            assert self.failedCheckBytesLogFileChecksum.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileChecksum.targetLogDamagedLineCount == 1

            checksum = self.failedCheckBytesLogFileChecksum.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileChecksum.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckBytesLogFileChecksum()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileChecksum(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckBytesLogFileChecksum, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileChecksum, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileChecksum, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileChecksum, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileChecksum, attrName)
            assert getattr(self.failedCheckBytesLogFileChecksum, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileChecksum, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileChecksum, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileChecksum.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileChecksum.to_dict() == {}
            assert str(self.failedCheckBytesLogFileChecksum) == "class not conform"

            setattr(self.failedCheckBytesLogFileChecksum, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileChecksum.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckBytesLogFileChecksum.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckBytesLogFileChecksum.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckBytesLogFileChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileChecksum
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckBytesLogFileChecksum.to_dict()
        checksum = self.failedCheckBytesLogFileChecksum.checksum

        assert self.failedCheckBytesLogFileChecksum.update("not_a_dict") == False
        assert self.failedCheckBytesLogFileChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesLogFileChecksum.from_dict("not_a_dict") == False
        assert self.failedCheckBytesLogFileChecksum.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileChecksum.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileChecksum, "to_dict", return_value=False):
            assert self.failedCheckBytesLogFileChecksum.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileChecksum, "from_dict", return_value=False):
            assert self.failedCheckBytesLogFileChecksum.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileChecksum, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesLogFileChecksum.check_attributes_conformity() == False

        self.failedCheckBytesLogFileChecksum.lock()
        assert self.failedCheckBytesLogFileChecksum.update({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileChecksum.from_dict(data) == False