"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileSourceName import *

class Test_failedUpdateBytesLogFileSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileSourceName

            attribute:
                failedUpdateBytesLogFileSourceName: class to test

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
        self.failedUpdateBytesLogFileSourceName = FailedUpdateBytesLogFileSourceName(
            id=1,
            metadataField="sourceName",
            modifiedKeys=["sourceName"],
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
            event="failed update bytes log file source name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesLogFileSourceName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesLogFileSourceName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileSourceNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FailedUpdateBytesLogFileSourceName)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, ClassError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesLogFileError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesLogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, ClassEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, Error)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, Event)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, MainClass)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, Exception)

        assert self.failedUpdateBytesLogFileSourceName.id == 1
        assert self.failedUpdateBytesLogFileSourceName.metadataField == "sourceName"
        assert self.failedUpdateBytesLogFileSourceName.modifiedKeys == ["sourceName"]
        assert self.failedUpdateBytesLogFileSourceName.targetId == 42
        assert self.failedUpdateBytesLogFileSourceName.eventType == "bytesLogFileMetadataError"
        assert self.failedUpdateBytesLogFileSourceName.event == "failed update bytes log file source name"
        assert self.failedUpdateBytesLogFileSourceName.eventCode == 500
        assert self.failedUpdateBytesLogFileSourceName.classType == "FailedUpdateBytesLogFileSourceName"
        assert self.failedUpdateBytesLogFileSourceName.className == "FailedUpdateBytesLogFileSourceName"
        assert self.failedUpdateBytesLogFileSourceName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesLogFileSourceName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "sourceName"
        assert defaultErr.modifiedKeys == ["sourceName"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileMetadataError"
        assert defaultErr.event == "failed update bytes log file source name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesLogFileSourceName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesLogFileSourceName):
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
            FailedUpdateBytesLogFileSourceName(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesLogFileSourceName.to_dict()
        createdError = FailedUpdateBytesLogFileSourceName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesLogFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "sourceName"
        assert createdError.modifiedKeys == ["sourceName"]
        assert createdError.eventType == "bytesLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFileSourceName.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesLogFileSourceName.to_json()
        createdError = FailedUpdateBytesLogFileSourceName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesLogFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "bytesLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFileSourceName.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesLogFileSourceName.to_bytes()
        createdError = FailedUpdateBytesLogFileSourceName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesLogFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "bytesLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFileSourceName.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesLogFileSourceName.set_target_from_file, self.failedUpdateBytesLogFileSourceName.set_target_from_instance):
            self.failedUpdateBytesLogFileSourceName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFileSourceName.targetId == 55
            assert self.failedUpdateBytesLogFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFileSourceName.targetClassName == "CustomFile"
            assert self.failedUpdateBytesLogFileSourceName.targetClassId == 12
            assert self.failedUpdateBytesLogFileSourceName.targetClassCode == 0x120
            assert self.failedUpdateBytesLogFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFileSourceName.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesLogFileSourceName.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesLogFileSourceName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesLogFileSourceName.targetId == 55
            assert self.failedUpdateBytesLogFileSourceName.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesLogFileSourceName.lock()
        assert self.failedUpdateBytesLogFileSourceName.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesLogFileSourceName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesLogFileSourceName.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesLogFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesLogFileSourceName.update({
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
        assert self.failedUpdateBytesLogFileSourceName.targetFilePath == "data/updated.log"
        assert self.failedUpdateBytesLogFileSourceName.targetFileName == "updated.log"
        assert self.failedUpdateBytesLogFileSourceName.targetFileSize == 88
        assert self.failedUpdateBytesLogFileSourceName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesLogFileSourceName.targetId == 43
        assert self.failedUpdateBytesLogFileSourceName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesLogFileSourceName(
            metadataField="sourceName_identity",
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
            event="failed update bytes log file source name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileSourceName_identity",
            description="instance of failed update bytes log file source name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileSourceName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes log file source name error_identity",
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
                FailedUpdateBytesLogFileSourceName.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesLogFileSourceName.__init_from_json__(instance.to_json()),
                FailedUpdateBytesLogFileSourceName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FileEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FileError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FailedUpdateFileSourceName)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesFileError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesFileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FailedUpdateBytesFileSourceName)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, LogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, LogFileError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, LogFileMetadataError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, FailedUpdateLogFileSourceName)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesLogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesLogFileError)
        assert isinstance(self.failedUpdateBytesLogFileSourceName, BytesLogFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesLogFileSourceName.set_target_from_file, self.failedUpdateBytesLogFileSourceName.set_target_from_instance):
            self.failedUpdateBytesLogFileSourceName.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFileSourceName.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesLogFileSourceName.targetBytesFormat == "png"
            assert self.failedUpdateBytesLogFileSourceName.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesLogFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesLogFileSourceName.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesLogFileSourceName()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesLogFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateBytesLogFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesLogFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateBytesLogFileSourceName, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesLogFileSourceName, attrName)
            assert getattr(self.failedUpdateBytesLogFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesLogFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesLogFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesLogFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateBytesLogFileSourceName.to_dict() == {}
            assert str(self.failedUpdateBytesLogFileSourceName) == "class not conform"

            setattr(self.failedUpdateBytesLogFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesLogFileSourceName.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesLogFileSourceName.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesLogFileSourceName.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesLogFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesLogFileSourceName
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

        for setTarget in (self.failedUpdateBytesLogFileSourceName.set_target_from_file, self.failedUpdateBytesLogFileSourceName.set_target_from_instance):
            self.failedUpdateBytesLogFileSourceName.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFileSourceName.targetLogIsValid == True
            assert self.failedUpdateBytesLogFileSourceName.targetLogEntryCount == 2
            assert self.failedUpdateBytesLogFileSourceName.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateBytesLogFileSourceName.targetLogIsValid == False
            assert self.failedUpdateBytesLogFileSourceName.targetLogEntryCount == 2
            assert self.failedUpdateBytesLogFileSourceName.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateBytesLogFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesLogFileSourceName.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateBytesLogFileSourceName()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileSourceName(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateBytesLogFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateBytesLogFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesLogFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateBytesLogFileSourceName, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateBytesLogFileSourceName, attrName)
            assert getattr(self.failedUpdateBytesLogFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesLogFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesLogFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesLogFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateBytesLogFileSourceName.to_dict() == {}
            assert str(self.failedUpdateBytesLogFileSourceName) == "class not conform"

            setattr(self.failedUpdateBytesLogFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesLogFileSourceName.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateBytesLogFileSourceName.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateBytesLogFileSourceName.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateBytesLogFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesLogFileSourceName
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateBytesLogFileSourceName.to_dict()
        checksum = self.failedUpdateBytesLogFileSourceName.checksum

        assert self.failedUpdateBytesLogFileSourceName.update("not_a_dict") == False
        assert self.failedUpdateBytesLogFileSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesLogFileSourceName.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesLogFileSourceName.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateBytesLogFileSourceName.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFileSourceName, "to_dict", return_value=False):
            assert self.failedUpdateBytesLogFileSourceName.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFileSourceName, "from_dict", return_value=False):
            assert self.failedUpdateBytesLogFileSourceName.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFileSourceName, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesLogFileSourceName.check_attributes_conformity() == False

        self.failedUpdateBytesLogFileSourceName.lock()
        assert self.failedUpdateBytesLogFileSourceName.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateBytesLogFileSourceName.from_dict(data) == False