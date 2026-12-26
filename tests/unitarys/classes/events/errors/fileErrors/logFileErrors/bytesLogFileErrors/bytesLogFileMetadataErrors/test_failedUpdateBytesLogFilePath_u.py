"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFilePath import *

class Test_failedUpdateBytesLogFilePath_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFilePath

            attribute:
                failedUpdateBytesLogFilePath: class to test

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
        self.failedUpdateBytesLogFilePath = FailedUpdateBytesLogFilePath(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            eventType="bytesLogFileMetadataError",
            event="failed update bytes log file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesLogFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesLogFilePath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFilePathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesLogFilePath, FailedUpdateBytesLogFilePath)
        assert isinstance(self.failedUpdateBytesLogFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFilePath, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesLogFilePath, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, ClassError)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesLogFileError)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesLogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, ClassEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, Error)
        assert isinstance(self.failedUpdateBytesLogFilePath, Event)
        assert isinstance(self.failedUpdateBytesLogFilePath, MainClass)
        assert isinstance(self.failedUpdateBytesLogFilePath, Exception)

        assert self.failedUpdateBytesLogFilePath.id == 1
        assert self.failedUpdateBytesLogFilePath.metadataField == "filePath"
        assert self.failedUpdateBytesLogFilePath.modifiedKeys == ["filePath"]
        assert self.failedUpdateBytesLogFilePath.targetId == 42
        assert self.failedUpdateBytesLogFilePath.eventType == "bytesLogFileMetadataError"
        assert self.failedUpdateBytesLogFilePath.event == "failed update bytes log file path"
        assert self.failedUpdateBytesLogFilePath.eventCode == 500
        assert self.failedUpdateBytesLogFilePath.classType == "FailedUpdateBytesLogFilePath"
        assert self.failedUpdateBytesLogFilePath.className == "FailedUpdateBytesLogFilePath"
        assert self.failedUpdateBytesLogFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesLogFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "filePath"
        assert defaultErr.modifiedKeys == ["filePath"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileMetadataError"
        assert defaultErr.event == "failed update bytes log file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesLogFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesLogFilePath):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateBytesLogFilePath(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesLogFilePath.to_dict()
        createdError = FailedUpdateBytesLogFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesLogFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "filePath"
        assert createdError.modifiedKeys == ["filePath"]
        assert createdError.eventType == "bytesLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFilePath.__init_from_dict__({"metadataField": "filePath"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesLogFilePath.to_json()
        createdError = FailedUpdateBytesLogFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesLogFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "bytesLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFilePath.__init_from_json__(json.dumps({"metadataField": "filePath"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesLogFilePath.to_bytes()
        createdError = FailedUpdateBytesLogFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesLogFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "bytesLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFilePath.__init_from_bytes__(json.dumps({"metadataField": "filePath"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesLogFilePath.set_target_from_file, self.failedUpdateBytesLogFilePath.set_target_from_instance):
            self.failedUpdateBytesLogFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFilePath.targetId == 55
            assert self.failedUpdateBytesLogFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFilePath.targetClassName == "CustomFile"
            assert self.failedUpdateBytesLogFilePath.targetClassId == 12
            assert self.failedUpdateBytesLogFilePath.targetClassCode == 0x120
            assert self.failedUpdateBytesLogFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFilePath.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesLogFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesLogFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesLogFilePath.targetId == 55
            assert self.failedUpdateBytesLogFilePath.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesLogFilePath.lock()
        assert self.failedUpdateBytesLogFilePath.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesLogFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesLogFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesLogFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesLogFilePath.update({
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
        assert self.failedUpdateBytesLogFilePath.targetFilePath == "data/updated.log"
        assert self.failedUpdateBytesLogFilePath.targetFileName == "updated.log"
        assert self.failedUpdateBytesLogFilePath.targetFileSize == 88
        assert self.failedUpdateBytesLogFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesLogFilePath.targetId == 43
        assert self.failedUpdateBytesLogFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesLogFilePath(
            metadataField="filePath_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="failed update bytes log file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFilePath_identity",
            description="instance of failed update bytes log file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes log file path error_identity",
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
                FailedUpdateBytesLogFilePath.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesLogFilePath.__init_from_json__(instance.to_json()),
                FailedUpdateBytesLogFilePath.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateBytesLogFilePath, FileEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, FileError)
        assert isinstance(self.failedUpdateBytesLogFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFilePath, FailedUpdateFilePath)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesFileError)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesFileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFilePath, FailedUpdateBytesFilePath)
        assert isinstance(self.failedUpdateBytesLogFilePath, LogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, LogFileError)
        assert isinstance(self.failedUpdateBytesLogFilePath, LogFileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFilePath, FailedUpdateLogFilePath)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesLogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesLogFileError)
        assert isinstance(self.failedUpdateBytesLogFilePath, BytesLogFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesLogFilePath.set_target_from_file, self.failedUpdateBytesLogFilePath.set_target_from_instance):
            self.failedUpdateBytesLogFilePath.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFilePath.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesLogFilePath.targetBytesFormat == "png"
            assert self.failedUpdateBytesLogFilePath.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesLogFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesLogFilePath.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesLogFilePath()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesLogFilePath, attrName, newValue)
            assert getattr(self.failedUpdateBytesLogFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesLogFilePath, attrName, badValue)

            assert getattr(self.failedUpdateBytesLogFilePath, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesLogFilePath, attrName)
            assert getattr(self.failedUpdateBytesLogFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesLogFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesLogFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesLogFilePath.check_attributes_conformity() == False
            assert self.failedUpdateBytesLogFilePath.to_dict() == {}
            assert str(self.failedUpdateBytesLogFilePath) == "class not conform"

            setattr(self.failedUpdateBytesLogFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesLogFilePath.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesLogFilePath.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesLogFilePath.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesLogFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesLogFilePath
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

        for setTarget in (self.failedUpdateBytesLogFilePath.set_target_from_file, self.failedUpdateBytesLogFilePath.set_target_from_instance):
            self.failedUpdateBytesLogFilePath.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFilePath.targetLogIsValid == True
            assert self.failedUpdateBytesLogFilePath.targetLogEntryCount == 2
            assert self.failedUpdateBytesLogFilePath.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateBytesLogFilePath.targetLogIsValid == False
            assert self.failedUpdateBytesLogFilePath.targetLogEntryCount == 2
            assert self.failedUpdateBytesLogFilePath.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateBytesLogFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesLogFilePath.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateBytesLogFilePath()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFilePath(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateBytesLogFilePath, attrName, newValue)
            assert getattr(self.failedUpdateBytesLogFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesLogFilePath, attrName, badValue)

            assert getattr(self.failedUpdateBytesLogFilePath, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateBytesLogFilePath, attrName)
            assert getattr(self.failedUpdateBytesLogFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesLogFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesLogFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesLogFilePath.check_attributes_conformity() == False
            assert self.failedUpdateBytesLogFilePath.to_dict() == {}
            assert str(self.failedUpdateBytesLogFilePath) == "class not conform"

            setattr(self.failedUpdateBytesLogFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesLogFilePath.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateBytesLogFilePath.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateBytesLogFilePath.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateBytesLogFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesLogFilePath
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateBytesLogFilePath.to_dict()
        checksum = self.failedUpdateBytesLogFilePath.checksum

        assert self.failedUpdateBytesLogFilePath.update("not_a_dict") == False
        assert self.failedUpdateBytesLogFilePath.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesLogFilePath.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesLogFilePath.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateBytesLogFilePath.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFilePath, "to_dict", return_value=False):
            assert self.failedUpdateBytesLogFilePath.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFilePath, "from_dict", return_value=False):
            assert self.failedUpdateBytesLogFilePath.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesLogFilePath.check_attributes_conformity() == False

        self.failedUpdateBytesLogFilePath.lock()
        assert self.failedUpdateBytesLogFilePath.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateBytesLogFilePath.from_dict(data) == False