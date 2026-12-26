"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileValidity import *

class Test_failedCheckJsonLogFileValidity_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileValidity

            attribute:
                failedCheckJsonLogFileValidity: class to test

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
        self.failedCheckJsonLogFileValidity = FailedCheckJsonLogFileValidity(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            eventType="jsonLogFileInformationError",
            event="failed check json log file validity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonLogFileValidity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonLogFileValidity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileSymlinkTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonLogFileValidity, FailedCheckJsonLogFileValidity)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileInformationError)
        assert isinstance(self.failedCheckJsonLogFileValidity, FileAccessError)
        assert isinstance(self.failedCheckJsonLogFileValidity, ClassAccessError)
        assert isinstance(self.failedCheckJsonLogFileValidity, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, ClassError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, ClassEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, Error)
        assert isinstance(self.failedCheckJsonLogFileValidity, Event)
        assert isinstance(self.failedCheckJsonLogFileValidity, MainClass)
        assert isinstance(self.failedCheckJsonLogFileValidity, Exception)

        assert self.failedCheckJsonLogFileValidity.id == 1
        assert self.failedCheckJsonLogFileValidity.accessorName == "testAccessor"
        assert self.failedCheckJsonLogFileValidity.accessType == "check"
        assert self.failedCheckJsonLogFileValidity.targetId == 42
        assert self.failedCheckJsonLogFileValidity.eventType == "jsonLogFileInformationError"
        assert self.failedCheckJsonLogFileValidity.event == "failed check json log file validity"
        assert self.failedCheckJsonLogFileValidity.eventCode == 500
        assert self.failedCheckJsonLogFileValidity.classType == "FailedCheckJsonLogFileValidity"
        assert self.failedCheckJsonLogFileValidity.className == "FailedCheckJsonLogFileValidity"
        assert self.failedCheckJsonLogFileValidity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonLogFileValidity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileInformationError"
        assert defaultErr.event == "failed check json log file validity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonLogFileValidity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonLogFileValidity):
            raise defaultErr
        with self.assertRaises(JsonLogFileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedCheckJsonLogFileValidity(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonLogFileValidity.to_dict()
        createdError = FailedCheckJsonLogFileValidity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonLogFileValidity)
        assert isinstance(createdError, JsonLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonLogFileValidity.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonLogFileValidity.to_json()
        createdError = FailedCheckJsonLogFileValidity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonLogFileValidity)
        assert isinstance(createdError, JsonLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonLogFileValidity.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonLogFileValidity.to_bytes()
        createdError = FailedCheckJsonLogFileValidity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonLogFileValidity)
        assert isinstance(createdError, JsonLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonLogFileValidity.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonLogFileValidity.set_target_from_file, self.failedCheckJsonLogFileValidity.set_target_from_instance):
            self.failedCheckJsonLogFileValidity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonLogFileValidity.targetId == 55
            assert self.failedCheckJsonLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonLogFileValidity.targetClassName == "CustomFile"
            assert self.failedCheckJsonLogFileValidity.targetClassId == 12
            assert self.failedCheckJsonLogFileValidity.targetClassCode == 0x120
            assert self.failedCheckJsonLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonLogFileValidity.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonLogFileValidity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonLogFileValidity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonLogFileValidity.targetId == 55
            assert self.failedCheckJsonLogFileValidity.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonLogFileValidity.lock()
        assert self.failedCheckJsonLogFileValidity.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonLogFileValidity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonLogFileValidity.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonLogFileValidity.update({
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
        assert self.failedCheckJsonLogFileValidity.targetFilePath == "data/updated.log"
        assert self.failedCheckJsonLogFileValidity.targetFileName == "updated.log"
        assert self.failedCheckJsonLogFileValidity.targetFileSize == 88
        assert self.failedCheckJsonLogFileValidity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonLogFileValidity.targetId == 43
        assert self.failedCheckJsonLogFileValidity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonLogFileValidity(
            accessorName="_identity",
            accessType="check_identity",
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
            eventType="fileInformationError_identity",
            event="failed check json log file validity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check json log file validity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json log file validity error_identity",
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
                FailedCheckJsonLogFileValidity.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonLogFileValidity.__init_from_json__(instance.to_json()),
                FailedCheckJsonLogFileValidity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonLogFileValidity, FileEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, FileError)
        assert isinstance(self.failedCheckJsonLogFileValidity, FileAccessError)
        assert isinstance(self.failedCheckJsonLogFileValidity, FileInformationError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonFileEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonFileError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonFileInformationError)
        assert isinstance(self.failedCheckJsonLogFileValidity, FailedCheckJsonFileValidity)
        assert isinstance(self.failedCheckJsonLogFileValidity, LogFileEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, LogFileError)
        assert isinstance(self.failedCheckJsonLogFileValidity, LogFileAccessError)
        assert isinstance(self.failedCheckJsonLogFileValidity, LogFileInformationError)
        assert isinstance(self.failedCheckJsonLogFileValidity, FailedCheckLogFileValidity)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileEvent)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileAccessError)
        assert isinstance(self.failedCheckJsonLogFileValidity, JsonLogFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCheckJsonLogFileValidity.set_target_from_file, self.failedCheckJsonLogFileValidity.set_target_from_instance):
            self.failedCheckJsonLogFileValidity.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonLogFileValidity.targetJsonIsValid == True
            assert self.failedCheckJsonLogFileValidity.targetJsonRootType == "lines"
            assert self.failedCheckJsonLogFileValidity.targetJsonLength == 2

            checksum = self.failedCheckJsonLogFileValidity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonLogFileValidity.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonLogFileValidity()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonLogFileValidity, attrName, newValue)
            assert getattr(self.failedCheckJsonLogFileValidity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonLogFileValidity, attrName, badValue)

            assert getattr(self.failedCheckJsonLogFileValidity, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonLogFileValidity, attrName)
            assert getattr(self.failedCheckJsonLogFileValidity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonLogFileValidity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonLogFileValidity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonLogFileValidity.check_attributes_conformity() == False
            assert self.failedCheckJsonLogFileValidity.to_dict() == {}
            assert str(self.failedCheckJsonLogFileValidity) == "class not conform"

            setattr(self.failedCheckJsonLogFileValidity, f"_{attrName}", goodValue)
            assert self.failedCheckJsonLogFileValidity.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonLogFileValidity.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonLogFileValidity.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonLogFileValidity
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

        for setTarget in (self.failedCheckJsonLogFileValidity.set_target_from_file, self.failedCheckJsonLogFileValidity.set_target_from_instance):
            self.failedCheckJsonLogFileValidity.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonLogFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonLogFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonLogFileValidity.targetLogIsValid == True
            assert self.failedCheckJsonLogFileValidity.targetLogEntryCount == 2
            assert self.failedCheckJsonLogFileValidity.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckJsonLogFileValidity.targetLogIsValid == False
            assert self.failedCheckJsonLogFileValidity.targetLogEntryCount == 2
            assert self.failedCheckJsonLogFileValidity.targetLogDamagedLineCount == 1

            checksum = self.failedCheckJsonLogFileValidity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonLogFileValidity.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckJsonLogFileValidity()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckJsonLogFileValidity(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckJsonLogFileValidity, attrName, newValue)
            assert getattr(self.failedCheckJsonLogFileValidity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonLogFileValidity, attrName, badValue)

            assert getattr(self.failedCheckJsonLogFileValidity, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonLogFileValidity, attrName)
            assert getattr(self.failedCheckJsonLogFileValidity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonLogFileValidity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonLogFileValidity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonLogFileValidity.check_attributes_conformity() == False
            assert self.failedCheckJsonLogFileValidity.to_dict() == {}
            assert str(self.failedCheckJsonLogFileValidity) == "class not conform"

            setattr(self.failedCheckJsonLogFileValidity, f"_{attrName}", goodValue)
            assert self.failedCheckJsonLogFileValidity.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckJsonLogFileValidity.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckJsonLogFileValidity.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckJsonLogFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonLogFileValidity
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckJsonLogFileValidity.to_dict()
        checksum = self.failedCheckJsonLogFileValidity.checksum

        assert self.failedCheckJsonLogFileValidity.update("not_a_dict") == False
        assert self.failedCheckJsonLogFileValidity.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonLogFileValidity.from_dict("not_a_dict") == False
        assert self.failedCheckJsonLogFileValidity.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckJsonLogFileValidity.checksum == checksum

        with mock.patch.object(FailedCheckJsonFileValidity, "to_dict", return_value=False):
            assert self.failedCheckJsonLogFileValidity.to_dict() == {}
        with mock.patch.object(FailedCheckJsonFileValidity, "from_dict", return_value=False):
            assert self.failedCheckJsonLogFileValidity.from_dict(data) == False
        with mock.patch.object(FailedCheckJsonFileValidity, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonLogFileValidity.check_attributes_conformity() == False

        self.failedCheckJsonLogFileValidity.lock()
        assert self.failedCheckJsonLogFileValidity.update({"targetLogIsValid": False}) == False
        assert self.failedCheckJsonLogFileValidity.from_dict(data) == False