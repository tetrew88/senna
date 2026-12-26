"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileAccessError import *

class Test_jsonLogFileAccessError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileAccessError

            attribute:
                jsonLogFileAccessError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileAccessError = JsonLogFileAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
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
            event="json log file access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileAccessError, JsonLogFileAccessError)
        assert isinstance(self.jsonLogFileAccessError, ClassAccessError)
        assert isinstance(self.jsonLogFileAccessError, ClassAccessEvent)
        assert isinstance(self.jsonLogFileAccessError, ClassError)
        assert isinstance(self.jsonLogFileAccessError, JsonLogFileError)
        assert isinstance(self.jsonLogFileAccessError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAccessError, ClassEvent)
        assert isinstance(self.jsonLogFileAccessError, Error)
        assert isinstance(self.jsonLogFileAccessError, Event)
        assert isinstance(self.jsonLogFileAccessError, MainClass)
        assert isinstance(self.jsonLogFileAccessError, Exception)

        assert self.jsonLogFileAccessError.id == 1
        assert self.jsonLogFileAccessError.accessorName == "testAccessor"
        assert self.jsonLogFileAccessError.accessType == "inspect"
        assert self.jsonLogFileAccessError.targetId == 42
        assert self.jsonLogFileAccessError.eventType == "jsonLogFileAccessError"
        assert self.jsonLogFileAccessError.event == "json log file access error"
        assert self.jsonLogFileAccessError.eventCode == 403
        assert self.jsonLogFileAccessError.classType == "JsonLogFileAccessError"
        assert self.jsonLogFileAccessError.className == "JsonLogFileAccessError"
        assert self.jsonLogFileAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileAccessError"
        assert defaultErr.event == "json log file access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileAccessError"
        assert defaultErr.isConform == True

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
            JsonLogFileAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(accessType=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileAccessError.to_dict()
        createdError = JsonLogFileAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileAccessError)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "jsonLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileAccessError.to_json()
        createdError = JsonLogFileAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileAccessError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileAccessError.to_bytes()
        createdError = JsonLogFileAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileAccessError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileAccessError.set_target_from_file, self.jsonLogFileAccessError.set_target_from_instance):
            self.jsonLogFileAccessError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAccessError.targetId == 55
            assert self.jsonLogFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAccessError.targetClassName == "CustomFile"
            assert self.jsonLogFileAccessError.targetClassId == 12
            assert self.jsonLogFileAccessError.targetClassCode == 0x120
            assert self.jsonLogFileAccessError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAccessError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileAccessError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileAccessError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileAccessError.targetId == 55
            assert self.jsonLogFileAccessError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileAccessError.lock()
        assert self.jsonLogFileAccessError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileAccessError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileAccessError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileAccessError.update({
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
        assert self.jsonLogFileAccessError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileAccessError.targetFileName == "updated.log"
        assert self.jsonLogFileAccessError.targetFileSize == 88
        assert self.jsonLogFileAccessError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileAccessError.targetId == 43
        assert self.jsonLogFileAccessError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileAccessError, attrName, new=badValue):
                assert self.jsonLogFileAccessError.check_attributes_conformity() == False
                assert self.jsonLogFileAccessError.to_dict() == {}
                assert str(self.jsonLogFileAccessError) == "class not conform"

        with patch.object(ClassAccessError, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileAccessError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileAccessError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonLogFileAccessError.to_dict()
        checksum = self.jsonLogFileAccessError.checksum

        assert self.jsonLogFileAccessError.update(False) == False
        assert self.jsonLogFileAccessError.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileAccessError.from_dict(False) == False
        assert self.jsonLogFileAccessError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileAccessError, 'from_dict', return_value=False):
            assert self.jsonLogFileAccessError.from_dict(data) == False

        with patch.object(JsonFileAccessError, 'to_dict', return_value=False):
            assert self.jsonLogFileAccessError.to_dict() == {}

        assert self.jsonLogFileAccessError.checksum == checksum

        self.jsonLogFileAccessError.lock()
        checksum = self.jsonLogFileAccessError.checksum
        assert self.jsonLogFileAccessError.update({"targetFileSize": 999}) == False
        assert self.jsonLogFileAccessError.from_dict(data) == False
        assert self.jsonLogFileAccessError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileAccessError(
            accessorName="_identity",
            accessType="read_identity",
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
            event="json log file access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAccessError_identity",
            description="instance of json log file access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json log file access error of the core_identity",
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
                JsonLogFileAccessError.__init_from_dict__(instance.to_dict()),
                JsonLogFileAccessError.__init_from_json__(instance.to_json()),
                JsonLogFileAccessError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileAccessError, FileEvent)
        assert isinstance(self.jsonLogFileAccessError, FileError)
        assert isinstance(self.jsonLogFileAccessError, FileAccessError)
        assert isinstance(self.jsonLogFileAccessError, JsonFileEvent)
        assert isinstance(self.jsonLogFileAccessError, JsonFileError)
        assert isinstance(self.jsonLogFileAccessError, JsonFileAccessError)
        assert isinstance(self.jsonLogFileAccessError, LogFileEvent)
        assert isinstance(self.jsonLogFileAccessError, LogFileError)
        assert isinstance(self.jsonLogFileAccessError, LogFileAccessError)
        assert isinstance(self.jsonLogFileAccessError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileAccessError, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileAccessError.set_target_from_file, self.jsonLogFileAccessError.set_target_from_instance):
            self.jsonLogFileAccessError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAccessError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAccessError.targetJsonIsValid == True
            assert self.jsonLogFileAccessError.targetJsonRootType == "lines"
            assert self.jsonLogFileAccessError.targetJsonLength == 2

            checksum = self.jsonLogFileAccessError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAccessError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileAccessError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileAccessError, attrName, newValue)
            assert getattr(self.jsonLogFileAccessError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAccessError, attrName, badValue)

            assert getattr(self.jsonLogFileAccessError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAccessError, attrName)
            assert getattr(self.jsonLogFileAccessError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAccessError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAccessError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAccessError.check_attributes_conformity() == False
            assert self.jsonLogFileAccessError.to_dict() == {}
            assert str(self.jsonLogFileAccessError) == "class not conform"

            setattr(self.jsonLogFileAccessError, f"_{attrName}", goodValue)
            assert self.jsonLogFileAccessError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileAccessError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileAccessError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAccessError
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

        for setTarget in (self.jsonLogFileAccessError.set_target_from_file, self.jsonLogFileAccessError.set_target_from_instance):
            self.jsonLogFileAccessError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileAccessError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileAccessError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileAccessError.targetLogIsValid == True
            assert self.jsonLogFileAccessError.targetLogEntryCount == 2
            assert self.jsonLogFileAccessError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileAccessError.targetLogIsValid == False
            assert self.jsonLogFileAccessError.targetLogEntryCount == 2
            assert self.jsonLogFileAccessError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileAccessError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileAccessError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileAccessError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileAccessError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileAccessError, attrName, newValue)
            assert getattr(self.jsonLogFileAccessError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileAccessError, attrName, badValue)

            assert getattr(self.jsonLogFileAccessError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileAccessError, attrName)
            assert getattr(self.jsonLogFileAccessError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileAccessError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileAccessError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileAccessError.check_attributes_conformity() == False
            assert self.jsonLogFileAccessError.to_dict() == {}
            assert str(self.jsonLogFileAccessError) == "class not conform"

            setattr(self.jsonLogFileAccessError, f"_{attrName}", goodValue)
            assert self.jsonLogFileAccessError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileAccessError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileAccessError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileAccessError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileAccessError.to_dict()
        checksum = self.jsonLogFileAccessError.checksum

        assert self.jsonLogFileAccessError.update("not_a_dict") == False
        assert self.jsonLogFileAccessError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileAccessError.from_dict("not_a_dict") == False
        assert self.jsonLogFileAccessError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAccessError.checksum == checksum

        with mock.patch.object(JsonFileAccessError, "to_dict", return_value=False):
            assert self.jsonLogFileAccessError.to_dict() == {}
        with mock.patch.object(JsonFileAccessError, "from_dict", return_value=False):
            assert self.jsonLogFileAccessError.from_dict(data) == False
        with mock.patch.object(JsonFileAccessError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileAccessError.check_attributes_conformity() == False

        self.jsonLogFileAccessError.lock()
        assert self.jsonLogFileAccessError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileAccessError.from_dict(data) == False