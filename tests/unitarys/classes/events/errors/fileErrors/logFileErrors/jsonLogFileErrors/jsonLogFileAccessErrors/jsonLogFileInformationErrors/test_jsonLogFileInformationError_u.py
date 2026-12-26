"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.jsonLogFileInformationError import *

class Test_jsonLogFileInformationError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileInformationError

            attribute:
                jsonLogFileInformationError: class to test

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
        self.jsonLogFileInformationError = JsonLogFileInformationError(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            event="json log file information",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileInformationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileInformationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInformationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileInformationError, JsonLogFileInformationError)
        assert isinstance(self.jsonLogFileInformationError, FileAccessError)
        assert isinstance(self.jsonLogFileInformationError, ClassAccessError)
        assert isinstance(self.jsonLogFileInformationError, ClassAccessEvent)
        assert isinstance(self.jsonLogFileInformationError, ClassError)
        assert isinstance(self.jsonLogFileInformationError, JsonLogFileError)
        assert isinstance(self.jsonLogFileInformationError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInformationError, ClassEvent)
        assert isinstance(self.jsonLogFileInformationError, Error)
        assert isinstance(self.jsonLogFileInformationError, Event)
        assert isinstance(self.jsonLogFileInformationError, MainClass)
        assert isinstance(self.jsonLogFileInformationError, Exception)

        assert self.jsonLogFileInformationError.id == 1
        assert self.jsonLogFileInformationError.accessorName == "testAccessor"
        assert self.jsonLogFileInformationError.accessType == "get"
        assert self.jsonLogFileInformationError.targetId == 42
        assert self.jsonLogFileInformationError.eventType == "jsonLogFileInformationError"
        assert self.jsonLogFileInformationError.event == "json log file information"
        assert self.jsonLogFileInformationError.eventCode == 500
        assert self.jsonLogFileInformationError.classType == "JsonLogFileInformationError"
        assert self.jsonLogFileInformationError.className == "JsonLogFileInformationError"
        assert self.jsonLogFileInformationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileInformationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileInformationError"
        assert defaultErr.event == "json log file information"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileInformationError"
        assert defaultErr.isConform == True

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
            JsonLogFileInformationError(accessorName=123)
        with self.assertRaises(TypeError):
            JsonLogFileInformationError(accessType=123)
        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileInformationError.to_dict()
        createdError = JsonLogFileInformationError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInformationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInformationError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileInformationError.to_json()
        createdError = JsonLogFileInformationError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInformationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInformationError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileInformationError.to_bytes()
        createdError = JsonLogFileInformationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonLogFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInformationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInformationError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileInformationError.set_target_from_file, self.jsonLogFileInformationError.set_target_from_instance):
            self.jsonLogFileInformationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInformationError.targetId == 55
            assert self.jsonLogFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInformationError.targetClassName == "CustomFile"
            assert self.jsonLogFileInformationError.targetClassId == 12
            assert self.jsonLogFileInformationError.targetClassCode == 0x120
            assert self.jsonLogFileInformationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInformationError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileInformationError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileInformationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileInformationError.targetId == 55
            assert self.jsonLogFileInformationError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileInformationError.lock()
        assert self.jsonLogFileInformationError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileInformationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileInformationError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileInformationError.update({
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
        assert self.jsonLogFileInformationError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileInformationError.targetFileName == "updated.log"
        assert self.jsonLogFileInformationError.targetFileSize == 88
        assert self.jsonLogFileInformationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileInformationError.targetId == 43
        assert self.jsonLogFileInformationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileInformationError(
            accessorName="_identity",
            accessType="get_identity",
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
            event="json log file information_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInformationError_identity",
            description="instance of json log file information error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInformationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file information error_identity",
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
                JsonLogFileInformationError.__init_from_dict__(instance.to_dict()),
                JsonLogFileInformationError.__init_from_json__(instance.to_json()),
                JsonLogFileInformationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileInformationError, FileEvent)
        assert isinstance(self.jsonLogFileInformationError, FileError)
        assert isinstance(self.jsonLogFileInformationError, FileAccessError)
        assert isinstance(self.jsonLogFileInformationError, FileInformationError)
        assert isinstance(self.jsonLogFileInformationError, JsonFileEvent)
        assert isinstance(self.jsonLogFileInformationError, JsonFileError)
        assert isinstance(self.jsonLogFileInformationError, JsonFileAccessError)
        assert isinstance(self.jsonLogFileInformationError, JsonFileInformationError)
        assert isinstance(self.jsonLogFileInformationError, LogFileEvent)
        assert isinstance(self.jsonLogFileInformationError, LogFileError)
        assert isinstance(self.jsonLogFileInformationError, LogFileAccessError)
        assert isinstance(self.jsonLogFileInformationError, LogFileInformationError)
        assert isinstance(self.jsonLogFileInformationError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInformationError, JsonLogFileError)
        assert isinstance(self.jsonLogFileInformationError, JsonLogFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileInformationError.set_target_from_file, self.jsonLogFileInformationError.set_target_from_instance):
            self.jsonLogFileInformationError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInformationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInformationError.targetJsonIsValid == True
            assert self.jsonLogFileInformationError.targetJsonRootType == "lines"
            assert self.jsonLogFileInformationError.targetJsonLength == 2

            checksum = self.jsonLogFileInformationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInformationError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileInformationError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileInformationError, attrName, newValue)
            assert getattr(self.jsonLogFileInformationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInformationError, attrName, badValue)

            assert getattr(self.jsonLogFileInformationError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInformationError, attrName)
            assert getattr(self.jsonLogFileInformationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInformationError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInformationError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInformationError.check_attributes_conformity() == False
            assert self.jsonLogFileInformationError.to_dict() == {}
            assert str(self.jsonLogFileInformationError) == "class not conform"

            setattr(self.jsonLogFileInformationError, f"_{attrName}", goodValue)
            assert self.jsonLogFileInformationError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileInformationError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileInformationError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInformationError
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

        for setTarget in (self.jsonLogFileInformationError.set_target_from_file, self.jsonLogFileInformationError.set_target_from_instance):
            self.jsonLogFileInformationError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInformationError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInformationError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInformationError.targetLogIsValid == True
            assert self.jsonLogFileInformationError.targetLogEntryCount == 2
            assert self.jsonLogFileInformationError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileInformationError.targetLogIsValid == False
            assert self.jsonLogFileInformationError.targetLogEntryCount == 2
            assert self.jsonLogFileInformationError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileInformationError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInformationError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileInformationError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileInformationError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileInformationError, attrName, newValue)
            assert getattr(self.jsonLogFileInformationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInformationError, attrName, badValue)

            assert getattr(self.jsonLogFileInformationError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInformationError, attrName)
            assert getattr(self.jsonLogFileInformationError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInformationError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInformationError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInformationError.check_attributes_conformity() == False
            assert self.jsonLogFileInformationError.to_dict() == {}
            assert str(self.jsonLogFileInformationError) == "class not conform"

            setattr(self.jsonLogFileInformationError, f"_{attrName}", goodValue)
            assert self.jsonLogFileInformationError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileInformationError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileInformationError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileInformationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInformationError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileInformationError.to_dict()
        checksum = self.jsonLogFileInformationError.checksum

        assert self.jsonLogFileInformationError.update("not_a_dict") == False
        assert self.jsonLogFileInformationError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileInformationError.from_dict("not_a_dict") == False
        assert self.jsonLogFileInformationError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInformationError.checksum == checksum

        with mock.patch.object(JsonFileInformationError, "to_dict", return_value=False):
            assert self.jsonLogFileInformationError.to_dict() == {}
        with mock.patch.object(JsonFileInformationError, "from_dict", return_value=False):
            assert self.jsonLogFileInformationError.from_dict(data) == False
        with mock.patch.object(JsonFileInformationError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileInformationError.check_attributes_conformity() == False

        self.jsonLogFileInformationError.lock()
        assert self.jsonLogFileInformationError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInformationError.from_dict(data) == False