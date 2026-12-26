"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileActiveError import *

class Test_jsonLogFileActiveError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileActiveError

            attribute:
                jsonLogFileActiveError: class to test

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
        self.jsonLogFileActiveError = JsonLogFileActiveError(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="jsonLogFileStateError",
            event="json log file active error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileActiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileActiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileActiveError, JsonLogFileActiveError)
        assert isinstance(self.jsonLogFileActiveError, FileStateError)
        assert isinstance(self.jsonLogFileActiveError, ClassStateError)
        assert isinstance(self.jsonLogFileActiveError, ClassStateEvent)
        assert isinstance(self.jsonLogFileActiveError, ClassError)
        assert isinstance(self.jsonLogFileActiveError, JsonLogFileError)
        assert isinstance(self.jsonLogFileActiveError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileActiveError, ClassEvent)
        assert isinstance(self.jsonLogFileActiveError, Error)
        assert isinstance(self.jsonLogFileActiveError, Event)
        assert isinstance(self.jsonLogFileActiveError, MainClass)
        assert isinstance(self.jsonLogFileActiveError, Exception)

        assert self.jsonLogFileActiveError.id == 1
        assert self.jsonLogFileActiveError.stateName == "isActive"
        assert self.jsonLogFileActiveError.oldState == "True"
        assert self.jsonLogFileActiveError.newState == "False"
        assert self.jsonLogFileActiveError.targetId == 42
        assert self.jsonLogFileActiveError.eventType == "jsonLogFileStateError"
        assert self.jsonLogFileActiveError.event == "json log file active error"
        assert self.jsonLogFileActiveError.eventCode == 409
        assert self.jsonLogFileActiveError.classType == "JsonLogFileActiveError"
        assert self.jsonLogFileActiveError.className == "JsonLogFileActiveError"
        assert self.jsonLogFileActiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileActiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStateError"
        assert defaultErr.event == "json log file active error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileActiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileActiveError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            JsonLogFileActiveError(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileActiveError.to_dict()
        createdError = JsonLogFileActiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileActiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileActiveError.to_json()
        createdError = JsonLogFileActiveError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileActiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileActiveError.to_bytes()
        createdError = JsonLogFileActiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileActiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileActiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileActiveError.set_target_from_file, self.jsonLogFileActiveError.set_target_from_instance):
            self.jsonLogFileActiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileActiveError.targetId == 55
            assert self.jsonLogFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileActiveError.targetClassName == "CustomFile"
            assert self.jsonLogFileActiveError.targetClassId == 12
            assert self.jsonLogFileActiveError.targetClassCode == 0x120
            assert self.jsonLogFileActiveError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileActiveError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileActiveError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileActiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileActiveError.targetId == 55
            assert self.jsonLogFileActiveError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileActiveError.lock()
        assert self.jsonLogFileActiveError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileActiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileActiveError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileActiveError.update({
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
        assert self.jsonLogFileActiveError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileActiveError.targetFileName == "updated.log"
        assert self.jsonLogFileActiveError.targetFileSize == 88
        assert self.jsonLogFileActiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileActiveError.targetId == 43
        assert self.jsonLogFileActiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileActiveError(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="fileStateError_identity",
            event="json log file active error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileActiveError_identity",
            description="instance of json log file active error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file active error_identity",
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
                JsonLogFileActiveError.__init_from_dict__(instance.to_dict()),
                JsonLogFileActiveError.__init_from_json__(instance.to_json()),
                JsonLogFileActiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileActiveError, FileEvent)
        assert isinstance(self.jsonLogFileActiveError, FileError)
        assert isinstance(self.jsonLogFileActiveError, FileStateError)
        assert isinstance(self.jsonLogFileActiveError, FileActiveError)
        assert isinstance(self.jsonLogFileActiveError, JsonFileEvent)
        assert isinstance(self.jsonLogFileActiveError, JsonFileError)
        assert isinstance(self.jsonLogFileActiveError, JsonFileStateError)
        assert isinstance(self.jsonLogFileActiveError, JsonFileActiveError)
        assert isinstance(self.jsonLogFileActiveError, LogFileEvent)
        assert isinstance(self.jsonLogFileActiveError, LogFileError)
        assert isinstance(self.jsonLogFileActiveError, LogFileStateError)
        assert isinstance(self.jsonLogFileActiveError, LogFileActiveError)
        assert isinstance(self.jsonLogFileActiveError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileActiveError, JsonLogFileError)
        assert isinstance(self.jsonLogFileActiveError, JsonLogFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileActiveError.set_target_from_file, self.jsonLogFileActiveError.set_target_from_instance):
            self.jsonLogFileActiveError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileActiveError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileActiveError.targetJsonIsValid == True
            assert self.jsonLogFileActiveError.targetJsonRootType == "lines"
            assert self.jsonLogFileActiveError.targetJsonLength == 2

            checksum = self.jsonLogFileActiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileActiveError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileActiveError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileActiveError, attrName, newValue)
            assert getattr(self.jsonLogFileActiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileActiveError, attrName, badValue)

            assert getattr(self.jsonLogFileActiveError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileActiveError, attrName)
            assert getattr(self.jsonLogFileActiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileActiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileActiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileActiveError.check_attributes_conformity() == False
            assert self.jsonLogFileActiveError.to_dict() == {}
            assert str(self.jsonLogFileActiveError) == "class not conform"

            setattr(self.jsonLogFileActiveError, f"_{attrName}", goodValue)
            assert self.jsonLogFileActiveError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileActiveError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileActiveError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileActiveError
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

        for setTarget in (self.jsonLogFileActiveError.set_target_from_file, self.jsonLogFileActiveError.set_target_from_instance):
            self.jsonLogFileActiveError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileActiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileActiveError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileActiveError.targetLogIsValid == True
            assert self.jsonLogFileActiveError.targetLogEntryCount == 2
            assert self.jsonLogFileActiveError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileActiveError.targetLogIsValid == False
            assert self.jsonLogFileActiveError.targetLogEntryCount == 2
            assert self.jsonLogFileActiveError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileActiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileActiveError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileActiveError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileActiveError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileActiveError, attrName, newValue)
            assert getattr(self.jsonLogFileActiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileActiveError, attrName, badValue)

            assert getattr(self.jsonLogFileActiveError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileActiveError, attrName)
            assert getattr(self.jsonLogFileActiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileActiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileActiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileActiveError.check_attributes_conformity() == False
            assert self.jsonLogFileActiveError.to_dict() == {}
            assert str(self.jsonLogFileActiveError) == "class not conform"

            setattr(self.jsonLogFileActiveError, f"_{attrName}", goodValue)
            assert self.jsonLogFileActiveError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileActiveError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileActiveError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileActiveError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileActiveError.to_dict()
        checksum = self.jsonLogFileActiveError.checksum

        assert self.jsonLogFileActiveError.update("not_a_dict") == False
        assert self.jsonLogFileActiveError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileActiveError.from_dict("not_a_dict") == False
        assert self.jsonLogFileActiveError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileActiveError.checksum == checksum

        with mock.patch.object(JsonFileActiveError, "to_dict", return_value=False):
            assert self.jsonLogFileActiveError.to_dict() == {}
        with mock.patch.object(JsonFileActiveError, "from_dict", return_value=False):
            assert self.jsonLogFileActiveError.from_dict(data) == False
        with mock.patch.object(JsonFileActiveError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileActiveError.check_attributes_conformity() == False

        self.jsonLogFileActiveError.lock()
        assert self.jsonLogFileActiveError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileActiveError.from_dict(data) == False