"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.incompatibleLogFileComparison import *

class Test_incompatibleLogFileComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleLogFileComparison

            attribute:
                incompatibleLogFileComparison: class to test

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
        self.incompatibleLogFileComparison = IncompatibleLogFileComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="logFileComparisonError",
            event="incompatible log file comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleLogFileComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleLogFileComparison",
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
        assert isinstance(self.incompatibleLogFileComparison, IncompatibleLogFileComparison)
        assert isinstance(self.incompatibleLogFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleLogFileComparison, ClassComparisonError)
        assert isinstance(self.incompatibleLogFileComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleLogFileComparison, ClassError)
        assert isinstance(self.incompatibleLogFileComparison, LogFileError)
        assert isinstance(self.incompatibleLogFileComparison, LogFileEvent)
        assert isinstance(self.incompatibleLogFileComparison, ClassEvent)
        assert isinstance(self.incompatibleLogFileComparison, Error)
        assert isinstance(self.incompatibleLogFileComparison, Event)
        assert isinstance(self.incompatibleLogFileComparison, MainClass)
        assert isinstance(self.incompatibleLogFileComparison, Exception)

        assert self.incompatibleLogFileComparison.id == 1
        assert self.incompatibleLogFileComparison.comparedId == 99
        assert self.incompatibleLogFileComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleLogFileComparison.targetId == 42
        assert self.incompatibleLogFileComparison.eventType == "logFileComparisonError"
        assert self.incompatibleLogFileComparison.event == "incompatible log file comparison"
        assert self.incompatibleLogFileComparison.eventCode == 422
        assert self.incompatibleLogFileComparison.classType == "IncompatibleLogFileComparison"
        assert self.incompatibleLogFileComparison.className == "IncompatibleLogFileComparison"
        assert self.incompatibleLogFileComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleLogFileComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileComparisonError"
        assert defaultErr.event == "incompatible log file comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleLogFileComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleLogFileComparison):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleLogFileComparison.to_dict()
        createdError = IncompatibleLogFileComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleLogFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "logFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleLogFileComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleLogFileComparison.to_json()
        createdError = IncompatibleLogFileComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleLogFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "logFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleLogFileComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleLogFileComparison.to_bytes()
        createdError = IncompatibleLogFileComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleLogFileComparison)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "logFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleLogFileComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.incompatibleLogFileComparison.set_target_from_file, self.incompatibleLogFileComparison.set_target_from_instance):
            self.incompatibleLogFileComparison.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.incompatibleLogFileComparison.targetId == 55
            assert self.incompatibleLogFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleLogFileComparison.targetClassName == "CustomFile"
            assert self.incompatibleLogFileComparison.targetClassId == 12
            assert self.incompatibleLogFileComparison.targetClassCode == 0x120
            assert self.incompatibleLogFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleLogFileComparison.targetFileName == sourceFile.fileName
            assert self.incompatibleLogFileComparison.targetFileSize == sourceFile.fileSize
            assert self.incompatibleLogFileComparison.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.incompatibleLogFileComparison.targetId == 55
            assert self.incompatibleLogFileComparison.targetFileSize == sourceFile.fileSize

        self.incompatibleLogFileComparison.lock()
        assert self.incompatibleLogFileComparison.set_target_from_file(sourceFile) == False
        assert self.incompatibleLogFileComparison.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.incompatibleLogFileComparison.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = IncompatibleLogFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.incompatibleLogFileComparison.update({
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
        assert self.incompatibleLogFileComparison.targetFilePath == "data/updated.log"
        assert self.incompatibleLogFileComparison.targetFileName == "updated.log"
        assert self.incompatibleLogFileComparison.targetFileSize == 88
        assert self.incompatibleLogFileComparison.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.incompatibleLogFileComparison.targetId == 43
        assert self.incompatibleLogFileComparison.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleLogFileComparison(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="incompatible log file comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFileComparison_identity",
            description="instance of incompatible log file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFileComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible log file comparison error_identity",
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
                IncompatibleLogFileComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleLogFileComparison.__init_from_json__(instance.to_json()),
                IncompatibleLogFileComparison.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.incompatibleLogFileComparison, FileEvent)
        assert isinstance(self.incompatibleLogFileComparison, FileError)
        assert isinstance(self.incompatibleLogFileComparison, FileComparisonError)
        assert isinstance(self.incompatibleLogFileComparison, IncompatibleFileComparison)
        assert isinstance(self.incompatibleLogFileComparison, LogFileEvent)
        assert isinstance(self.incompatibleLogFileComparison, LogFileError)
        assert isinstance(self.incompatibleLogFileComparison, LogFileComparisonError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.incompatibleLogFileComparison.set_target_from_file, self.incompatibleLogFileComparison.set_target_from_instance):
            self.incompatibleLogFileComparison.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.incompatibleLogFileComparison.targetClassUuid == sourceFile.uuid
            assert self.incompatibleLogFileComparison.targetFilePath == sourceFile.filePath
            assert self.incompatibleLogFileComparison.targetLogIsValid == True
            assert self.incompatibleLogFileComparison.targetLogEntryCount == 2
            assert self.incompatibleLogFileComparison.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.incompatibleLogFileComparison.targetLogIsValid == False
            assert self.incompatibleLogFileComparison.targetLogEntryCount == 2
            assert self.incompatibleLogFileComparison.targetLogDamagedLineCount == 1

            checksum = self.incompatibleLogFileComparison.checksum
            assert setTarget(basicFile) == False
            assert self.incompatibleLogFileComparison.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = IncompatibleLogFileComparison()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleLogFileComparison(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.incompatibleLogFileComparison, attrName, newValue)
            assert getattr(self.incompatibleLogFileComparison, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleLogFileComparison, attrName, badValue)

            assert getattr(self.incompatibleLogFileComparison, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.incompatibleLogFileComparison, attrName)
            assert getattr(self.incompatibleLogFileComparison, f"check_{attrName}_conformity")() == True

            setattr(self.incompatibleLogFileComparison, f"_{attrName}", badValue)
            assert getattr(self.incompatibleLogFileComparison, f"check_{attrName}_conformity")() == False
            assert self.incompatibleLogFileComparison.check_attributes_conformity() == False
            assert self.incompatibleLogFileComparison.to_dict() == {}
            assert str(self.incompatibleLogFileComparison) == "class not conform"

            setattr(self.incompatibleLogFileComparison, f"_{attrName}", goodValue)
            assert self.incompatibleLogFileComparison.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.incompatibleLogFileComparison.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.incompatibleLogFileComparison.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = IncompatibleLogFileComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.incompatibleLogFileComparison
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.incompatibleLogFileComparison.to_dict()
        checksum = self.incompatibleLogFileComparison.checksum

        assert self.incompatibleLogFileComparison.update("not_a_dict") == False
        assert self.incompatibleLogFileComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleLogFileComparison.from_dict("not_a_dict") == False
        assert self.incompatibleLogFileComparison.from_dict({"targetLogIsValid": False}) == False
        assert self.incompatibleLogFileComparison.checksum == checksum

        with mock.patch.object(IncompatibleFileComparison, "to_dict", return_value=False):
            assert self.incompatibleLogFileComparison.to_dict() == {}
        with mock.patch.object(IncompatibleFileComparison, "from_dict", return_value=False):
            assert self.incompatibleLogFileComparison.from_dict(data) == False
        with mock.patch.object(IncompatibleFileComparison, "check_attributes_conformity", return_value=False):
            assert self.incompatibleLogFileComparison.check_attributes_conformity() == False

        self.incompatibleLogFileComparison.lock()
        assert self.incompatibleLogFileComparison.update({"targetLogIsValid": False}) == False
        assert self.incompatibleLogFileComparison.from_dict(data) == False