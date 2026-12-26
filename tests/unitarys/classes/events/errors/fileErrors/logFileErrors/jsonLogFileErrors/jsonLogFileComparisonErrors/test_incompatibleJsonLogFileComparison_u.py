"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.incompatibleJsonLogFileComparison import *

class Test_incompatibleJsonLogFileComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleJsonLogFileComparison

            attribute:
                incompatibleJsonLogFileComparison: class to test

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
        self.incompatibleJsonLogFileComparison = IncompatibleJsonLogFileComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="jsonLogFileComparisonError",
            event="incompatible json log file comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleJsonLogFileComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleJsonLogFileComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["incompatibleFileComparisonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.incompatibleJsonLogFileComparison, IncompatibleJsonLogFileComparison)
        assert isinstance(self.incompatibleJsonLogFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleJsonLogFileComparison, ClassComparisonError)
        assert isinstance(self.incompatibleJsonLogFileComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, ClassError)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonLogFileError)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonLogFileEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, ClassEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, Error)
        assert isinstance(self.incompatibleJsonLogFileComparison, Event)
        assert isinstance(self.incompatibleJsonLogFileComparison, MainClass)
        assert isinstance(self.incompatibleJsonLogFileComparison, Exception)

        assert self.incompatibleJsonLogFileComparison.id == 1
        assert self.incompatibleJsonLogFileComparison.comparedId == 99
        assert self.incompatibleJsonLogFileComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleJsonLogFileComparison.targetId == 42
        assert self.incompatibleJsonLogFileComparison.eventType == "jsonLogFileComparisonError"
        assert self.incompatibleJsonLogFileComparison.event == "incompatible json log file comparison"
        assert self.incompatibleJsonLogFileComparison.eventCode == 422
        assert self.incompatibleJsonLogFileComparison.classType == "IncompatibleJsonLogFileComparison"
        assert self.incompatibleJsonLogFileComparison.className == "IncompatibleJsonLogFileComparison"
        assert self.incompatibleJsonLogFileComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleJsonLogFileComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileComparisonError"
        assert defaultErr.event == "incompatible json log file comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleJsonLogFileComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleJsonLogFileComparison):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            IncompatibleJsonLogFileComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleJsonLogFileComparison.to_dict()
        createdError = IncompatibleJsonLogFileComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleJsonLogFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "jsonLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleJsonLogFileComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleJsonLogFileComparison.to_json()
        createdError = IncompatibleJsonLogFileComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleJsonLogFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleJsonLogFileComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleJsonLogFileComparison.to_bytes()
        createdError = IncompatibleJsonLogFileComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleJsonLogFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "jsonLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleJsonLogFileComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.incompatibleJsonLogFileComparison.set_target_from_file, self.incompatibleJsonLogFileComparison.set_target_from_instance):
            self.incompatibleJsonLogFileComparison.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.incompatibleJsonLogFileComparison.targetId == 55
            assert self.incompatibleJsonLogFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleJsonLogFileComparison.targetClassName == "CustomFile"
            assert self.incompatibleJsonLogFileComparison.targetClassId == 12
            assert self.incompatibleJsonLogFileComparison.targetClassCode == 0x120
            assert self.incompatibleJsonLogFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleJsonLogFileComparison.targetFileName == sourceFile.fileName
            assert self.incompatibleJsonLogFileComparison.targetFileSize == sourceFile.fileSize
            assert self.incompatibleJsonLogFileComparison.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.incompatibleJsonLogFileComparison.targetId == 55
            assert self.incompatibleJsonLogFileComparison.targetFileSize == sourceFile.fileSize

        self.incompatibleJsonLogFileComparison.lock()
        assert self.incompatibleJsonLogFileComparison.set_target_from_file(sourceFile) == False
        assert self.incompatibleJsonLogFileComparison.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.incompatibleJsonLogFileComparison.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = IncompatibleJsonLogFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.incompatibleJsonLogFileComparison.update({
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
        assert self.incompatibleJsonLogFileComparison.targetFilePath == "data/updated.log"
        assert self.incompatibleJsonLogFileComparison.targetFileName == "updated.log"
        assert self.incompatibleJsonLogFileComparison.targetFileSize == 88
        assert self.incompatibleJsonLogFileComparison.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.incompatibleJsonLogFileComparison.targetId == 43
        assert self.incompatibleJsonLogFileComparison.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleJsonLogFileComparison(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="incompatible json log file comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFileComparison_identity",
            description="instance of incompatible json log file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFileComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible json log file comparison error_identity",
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
                IncompatibleJsonLogFileComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleJsonLogFileComparison.__init_from_json__(instance.to_json()),
                IncompatibleJsonLogFileComparison.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.incompatibleJsonLogFileComparison, FileEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, FileError)
        assert isinstance(self.incompatibleJsonLogFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleJsonLogFileComparison, IncompatibleFileComparison)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonFileEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonFileError)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonFileComparisonError)
        assert isinstance(self.incompatibleJsonLogFileComparison, IncompatibleJsonFileComparison)
        assert isinstance(self.incompatibleJsonLogFileComparison, LogFileEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, LogFileError)
        assert isinstance(self.incompatibleJsonLogFileComparison, LogFileComparisonError)
        assert isinstance(self.incompatibleJsonLogFileComparison, IncompatibleLogFileComparison)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonLogFileEvent)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonLogFileError)
        assert isinstance(self.incompatibleJsonLogFileComparison, JsonLogFileComparisonError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.incompatibleJsonLogFileComparison.set_target_from_file, self.incompatibleJsonLogFileComparison.set_target_from_instance):
            self.incompatibleJsonLogFileComparison.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.incompatibleJsonLogFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleJsonLogFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleJsonLogFileComparison.targetJsonIsValid == True
            assert self.incompatibleJsonLogFileComparison.targetJsonRootType == "lines"
            assert self.incompatibleJsonLogFileComparison.targetJsonLength == 2

            checksum = self.incompatibleJsonLogFileComparison.checksum
            assert setTarget(basicFile) == False
            assert self.incompatibleJsonLogFileComparison.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = IncompatibleJsonLogFileComparison()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.incompatibleJsonLogFileComparison, attrName, newValue)
            assert getattr(self.incompatibleJsonLogFileComparison, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleJsonLogFileComparison, attrName, badValue)

            assert getattr(self.incompatibleJsonLogFileComparison, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.incompatibleJsonLogFileComparison, attrName)
            assert getattr(self.incompatibleJsonLogFileComparison, f"check_{attrName}_conformity")() == True

            setattr(self.incompatibleJsonLogFileComparison, f"_{attrName}", badValue)
            assert getattr(self.incompatibleJsonLogFileComparison, f"check_{attrName}_conformity")() == False
            assert self.incompatibleJsonLogFileComparison.check_attributes_conformity() == False
            assert self.incompatibleJsonLogFileComparison.to_dict() == {}
            assert str(self.incompatibleJsonLogFileComparison) == "class not conform"

            setattr(self.incompatibleJsonLogFileComparison, f"_{attrName}", goodValue)
            assert self.incompatibleJsonLogFileComparison.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.incompatibleJsonLogFileComparison.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.incompatibleJsonLogFileComparison.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = IncompatibleJsonLogFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.incompatibleJsonLogFileComparison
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

        for setTarget in (self.incompatibleJsonLogFileComparison.set_target_from_file, self.incompatibleJsonLogFileComparison.set_target_from_instance):
            self.incompatibleJsonLogFileComparison.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.incompatibleJsonLogFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleJsonLogFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleJsonLogFileComparison.targetLogIsValid == True
            assert self.incompatibleJsonLogFileComparison.targetLogEntryCount == 2
            assert self.incompatibleJsonLogFileComparison.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.incompatibleJsonLogFileComparison.targetLogIsValid == False
            assert self.incompatibleJsonLogFileComparison.targetLogEntryCount == 2
            assert self.incompatibleJsonLogFileComparison.targetLogDamagedLineCount == 1

            checksum = self.incompatibleJsonLogFileComparison.checksum
            assert setTarget(basicFile) == False
            assert self.incompatibleJsonLogFileComparison.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = IncompatibleJsonLogFileComparison()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleJsonLogFileComparison(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.incompatibleJsonLogFileComparison, attrName, newValue)
            assert getattr(self.incompatibleJsonLogFileComparison, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleJsonLogFileComparison, attrName, badValue)

            assert getattr(self.incompatibleJsonLogFileComparison, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.incompatibleJsonLogFileComparison, attrName)
            assert getattr(self.incompatibleJsonLogFileComparison, f"check_{attrName}_conformity")() == True

            setattr(self.incompatibleJsonLogFileComparison, f"_{attrName}", badValue)
            assert getattr(self.incompatibleJsonLogFileComparison, f"check_{attrName}_conformity")() == False
            assert self.incompatibleJsonLogFileComparison.check_attributes_conformity() == False
            assert self.incompatibleJsonLogFileComparison.to_dict() == {}
            assert str(self.incompatibleJsonLogFileComparison) == "class not conform"

            setattr(self.incompatibleJsonLogFileComparison, f"_{attrName}", goodValue)
            assert self.incompatibleJsonLogFileComparison.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.incompatibleJsonLogFileComparison.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.incompatibleJsonLogFileComparison.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = IncompatibleJsonLogFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.incompatibleJsonLogFileComparison
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.incompatibleJsonLogFileComparison.to_dict()
        checksum = self.incompatibleJsonLogFileComparison.checksum

        assert self.incompatibleJsonLogFileComparison.update("not_a_dict") == False
        assert self.incompatibleJsonLogFileComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleJsonLogFileComparison.from_dict("not_a_dict") == False
        assert self.incompatibleJsonLogFileComparison.from_dict({"targetLogIsValid": False}) == False
        assert self.incompatibleJsonLogFileComparison.checksum == checksum

        with mock.patch.object(IncompatibleJsonFileComparison, "to_dict", return_value=False):
            assert self.incompatibleJsonLogFileComparison.to_dict() == {}
        with mock.patch.object(IncompatibleJsonFileComparison, "from_dict", return_value=False):
            assert self.incompatibleJsonLogFileComparison.from_dict(data) == False
        with mock.patch.object(IncompatibleJsonFileComparison, "check_attributes_conformity", return_value=False):
            assert self.incompatibleJsonLogFileComparison.check_attributes_conformity() == False

        self.incompatibleJsonLogFileComparison.lock()
        assert self.incompatibleJsonLogFileComparison.update({"targetLogIsValid": False}) == False
        assert self.incompatibleJsonLogFileComparison.from_dict(data) == False