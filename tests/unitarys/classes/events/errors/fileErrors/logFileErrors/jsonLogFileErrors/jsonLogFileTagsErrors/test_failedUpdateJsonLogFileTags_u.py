"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedUpdateJsonLogFileTags import *

class Test_failedUpdateJsonLogFileTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileTags

            attribute:
                failedUpdateJsonLogFileTags: class to test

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
        self.failedUpdateJsonLogFileTags = FailedUpdateJsonLogFileTags(
            id=1,
            tagAction="update",
            targetTag="critical",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileTagsError",
            event="failed update json log file tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonLogFileTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonLogFileTags",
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
        assert isinstance(self.failedUpdateJsonLogFileTags, FailedUpdateJsonLogFileTags)
        assert isinstance(self.failedUpdateJsonLogFileTags, FileTagsError)
        assert isinstance(self.failedUpdateJsonLogFileTags, ClassTagsError)
        assert isinstance(self.failedUpdateJsonLogFileTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, ClassError)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonLogFileError)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonLogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, ClassEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, Error)
        assert isinstance(self.failedUpdateJsonLogFileTags, Event)
        assert isinstance(self.failedUpdateJsonLogFileTags, MainClass)
        assert isinstance(self.failedUpdateJsonLogFileTags, Exception)

        assert self.failedUpdateJsonLogFileTags.id == 1
        assert self.failedUpdateJsonLogFileTags.tagAction == "update"
        assert self.failedUpdateJsonLogFileTags.targetTag == "critical"
        assert self.failedUpdateJsonLogFileTags.targetId == 42
        assert self.failedUpdateJsonLogFileTags.eventType == "jsonLogFileTagsError"
        assert self.failedUpdateJsonLogFileTags.event == "failed update json log file tags"
        assert self.failedUpdateJsonLogFileTags.eventCode == 500
        assert self.failedUpdateJsonLogFileTags.classType == "FailedUpdateJsonLogFileTags"
        assert self.failedUpdateJsonLogFileTags.className == "FailedUpdateJsonLogFileTags"
        assert self.failedUpdateJsonLogFileTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonLogFileTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileTagsError"
        assert defaultErr.event == "failed update json log file tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonLogFileTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonLogFileTags):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(JsonLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonLogFileTags.to_dict()
        createdError = FailedUpdateJsonLogFileTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonLogFileTags)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFileTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonLogFileTags.to_json()
        createdError = FailedUpdateJsonLogFileTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonLogFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFileTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonLogFileTags.to_bytes()
        createdError = FailedUpdateJsonLogFileTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonLogFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFileTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateJsonLogFileTags.set_target_from_file, self.failedUpdateJsonLogFileTags.set_target_from_instance):
            self.failedUpdateJsonLogFileTags.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFileTags.targetId == 55
            assert self.failedUpdateJsonLogFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFileTags.targetClassName == "CustomFile"
            assert self.failedUpdateJsonLogFileTags.targetClassId == 12
            assert self.failedUpdateJsonLogFileTags.targetClassCode == 0x120
            assert self.failedUpdateJsonLogFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFileTags.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonLogFileTags.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonLogFileTags.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonLogFileTags.targetId == 55
            assert self.failedUpdateJsonLogFileTags.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonLogFileTags.lock()
        assert self.failedUpdateJsonLogFileTags.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonLogFileTags.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonLogFileTags.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonLogFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonLogFileTags.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.failedUpdateJsonLogFileTags.targetFilePath == "data/updated.log"
        assert self.failedUpdateJsonLogFileTags.targetFileName == "updated.log"
        assert self.failedUpdateJsonLogFileTags.targetFileSize == 88
        assert self.failedUpdateJsonLogFileTags.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonLogFileTags.targetId == 43
        assert self.failedUpdateJsonLogFileTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonLogFileTags(
            targetTag="_identity",
            tagAction="update_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed update json log file tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTags_identity",
            description="instance of failed update json log file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json log file tags error_identity",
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
                FailedUpdateJsonLogFileTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonLogFileTags.__init_from_json__(instance.to_json()),
                FailedUpdateJsonLogFileTags.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateJsonLogFileTags, FileEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, FileError)
        assert isinstance(self.failedUpdateJsonLogFileTags, FileTagsError)
        assert isinstance(self.failedUpdateJsonLogFileTags, FailedUpdateFileTags)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonFileError)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonFileTagsError)
        assert isinstance(self.failedUpdateJsonLogFileTags, FailedUpdateJsonFileTags)
        assert isinstance(self.failedUpdateJsonLogFileTags, LogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, LogFileError)
        assert isinstance(self.failedUpdateJsonLogFileTags, LogFileTagsError)
        assert isinstance(self.failedUpdateJsonLogFileTags, FailedUpdateLogFileTags)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonLogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonLogFileError)
        assert isinstance(self.failedUpdateJsonLogFileTags, JsonLogFileTagsError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonLogFileTags.set_target_from_file, self.failedUpdateJsonLogFileTags.set_target_from_instance):
            self.failedUpdateJsonLogFileTags.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFileTags.targetJsonIsValid == True
            assert self.failedUpdateJsonLogFileTags.targetJsonRootType == "lines"
            assert self.failedUpdateJsonLogFileTags.targetJsonLength == 2

            checksum = self.failedUpdateJsonLogFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonLogFileTags.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonLogFileTags()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonLogFileTags, attrName, newValue)
            assert getattr(self.failedUpdateJsonLogFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonLogFileTags, attrName, badValue)

            assert getattr(self.failedUpdateJsonLogFileTags, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonLogFileTags, attrName)
            assert getattr(self.failedUpdateJsonLogFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonLogFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonLogFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonLogFileTags.check_attributes_conformity() == False
            assert self.failedUpdateJsonLogFileTags.to_dict() == {}
            assert str(self.failedUpdateJsonLogFileTags) == "class not conform"

            setattr(self.failedUpdateJsonLogFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonLogFileTags.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonLogFileTags.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonLogFileTags.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonLogFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonLogFileTags
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonLogFileTags.set_target_from_file, self.failedUpdateJsonLogFileTags.set_target_from_instance):
            self.failedUpdateJsonLogFileTags.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFileTags.targetLogIsValid == True
            assert self.failedUpdateJsonLogFileTags.targetLogEntryCount == 2
            assert self.failedUpdateJsonLogFileTags.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateJsonLogFileTags.targetLogIsValid == False
            assert self.failedUpdateJsonLogFileTags.targetLogEntryCount == 2
            assert self.failedUpdateJsonLogFileTags.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateJsonLogFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonLogFileTags.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateJsonLogFileTags()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileTags(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonLogFileTags, attrName, newValue)
            assert getattr(self.failedUpdateJsonLogFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonLogFileTags, attrName, badValue)

            assert getattr(self.failedUpdateJsonLogFileTags, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonLogFileTags, attrName)
            assert getattr(self.failedUpdateJsonLogFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonLogFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonLogFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonLogFileTags.check_attributes_conformity() == False
            assert self.failedUpdateJsonLogFileTags.to_dict() == {}
            assert str(self.failedUpdateJsonLogFileTags) == "class not conform"

            setattr(self.failedUpdateJsonLogFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonLogFileTags.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateJsonLogFileTags.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateJsonLogFileTags.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateJsonLogFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonLogFileTags
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateJsonLogFileTags.to_dict()
        checksum = self.failedUpdateJsonLogFileTags.checksum

        assert self.failedUpdateJsonLogFileTags.update("not_a_dict") == False
        assert self.failedUpdateJsonLogFileTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonLogFileTags.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonLogFileTags.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateJsonLogFileTags.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFileTags, "to_dict", return_value=False):
            assert self.failedUpdateJsonLogFileTags.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFileTags, "from_dict", return_value=False):
            assert self.failedUpdateJsonLogFileTags.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFileTags, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonLogFileTags.check_attributes_conformity() == False

        self.failedUpdateJsonLogFileTags.lock()
        assert self.failedUpdateJsonLogFileTags.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateJsonLogFileTags.from_dict(data) == False