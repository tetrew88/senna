"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedRemoveJsonLogFileTag import *

class Test_failedRemoveJsonLogFileTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveJsonLogFileTag

            attribute:
                failedRemoveJsonLogFileTag: class to test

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
        self.failedRemoveJsonLogFileTag = FailedRemoveJsonLogFileTag(
            id=1,
            tagAction="remove",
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
            event="failed remove json log file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRemoveJsonLogFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRemoveJsonLogFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRemoveFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRemoveJsonLogFileTag, FailedRemoveJsonLogFileTag)
        assert isinstance(self.failedRemoveJsonLogFileTag, FileTagsError)
        assert isinstance(self.failedRemoveJsonLogFileTag, ClassTagsError)
        assert isinstance(self.failedRemoveJsonLogFileTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, ClassError)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonLogFileError)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonLogFileEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, ClassEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, Error)
        assert isinstance(self.failedRemoveJsonLogFileTag, Event)
        assert isinstance(self.failedRemoveJsonLogFileTag, MainClass)
        assert isinstance(self.failedRemoveJsonLogFileTag, Exception)

        assert self.failedRemoveJsonLogFileTag.id == 1
        assert self.failedRemoveJsonLogFileTag.tagAction == "remove"
        assert self.failedRemoveJsonLogFileTag.targetTag == "critical"
        assert self.failedRemoveJsonLogFileTag.targetId == 42
        assert self.failedRemoveJsonLogFileTag.eventType == "jsonLogFileTagsError"
        assert self.failedRemoveJsonLogFileTag.event == "failed remove json log file tag"
        assert self.failedRemoveJsonLogFileTag.eventCode == 500
        assert self.failedRemoveJsonLogFileTag.classType == "FailedRemoveJsonLogFileTag"
        assert self.failedRemoveJsonLogFileTag.className == "FailedRemoveJsonLogFileTag"
        assert self.failedRemoveJsonLogFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRemoveJsonLogFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "remove"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileTagsError"
        assert defaultErr.event == "failed remove json log file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRemoveJsonLogFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRemoveJsonLogFileTag):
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
            FailedRemoveJsonLogFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRemoveJsonLogFileTag.to_dict()
        createdError = FailedRemoveJsonLogFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRemoveJsonLogFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveJsonLogFileTag.__init_from_dict__({"tagAction": "remove"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRemoveJsonLogFileTag.to_json()
        createdError = FailedRemoveJsonLogFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRemoveJsonLogFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveJsonLogFileTag.__init_from_json__(json.dumps({"tagAction": "remove"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRemoveJsonLogFileTag.to_bytes()
        createdError = FailedRemoveJsonLogFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRemoveJsonLogFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "jsonLogFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveJsonLogFileTag.__init_from_bytes__(json.dumps({"tagAction": "remove"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRemoveJsonLogFileTag.set_target_from_file, self.failedRemoveJsonLogFileTag.set_target_from_instance):
            self.failedRemoveJsonLogFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveJsonLogFileTag.targetId == 55
            assert self.failedRemoveJsonLogFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveJsonLogFileTag.targetClassName == "CustomFile"
            assert self.failedRemoveJsonLogFileTag.targetClassId == 12
            assert self.failedRemoveJsonLogFileTag.targetClassCode == 0x120
            assert self.failedRemoveJsonLogFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveJsonLogFileTag.targetFileName == sourceFile.fileName
            assert self.failedRemoveJsonLogFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedRemoveJsonLogFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRemoveJsonLogFileTag.targetId == 55
            assert self.failedRemoveJsonLogFileTag.targetFileSize == sourceFile.fileSize

        self.failedRemoveJsonLogFileTag.lock()
        assert self.failedRemoveJsonLogFileTag.set_target_from_file(sourceFile) == False
        assert self.failedRemoveJsonLogFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRemoveJsonLogFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRemoveJsonLogFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRemoveJsonLogFileTag.update({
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
        assert self.failedRemoveJsonLogFileTag.targetFilePath == "data/updated.log"
        assert self.failedRemoveJsonLogFileTag.targetFileName == "updated.log"
        assert self.failedRemoveJsonLogFileTag.targetFileSize == 88
        assert self.failedRemoveJsonLogFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRemoveJsonLogFileTag.targetId == 43
        assert self.failedRemoveJsonLogFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRemoveJsonLogFileTag(
            targetTag="_identity",
            tagAction="remove_identity",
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
            event="failed remove json log file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRemoveFileTag_identity",
            description="instance of failed remove json log file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRemoveFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed remove json log file tag error_identity",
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
                FailedRemoveJsonLogFileTag.__init_from_dict__(instance.to_dict()),
                FailedRemoveJsonLogFileTag.__init_from_json__(instance.to_json()),
                FailedRemoveJsonLogFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRemoveJsonLogFileTag, FileEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, FileError)
        assert isinstance(self.failedRemoveJsonLogFileTag, FileTagsError)
        assert isinstance(self.failedRemoveJsonLogFileTag, FailedRemoveFileTag)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonFileEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonFileError)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonFileTagsError)
        assert isinstance(self.failedRemoveJsonLogFileTag, FailedRemoveJsonFileTag)
        assert isinstance(self.failedRemoveJsonLogFileTag, LogFileEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, LogFileError)
        assert isinstance(self.failedRemoveJsonLogFileTag, LogFileTagsError)
        assert isinstance(self.failedRemoveJsonLogFileTag, FailedRemoveLogFileTag)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonLogFileEvent)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonLogFileError)
        assert isinstance(self.failedRemoveJsonLogFileTag, JsonLogFileTagsError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedRemoveJsonLogFileTag.set_target_from_file, self.failedRemoveJsonLogFileTag.set_target_from_instance):
            self.failedRemoveJsonLogFileTag.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveJsonLogFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveJsonLogFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveJsonLogFileTag.targetJsonIsValid == True
            assert self.failedRemoveJsonLogFileTag.targetJsonRootType == "lines"
            assert self.failedRemoveJsonLogFileTag.targetJsonLength == 2

            checksum = self.failedRemoveJsonLogFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedRemoveJsonLogFileTag.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedRemoveJsonLogFileTag()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedRemoveJsonLogFileTag, attrName, newValue)
            assert getattr(self.failedRemoveJsonLogFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveJsonLogFileTag, attrName, badValue)

            assert getattr(self.failedRemoveJsonLogFileTag, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedRemoveJsonLogFileTag, attrName)
            assert getattr(self.failedRemoveJsonLogFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedRemoveJsonLogFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedRemoveJsonLogFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedRemoveJsonLogFileTag.check_attributes_conformity() == False
            assert self.failedRemoveJsonLogFileTag.to_dict() == {}
            assert str(self.failedRemoveJsonLogFileTag) == "class not conform"

            setattr(self.failedRemoveJsonLogFileTag, f"_{attrName}", goodValue)
            assert self.failedRemoveJsonLogFileTag.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedRemoveJsonLogFileTag.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedRemoveJsonLogFileTag.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedRemoveJsonLogFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRemoveJsonLogFileTag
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

        for setTarget in (self.failedRemoveJsonLogFileTag.set_target_from_file, self.failedRemoveJsonLogFileTag.set_target_from_instance):
            self.failedRemoveJsonLogFileTag.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveJsonLogFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveJsonLogFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveJsonLogFileTag.targetLogIsValid == True
            assert self.failedRemoveJsonLogFileTag.targetLogEntryCount == 2
            assert self.failedRemoveJsonLogFileTag.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedRemoveJsonLogFileTag.targetLogIsValid == False
            assert self.failedRemoveJsonLogFileTag.targetLogEntryCount == 2
            assert self.failedRemoveJsonLogFileTag.targetLogDamagedLineCount == 1

            checksum = self.failedRemoveJsonLogFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedRemoveJsonLogFileTag.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedRemoveJsonLogFileTag()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedRemoveJsonLogFileTag(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedRemoveJsonLogFileTag, attrName, newValue)
            assert getattr(self.failedRemoveJsonLogFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveJsonLogFileTag, attrName, badValue)

            assert getattr(self.failedRemoveJsonLogFileTag, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedRemoveJsonLogFileTag, attrName)
            assert getattr(self.failedRemoveJsonLogFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedRemoveJsonLogFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedRemoveJsonLogFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedRemoveJsonLogFileTag.check_attributes_conformity() == False
            assert self.failedRemoveJsonLogFileTag.to_dict() == {}
            assert str(self.failedRemoveJsonLogFileTag) == "class not conform"

            setattr(self.failedRemoveJsonLogFileTag, f"_{attrName}", goodValue)
            assert self.failedRemoveJsonLogFileTag.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedRemoveJsonLogFileTag.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedRemoveJsonLogFileTag.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedRemoveJsonLogFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRemoveJsonLogFileTag
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedRemoveJsonLogFileTag.to_dict()
        checksum = self.failedRemoveJsonLogFileTag.checksum

        assert self.failedRemoveJsonLogFileTag.update("not_a_dict") == False
        assert self.failedRemoveJsonLogFileTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveJsonLogFileTag.from_dict("not_a_dict") == False
        assert self.failedRemoveJsonLogFileTag.from_dict({"targetLogIsValid": False}) == False
        assert self.failedRemoveJsonLogFileTag.checksum == checksum

        with mock.patch.object(FailedRemoveJsonFileTag, "to_dict", return_value=False):
            assert self.failedRemoveJsonLogFileTag.to_dict() == {}
        with mock.patch.object(FailedRemoveJsonFileTag, "from_dict", return_value=False):
            assert self.failedRemoveJsonLogFileTag.from_dict(data) == False
        with mock.patch.object(FailedRemoveJsonFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedRemoveJsonLogFileTag.check_attributes_conformity() == False

        self.failedRemoveJsonLogFileTag.lock()
        assert self.failedRemoveJsonLogFileTag.update({"targetLogIsValid": False}) == False
        assert self.failedRemoveJsonLogFileTag.from_dict(data) == False