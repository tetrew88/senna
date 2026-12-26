"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedUpdateBytesLogFileTags import *

class Test_failedUpdateBytesLogFileTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileTags

            attribute:
                failedUpdateBytesLogFileTags: class to test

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
        self.failedUpdateBytesLogFileTags = FailedUpdateBytesLogFileTags(
            id=1,
            tagAction="update",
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
            event="failed update bytes log file tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesLogFileTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesLogFileTags",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTagsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesLogFileTags, FailedUpdateBytesLogFileTags)
        assert isinstance(self.failedUpdateBytesLogFileTags, FileTagsError)
        assert isinstance(self.failedUpdateBytesLogFileTags, ClassTagsError)
        assert isinstance(self.failedUpdateBytesLogFileTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, ClassError)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesLogFileError)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesLogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, ClassEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, Error)
        assert isinstance(self.failedUpdateBytesLogFileTags, Event)
        assert isinstance(self.failedUpdateBytesLogFileTags, MainClass)
        assert isinstance(self.failedUpdateBytesLogFileTags, Exception)

        assert self.failedUpdateBytesLogFileTags.id == 1
        assert self.failedUpdateBytesLogFileTags.tagAction == "update"
        assert self.failedUpdateBytesLogFileTags.targetTag == "critical"
        assert self.failedUpdateBytesLogFileTags.targetId == 42
        assert self.failedUpdateBytesLogFileTags.eventType == "bytesLogFileTagsError"
        assert self.failedUpdateBytesLogFileTags.event == "failed update bytes log file tags"
        assert self.failedUpdateBytesLogFileTags.eventCode == 500
        assert self.failedUpdateBytesLogFileTags.classType == "FailedUpdateBytesLogFileTags"
        assert self.failedUpdateBytesLogFileTags.className == "FailedUpdateBytesLogFileTags"
        assert self.failedUpdateBytesLogFileTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesLogFileTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileTagsError"
        assert defaultErr.event == "failed update bytes log file tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesLogFileTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesLogFileTags):
            raise defaultErr
        with self.assertRaises(FileTagsError):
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
            FailedUpdateBytesLogFileTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesLogFileTags.to_dict()
        createdError = FailedUpdateBytesLogFileTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesLogFileTags)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFileTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesLogFileTags.to_json()
        createdError = FailedUpdateBytesLogFileTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesLogFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFileTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesLogFileTags.to_bytes()
        createdError = FailedUpdateBytesLogFileTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesLogFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesLogFileTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesLogFileTags.set_target_from_file, self.failedUpdateBytesLogFileTags.set_target_from_instance):
            self.failedUpdateBytesLogFileTags.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFileTags.targetId == 55
            assert self.failedUpdateBytesLogFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFileTags.targetClassName == "CustomFile"
            assert self.failedUpdateBytesLogFileTags.targetClassId == 12
            assert self.failedUpdateBytesLogFileTags.targetClassCode == 0x120
            assert self.failedUpdateBytesLogFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFileTags.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesLogFileTags.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesLogFileTags.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesLogFileTags.targetId == 55
            assert self.failedUpdateBytesLogFileTags.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesLogFileTags.lock()
        assert self.failedUpdateBytesLogFileTags.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesLogFileTags.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesLogFileTags.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesLogFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesLogFileTags.update({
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
        assert self.failedUpdateBytesLogFileTags.targetFilePath == "data/updated.log"
        assert self.failedUpdateBytesLogFileTags.targetFileName == "updated.log"
        assert self.failedUpdateBytesLogFileTags.targetFileSize == 88
        assert self.failedUpdateBytesLogFileTags.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesLogFileTags.targetId == 43
        assert self.failedUpdateBytesLogFileTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesLogFileTags(
            targetTag="_identity",
            tagAction="update_identity",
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
            event="failed update bytes log file tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTags_identity",
            description="instance of failed update bytes log file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes log file tags error_identity",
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
                FailedUpdateBytesLogFileTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesLogFileTags.__init_from_json__(instance.to_json()),
                FailedUpdateBytesLogFileTags.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesLogFileTags, FileEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, FileError)
        assert isinstance(self.failedUpdateBytesLogFileTags, FileTagsError)
        assert isinstance(self.failedUpdateBytesLogFileTags, FailedUpdateFileTags)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesFileError)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesFileTagsError)
        assert isinstance(self.failedUpdateBytesLogFileTags, FailedUpdateBytesFileTags)
        assert isinstance(self.failedUpdateBytesLogFileTags, LogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, LogFileError)
        assert isinstance(self.failedUpdateBytesLogFileTags, LogFileTagsError)
        assert isinstance(self.failedUpdateBytesLogFileTags, FailedUpdateLogFileTags)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesLogFileEvent)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesLogFileError)
        assert isinstance(self.failedUpdateBytesLogFileTags, BytesLogFileTagsError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesLogFileTags.set_target_from_file, self.failedUpdateBytesLogFileTags.set_target_from_instance):
            self.failedUpdateBytesLogFileTags.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFileTags.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesLogFileTags.targetBytesFormat == "png"
            assert self.failedUpdateBytesLogFileTags.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesLogFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesLogFileTags.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesLogFileTags()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesLogFileTags, attrName, newValue)
            assert getattr(self.failedUpdateBytesLogFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesLogFileTags, attrName, badValue)

            assert getattr(self.failedUpdateBytesLogFileTags, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesLogFileTags, attrName)
            assert getattr(self.failedUpdateBytesLogFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesLogFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesLogFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesLogFileTags.check_attributes_conformity() == False
            assert self.failedUpdateBytesLogFileTags.to_dict() == {}
            assert str(self.failedUpdateBytesLogFileTags) == "class not conform"

            setattr(self.failedUpdateBytesLogFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesLogFileTags.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesLogFileTags.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesLogFileTags.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesLogFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesLogFileTags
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

        for setTarget in (self.failedUpdateBytesLogFileTags.set_target_from_file, self.failedUpdateBytesLogFileTags.set_target_from_instance):
            self.failedUpdateBytesLogFileTags.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesLogFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesLogFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesLogFileTags.targetLogIsValid == True
            assert self.failedUpdateBytesLogFileTags.targetLogEntryCount == 2
            assert self.failedUpdateBytesLogFileTags.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateBytesLogFileTags.targetLogIsValid == False
            assert self.failedUpdateBytesLogFileTags.targetLogEntryCount == 2
            assert self.failedUpdateBytesLogFileTags.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateBytesLogFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesLogFileTags.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateBytesLogFileTags()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateBytesLogFileTags(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateBytesLogFileTags, attrName, newValue)
            assert getattr(self.failedUpdateBytesLogFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesLogFileTags, attrName, badValue)

            assert getattr(self.failedUpdateBytesLogFileTags, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateBytesLogFileTags, attrName)
            assert getattr(self.failedUpdateBytesLogFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesLogFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesLogFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesLogFileTags.check_attributes_conformity() == False
            assert self.failedUpdateBytesLogFileTags.to_dict() == {}
            assert str(self.failedUpdateBytesLogFileTags) == "class not conform"

            setattr(self.failedUpdateBytesLogFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesLogFileTags.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateBytesLogFileTags.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateBytesLogFileTags.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateBytesLogFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesLogFileTags
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateBytesLogFileTags.to_dict()
        checksum = self.failedUpdateBytesLogFileTags.checksum

        assert self.failedUpdateBytesLogFileTags.update("not_a_dict") == False
        assert self.failedUpdateBytesLogFileTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesLogFileTags.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesLogFileTags.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateBytesLogFileTags.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFileTags, "to_dict", return_value=False):
            assert self.failedUpdateBytesLogFileTags.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFileTags, "from_dict", return_value=False):
            assert self.failedUpdateBytesLogFileTags.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFileTags, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesLogFileTags.check_attributes_conformity() == False

        self.failedUpdateBytesLogFileTags.lock()
        assert self.failedUpdateBytesLogFileTags.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateBytesLogFileTags.from_dict(data) == False