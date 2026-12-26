"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFile import *

class Test_invalidJsonLogFile_u(unittest.TestCase):
    """
        testing class of the InvalidJsonLogFile

            attribute:
                invalidJsonLogFile: class to test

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
        self.invalidJsonLogFile = InvalidJsonLogFile(
            id=1,
            accessorName="testInspector",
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
            eventType="jsonLogFileAccessError",
            event="invalid json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInspectFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidJsonLogFile, InvalidJsonLogFile)
        assert isinstance(self.invalidJsonLogFile, JsonLogFileAccessError)
        assert isinstance(self.invalidJsonLogFile, ClassAccessError)
        assert isinstance(self.invalidJsonLogFile, ClassAccessEvent)
        assert isinstance(self.invalidJsonLogFile, ClassError)
        assert isinstance(self.invalidJsonLogFile, JsonLogFileError)
        assert isinstance(self.invalidJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.invalidJsonLogFile, ClassEvent)
        assert isinstance(self.invalidJsonLogFile, Error)
        assert isinstance(self.invalidJsonLogFile, Event)
        assert isinstance(self.invalidJsonLogFile, MainClass)
        assert isinstance(self.invalidJsonLogFile, Exception)

        assert self.invalidJsonLogFile.id == 1
        assert self.invalidJsonLogFile.accessorName == "testInspector"
        assert self.invalidJsonLogFile.accessType == "check"
        assert self.invalidJsonLogFile.targetId == 42
        assert self.invalidJsonLogFile.eventType == "jsonLogFileAccessError"
        assert self.invalidJsonLogFile.event == "invalid json log file"
        assert self.invalidJsonLogFile.eventCode == 422
        assert self.invalidJsonLogFile.classType == "InvalidJsonLogFile"
        assert self.invalidJsonLogFile.className == "InvalidJsonLogFile"
        assert self.invalidJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileAccessError"
        assert defaultErr.event == "invalid json log file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonLogFile):
            raise defaultErr
        with self.assertRaises(JsonLogFileAccessError):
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
            InvalidJsonLogFile(accessorName=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFile(accessType=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonLogFile.to_dict()
        createdError = InvalidJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonLogFile)
        assert isinstance(createdError, JsonLogFileAccessError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFile.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidJsonLogFile.to_json()
        createdError = InvalidJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidJsonLogFile)
        assert isinstance(createdError, JsonLogFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFile.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidJsonLogFile.to_bytes()
        createdError = InvalidJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidJsonLogFile)
        assert isinstance(createdError, JsonLogFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidJsonLogFile.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidJsonLogFile.set_target_from_file, self.invalidJsonLogFile.set_target_from_instance):
            self.invalidJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFile.targetId == 55
            assert self.invalidJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFile.targetClassName == "CustomFile"
            assert self.invalidJsonLogFile.targetClassId == 12
            assert self.invalidJsonLogFile.targetClassCode == 0x120
            assert self.invalidJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFile.targetFileName == sourceFile.fileName
            assert self.invalidJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidJsonLogFile.targetId == 55
            assert self.invalidJsonLogFile.targetFileSize == sourceFile.fileSize

        self.invalidJsonLogFile.lock()
        assert self.invalidJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.invalidJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonLogFile.update({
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
        assert self.invalidJsonLogFile.targetFilePath == "data/updated.log"
        assert self.invalidJsonLogFile.targetFileName == "updated.log"
        assert self.invalidJsonLogFile.targetFileSize == 88
        assert self.invalidJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonLogFile.targetId == 43
        assert self.invalidJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonLogFile(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="fileAccessError_identity",
            event="failed inspect file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectFile_identity",
            description="instance of invalid json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid json log file error_identity",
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
                InvalidJsonLogFile.__init_from_dict__(instance.to_dict()),
                InvalidJsonLogFile.__init_from_json__(instance.to_json()),
                InvalidJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonLogFile, FileEvent)
        assert isinstance(self.invalidJsonLogFile, FileError)
        assert isinstance(self.invalidJsonLogFile, FileAccessError)
        assert isinstance(self.invalidJsonLogFile, JsonFileEvent)
        assert isinstance(self.invalidJsonLogFile, JsonFileError)
        assert isinstance(self.invalidJsonLogFile, JsonFileAccessError)
        assert isinstance(self.invalidJsonLogFile, InvalidJsonFile)
        assert isinstance(self.invalidJsonLogFile, LogFileEvent)
        assert isinstance(self.invalidJsonLogFile, LogFileError)
        assert isinstance(self.invalidJsonLogFile, LogFileAccessError)
        assert isinstance(self.invalidJsonLogFile, InvalidLogFile)
        assert isinstance(self.invalidJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.invalidJsonLogFile, JsonLogFileError)
        assert isinstance(self.invalidJsonLogFile, JsonLogFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.invalidJsonLogFile.set_target_from_file, self.invalidJsonLogFile.set_target_from_instance):
            self.invalidJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFile.targetJsonIsValid == True
            assert self.invalidJsonLogFile.targetJsonRootType == "lines"
            assert self.invalidJsonLogFile.targetJsonLength == 2

            checksum = self.invalidJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonLogFile, attrName, newValue)
            assert getattr(self.invalidJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonLogFile, attrName, badValue)

            assert getattr(self.invalidJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonLogFile, attrName)
            assert getattr(self.invalidJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonLogFile.check_attributes_conformity() == False
            assert self.invalidJsonLogFile.to_dict() == {}
            assert str(self.invalidJsonLogFile) == "class not conform"

            setattr(self.invalidJsonLogFile, f"_{attrName}", goodValue)
            assert self.invalidJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonLogFile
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

        for setTarget in (self.invalidJsonLogFile.set_target_from_file, self.invalidJsonLogFile.set_target_from_instance):
            self.invalidJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.invalidJsonLogFile.targetLogIsValid == True
            assert self.invalidJsonLogFile.targetLogEntryCount == 2
            assert self.invalidJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.invalidJsonLogFile.targetLogIsValid == False
            assert self.invalidJsonLogFile.targetLogEntryCount == 2
            assert self.invalidJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.invalidJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = InvalidJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            InvalidJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.invalidJsonLogFile, attrName, newValue)
            assert getattr(self.invalidJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonLogFile, attrName, badValue)

            assert getattr(self.invalidJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonLogFile, attrName)
            assert getattr(self.invalidJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonLogFile.check_attributes_conformity() == False
            assert self.invalidJsonLogFile.to_dict() == {}
            assert str(self.invalidJsonLogFile) == "class not conform"

            setattr(self.invalidJsonLogFile, f"_{attrName}", goodValue)
            assert self.invalidJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.invalidJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.invalidJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = InvalidJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.invalidJsonLogFile.to_dict()
        checksum = self.invalidJsonLogFile.checksum

        assert self.invalidJsonLogFile.update("not_a_dict") == False
        assert self.invalidJsonLogFile.update({"unknownKey": 1}) == False
        assert self.invalidJsonLogFile.from_dict("not_a_dict") == False
        assert self.invalidJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.invalidJsonLogFile.checksum == checksum

        with mock.patch.object(InvalidJsonFile, "to_dict", return_value=False):
            assert self.invalidJsonLogFile.to_dict() == {}
        with mock.patch.object(InvalidJsonFile, "from_dict", return_value=False):
            assert self.invalidJsonLogFile.from_dict(data) == False
        with mock.patch.object(InvalidJsonFile, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonLogFile.check_attributes_conformity() == False

        self.invalidJsonLogFile.lock()
        assert self.invalidJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.invalidJsonLogFile.from_dict(data) == False