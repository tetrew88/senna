"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedAddBytesLogFileTag import *

class Test_failedAddBytesLogFileTag_u(unittest.TestCase):
    """
        testing class of the FailedAddBytesLogFileTag

            attribute:
                failedAddBytesLogFileTag: class to test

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
        self.failedAddBytesLogFileTag = FailedAddBytesLogFileTag(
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
            event="failed add bytes log file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddBytesLogFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddBytesLogFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddBytesLogFileTag, FailedAddBytesLogFileTag)
        assert isinstance(self.failedAddBytesLogFileTag, FileTagsError)
        assert isinstance(self.failedAddBytesLogFileTag, ClassTagsError)
        assert isinstance(self.failedAddBytesLogFileTag, ClassTagsEvent)
        assert isinstance(self.failedAddBytesLogFileTag, ClassError)
        assert isinstance(self.failedAddBytesLogFileTag, BytesLogFileError)
        assert isinstance(self.failedAddBytesLogFileTag, BytesLogFileEvent)
        assert isinstance(self.failedAddBytesLogFileTag, ClassEvent)
        assert isinstance(self.failedAddBytesLogFileTag, Error)
        assert isinstance(self.failedAddBytesLogFileTag, Event)
        assert isinstance(self.failedAddBytesLogFileTag, MainClass)
        assert isinstance(self.failedAddBytesLogFileTag, Exception)

        assert self.failedAddBytesLogFileTag.id == 1
        assert self.failedAddBytesLogFileTag.tagAction == "add"
        assert self.failedAddBytesLogFileTag.targetTag == "critical"
        assert self.failedAddBytesLogFileTag.targetId == 42
        assert self.failedAddBytesLogFileTag.eventType == "bytesLogFileTagsError"
        assert self.failedAddBytesLogFileTag.event == "failed add bytes log file tag"
        assert self.failedAddBytesLogFileTag.eventCode == 500
        assert self.failedAddBytesLogFileTag.classType == "FailedAddBytesLogFileTag"
        assert self.failedAddBytesLogFileTag.className == "FailedAddBytesLogFileTag"
        assert self.failedAddBytesLogFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddBytesLogFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileTagsError"
        assert defaultErr.event == "failed add bytes log file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddBytesLogFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddBytesLogFileTag):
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
            FailedAddBytesLogFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddBytesLogFileTag.to_dict()
        createdError = FailedAddBytesLogFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddBytesLogFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddBytesLogFileTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddBytesLogFileTag.to_json()
        createdError = FailedAddBytesLogFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddBytesLogFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddBytesLogFileTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddBytesLogFileTag.to_bytes()
        createdError = FailedAddBytesLogFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddBytesLogFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "bytesLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddBytesLogFileTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAddBytesLogFileTag.set_target_from_file, self.failedAddBytesLogFileTag.set_target_from_instance):
            self.failedAddBytesLogFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAddBytesLogFileTag.targetId == 55
            assert self.failedAddBytesLogFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddBytesLogFileTag.targetClassName == "CustomFile"
            assert self.failedAddBytesLogFileTag.targetClassId == 12
            assert self.failedAddBytesLogFileTag.targetClassCode == 0x120
            assert self.failedAddBytesLogFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddBytesLogFileTag.targetFileName == sourceFile.fileName
            assert self.failedAddBytesLogFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedAddBytesLogFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAddBytesLogFileTag.targetId == 55
            assert self.failedAddBytesLogFileTag.targetFileSize == sourceFile.fileSize

        self.failedAddBytesLogFileTag.lock()
        assert self.failedAddBytesLogFileTag.set_target_from_file(sourceFile) == False
        assert self.failedAddBytesLogFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAddBytesLogFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAddBytesLogFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAddBytesLogFileTag.update({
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
        assert self.failedAddBytesLogFileTag.targetFilePath == "data/updated.log"
        assert self.failedAddBytesLogFileTag.targetFileName == "updated.log"
        assert self.failedAddBytesLogFileTag.targetFileSize == 88
        assert self.failedAddBytesLogFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAddBytesLogFileTag.targetId == 43
        assert self.failedAddBytesLogFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddBytesLogFileTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            event="failed add bytes log file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddFileTag_identity",
            description="instance of failed add bytes log file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add bytes log file tag error_identity",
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
                FailedAddBytesLogFileTag.__init_from_dict__(instance.to_dict()),
                FailedAddBytesLogFileTag.__init_from_json__(instance.to_json()),
                FailedAddBytesLogFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAddBytesLogFileTag, FileEvent)
        assert isinstance(self.failedAddBytesLogFileTag, FileError)
        assert isinstance(self.failedAddBytesLogFileTag, FileTagsError)
        assert isinstance(self.failedAddBytesLogFileTag, FailedAddFileTag)
        assert isinstance(self.failedAddBytesLogFileTag, BytesFileEvent)
        assert isinstance(self.failedAddBytesLogFileTag, BytesFileError)
        assert isinstance(self.failedAddBytesLogFileTag, BytesFileTagsError)
        assert isinstance(self.failedAddBytesLogFileTag, FailedAddBytesFileTag)
        assert isinstance(self.failedAddBytesLogFileTag, LogFileEvent)
        assert isinstance(self.failedAddBytesLogFileTag, LogFileError)
        assert isinstance(self.failedAddBytesLogFileTag, LogFileTagsError)
        assert isinstance(self.failedAddBytesLogFileTag, FailedAddLogFileTag)
        assert isinstance(self.failedAddBytesLogFileTag, BytesLogFileEvent)
        assert isinstance(self.failedAddBytesLogFileTag, BytesLogFileError)
        assert isinstance(self.failedAddBytesLogFileTag, BytesLogFileTagsError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedAddBytesLogFileTag.set_target_from_file, self.failedAddBytesLogFileTag.set_target_from_instance):
            self.failedAddBytesLogFileTag.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedAddBytesLogFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddBytesLogFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddBytesLogFileTag.targetBytesIsAnalyzed == True
            assert self.failedAddBytesLogFileTag.targetBytesFormat == "png"
            assert self.failedAddBytesLogFileTag.targetBytesIsBinary == True

            checksum = self.failedAddBytesLogFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddBytesLogFileTag.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedAddBytesLogFileTag()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedAddBytesLogFileTag, attrName, newValue)
            assert getattr(self.failedAddBytesLogFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddBytesLogFileTag, attrName, badValue)

            assert getattr(self.failedAddBytesLogFileTag, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAddBytesLogFileTag, attrName)
            assert getattr(self.failedAddBytesLogFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddBytesLogFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddBytesLogFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddBytesLogFileTag.check_attributes_conformity() == False
            assert self.failedAddBytesLogFileTag.to_dict() == {}
            assert str(self.failedAddBytesLogFileTag) == "class not conform"

            setattr(self.failedAddBytesLogFileTag, f"_{attrName}", goodValue)
            assert self.failedAddBytesLogFileTag.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedAddBytesLogFileTag.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedAddBytesLogFileTag.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedAddBytesLogFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddBytesLogFileTag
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

        for setTarget in (self.failedAddBytesLogFileTag.set_target_from_file, self.failedAddBytesLogFileTag.set_target_from_instance):
            self.failedAddBytesLogFileTag.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedAddBytesLogFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddBytesLogFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddBytesLogFileTag.targetLogIsValid == True
            assert self.failedAddBytesLogFileTag.targetLogEntryCount == 2
            assert self.failedAddBytesLogFileTag.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedAddBytesLogFileTag.targetLogIsValid == False
            assert self.failedAddBytesLogFileTag.targetLogEntryCount == 2
            assert self.failedAddBytesLogFileTag.targetLogDamagedLineCount == 1

            checksum = self.failedAddBytesLogFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddBytesLogFileTag.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedAddBytesLogFileTag()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedAddBytesLogFileTag(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedAddBytesLogFileTag, attrName, newValue)
            assert getattr(self.failedAddBytesLogFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddBytesLogFileTag, attrName, badValue)

            assert getattr(self.failedAddBytesLogFileTag, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedAddBytesLogFileTag, attrName)
            assert getattr(self.failedAddBytesLogFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddBytesLogFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddBytesLogFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddBytesLogFileTag.check_attributes_conformity() == False
            assert self.failedAddBytesLogFileTag.to_dict() == {}
            assert str(self.failedAddBytesLogFileTag) == "class not conform"

            setattr(self.failedAddBytesLogFileTag, f"_{attrName}", goodValue)
            assert self.failedAddBytesLogFileTag.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedAddBytesLogFileTag.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedAddBytesLogFileTag.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedAddBytesLogFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddBytesLogFileTag
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedAddBytesLogFileTag.to_dict()
        checksum = self.failedAddBytesLogFileTag.checksum

        assert self.failedAddBytesLogFileTag.update("not_a_dict") == False
        assert self.failedAddBytesLogFileTag.update({"unknownKey": 1}) == False
        assert self.failedAddBytesLogFileTag.from_dict("not_a_dict") == False
        assert self.failedAddBytesLogFileTag.from_dict({"targetLogIsValid": False}) == False
        assert self.failedAddBytesLogFileTag.checksum == checksum

        with mock.patch.object(FailedAddBytesFileTag, "to_dict", return_value=False):
            assert self.failedAddBytesLogFileTag.to_dict() == {}
        with mock.patch.object(FailedAddBytesFileTag, "from_dict", return_value=False):
            assert self.failedAddBytesLogFileTag.from_dict(data) == False
        with mock.patch.object(FailedAddBytesFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedAddBytesLogFileTag.check_attributes_conformity() == False

        self.failedAddBytesLogFileTag.lock()
        assert self.failedAddBytesLogFileTag.update({"targetLogIsValid": False}) == False
        assert self.failedAddBytesLogFileTag.from_dict(data) == False