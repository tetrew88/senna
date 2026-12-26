"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileSourceName import *

class Test_failedUpdateJsonLogFileSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileSourceName

            attribute:
                failedUpdateJsonLogFileSourceName: class to test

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
        self.failedUpdateJsonLogFileSourceName = FailedUpdateJsonLogFileSourceName(
            id=1,
            metadataField="sourceName",
            modifiedKeys=["sourceName"],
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
            eventType="jsonLogFileMetadataError",
            event="failed update json log file source name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonLogFileSourceName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonLogFileSourceName",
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
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FailedUpdateJsonLogFileSourceName)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, ClassError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonLogFileError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonLogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, ClassEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, Error)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, Event)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, MainClass)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, Exception)

        assert self.failedUpdateJsonLogFileSourceName.id == 1
        assert self.failedUpdateJsonLogFileSourceName.metadataField == "sourceName"
        assert self.failedUpdateJsonLogFileSourceName.modifiedKeys == ["sourceName"]
        assert self.failedUpdateJsonLogFileSourceName.targetId == 42
        assert self.failedUpdateJsonLogFileSourceName.eventType == "jsonLogFileMetadataError"
        assert self.failedUpdateJsonLogFileSourceName.event == "failed update json log file source name"
        assert self.failedUpdateJsonLogFileSourceName.eventCode == 500
        assert self.failedUpdateJsonLogFileSourceName.classType == "FailedUpdateJsonLogFileSourceName"
        assert self.failedUpdateJsonLogFileSourceName.className == "FailedUpdateJsonLogFileSourceName"
        assert self.failedUpdateJsonLogFileSourceName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonLogFileSourceName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "sourceName"
        assert defaultErr.modifiedKeys == ["sourceName"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileMetadataError"
        assert defaultErr.event == "failed update json log file source name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonLogFileSourceName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonLogFileSourceName):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateJsonLogFileSourceName(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonLogFileSourceName.to_dict()
        createdError = FailedUpdateJsonLogFileSourceName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonLogFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "sourceName"
        assert createdError.modifiedKeys == ["sourceName"]
        assert createdError.eventType == "jsonLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFileSourceName.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonLogFileSourceName.to_json()
        createdError = FailedUpdateJsonLogFileSourceName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonLogFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "jsonLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFileSourceName.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonLogFileSourceName.to_bytes()
        createdError = FailedUpdateJsonLogFileSourceName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonLogFileSourceName)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "jsonLogFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonLogFileSourceName.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonLogFileSourceName.set_target_from_file, self.failedUpdateJsonLogFileSourceName.set_target_from_instance):
            self.failedUpdateJsonLogFileSourceName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFileSourceName.targetId == 55
            assert self.failedUpdateJsonLogFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFileSourceName.targetClassName == "CustomFile"
            assert self.failedUpdateJsonLogFileSourceName.targetClassId == 12
            assert self.failedUpdateJsonLogFileSourceName.targetClassCode == 0x120
            assert self.failedUpdateJsonLogFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFileSourceName.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonLogFileSourceName.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonLogFileSourceName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonLogFileSourceName.targetId == 55
            assert self.failedUpdateJsonLogFileSourceName.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonLogFileSourceName.lock()
        assert self.failedUpdateJsonLogFileSourceName.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonLogFileSourceName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonLogFileSourceName.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonLogFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonLogFileSourceName.update({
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
        assert self.failedUpdateJsonLogFileSourceName.targetFilePath == "data/updated.log"
        assert self.failedUpdateJsonLogFileSourceName.targetFileName == "updated.log"
        assert self.failedUpdateJsonLogFileSourceName.targetFileSize == 88
        assert self.failedUpdateJsonLogFileSourceName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonLogFileSourceName.targetId == 43
        assert self.failedUpdateJsonLogFileSourceName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonLogFileSourceName(
            metadataField="sourceName_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="failed update json log file source name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileSourceName_identity",
            description="instance of failed update json log file source name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileSourceName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json log file source name error_identity",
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
                FailedUpdateJsonLogFileSourceName.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonLogFileSourceName.__init_from_json__(instance.to_json()),
                FailedUpdateJsonLogFileSourceName.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FileEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FileError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FileMetadataError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FailedUpdateFileSourceName)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonFileError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonFileMetadataError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FailedUpdateJsonFileSourceName)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, LogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, LogFileError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, LogFileMetadataError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, FailedUpdateLogFileSourceName)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonLogFileEvent)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonLogFileError)
        assert isinstance(self.failedUpdateJsonLogFileSourceName, JsonLogFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonLogFileSourceName.set_target_from_file, self.failedUpdateJsonLogFileSourceName.set_target_from_instance):
            self.failedUpdateJsonLogFileSourceName.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFileSourceName.targetJsonIsValid == True
            assert self.failedUpdateJsonLogFileSourceName.targetJsonRootType == "lines"
            assert self.failedUpdateJsonLogFileSourceName.targetJsonLength == 2

            checksum = self.failedUpdateJsonLogFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonLogFileSourceName.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonLogFileSourceName()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonLogFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateJsonLogFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonLogFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateJsonLogFileSourceName, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonLogFileSourceName, attrName)
            assert getattr(self.failedUpdateJsonLogFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonLogFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonLogFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonLogFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateJsonLogFileSourceName.to_dict() == {}
            assert str(self.failedUpdateJsonLogFileSourceName) == "class not conform"

            setattr(self.failedUpdateJsonLogFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonLogFileSourceName.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonLogFileSourceName.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonLogFileSourceName.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonLogFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonLogFileSourceName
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

        for setTarget in (self.failedUpdateJsonLogFileSourceName.set_target_from_file, self.failedUpdateJsonLogFileSourceName.set_target_from_instance):
            self.failedUpdateJsonLogFileSourceName.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonLogFileSourceName.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonLogFileSourceName.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonLogFileSourceName.targetLogIsValid == True
            assert self.failedUpdateJsonLogFileSourceName.targetLogEntryCount == 2
            assert self.failedUpdateJsonLogFileSourceName.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUpdateJsonLogFileSourceName.targetLogIsValid == False
            assert self.failedUpdateJsonLogFileSourceName.targetLogEntryCount == 2
            assert self.failedUpdateJsonLogFileSourceName.targetLogDamagedLineCount == 1

            checksum = self.failedUpdateJsonLogFileSourceName.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonLogFileSourceName.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUpdateJsonLogFileSourceName()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateJsonLogFileSourceName(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonLogFileSourceName, attrName, newValue)
            assert getattr(self.failedUpdateJsonLogFileSourceName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonLogFileSourceName, attrName, badValue)

            assert getattr(self.failedUpdateJsonLogFileSourceName, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonLogFileSourceName, attrName)
            assert getattr(self.failedUpdateJsonLogFileSourceName, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonLogFileSourceName, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonLogFileSourceName, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonLogFileSourceName.check_attributes_conformity() == False
            assert self.failedUpdateJsonLogFileSourceName.to_dict() == {}
            assert str(self.failedUpdateJsonLogFileSourceName) == "class not conform"

            setattr(self.failedUpdateJsonLogFileSourceName, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonLogFileSourceName.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUpdateJsonLogFileSourceName.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUpdateJsonLogFileSourceName.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUpdateJsonLogFileSourceName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonLogFileSourceName
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUpdateJsonLogFileSourceName.to_dict()
        checksum = self.failedUpdateJsonLogFileSourceName.checksum

        assert self.failedUpdateJsonLogFileSourceName.update("not_a_dict") == False
        assert self.failedUpdateJsonLogFileSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonLogFileSourceName.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonLogFileSourceName.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUpdateJsonLogFileSourceName.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFileSourceName, "to_dict", return_value=False):
            assert self.failedUpdateJsonLogFileSourceName.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFileSourceName, "from_dict", return_value=False):
            assert self.failedUpdateJsonLogFileSourceName.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFileSourceName, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonLogFileSourceName.check_attributes_conformity() == False

        self.failedUpdateJsonLogFileSourceName.lock()
        assert self.failedUpdateJsonLogFileSourceName.update({"targetLogIsValid": False}) == False
        assert self.failedUpdateJsonLogFileSourceName.from_dict(data) == False