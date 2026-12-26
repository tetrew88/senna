"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileInactiveError import *

class Test_jsonLogFileInactiveError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileInactiveError

            attribute:
                jsonLogFileInactiveError: class to test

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
        self.jsonLogFileInactiveError = JsonLogFileInactiveError(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            event="json log file inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileInactiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileInactiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInactiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileInactiveError, JsonLogFileInactiveError)
        assert isinstance(self.jsonLogFileInactiveError, FileStateError)
        assert isinstance(self.jsonLogFileInactiveError, ClassStateError)
        assert isinstance(self.jsonLogFileInactiveError, ClassStateEvent)
        assert isinstance(self.jsonLogFileInactiveError, ClassError)
        assert isinstance(self.jsonLogFileInactiveError, JsonLogFileError)
        assert isinstance(self.jsonLogFileInactiveError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInactiveError, ClassEvent)
        assert isinstance(self.jsonLogFileInactiveError, Error)
        assert isinstance(self.jsonLogFileInactiveError, Event)
        assert isinstance(self.jsonLogFileInactiveError, MainClass)
        assert isinstance(self.jsonLogFileInactiveError, Exception)

        assert self.jsonLogFileInactiveError.id == 1
        assert self.jsonLogFileInactiveError.stateName == "isActive"
        assert self.jsonLogFileInactiveError.oldState == "False"
        assert self.jsonLogFileInactiveError.newState == "True"
        assert self.jsonLogFileInactiveError.targetId == 42
        assert self.jsonLogFileInactiveError.eventType == "jsonLogFileStateError"
        assert self.jsonLogFileInactiveError.event == "json log file inactive error"
        assert self.jsonLogFileInactiveError.eventCode == 409
        assert self.jsonLogFileInactiveError.classType == "JsonLogFileInactiveError"
        assert self.jsonLogFileInactiveError.className == "JsonLogFileInactiveError"
        assert self.jsonLogFileInactiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileInactiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStateError"
        assert defaultErr.event == "json log file inactive error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileInactiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileInactiveError):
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
            JsonLogFileInactiveError(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileInactiveError.to_dict()
        createdError = JsonLogFileInactiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInactiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileInactiveError.to_json()
        createdError = JsonLogFileInactiveError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInactiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileInactiveError.to_bytes()
        createdError = JsonLogFileInactiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileInactiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileInactiveError.set_target_from_file, self.jsonLogFileInactiveError.set_target_from_instance):
            self.jsonLogFileInactiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInactiveError.targetId == 55
            assert self.jsonLogFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInactiveError.targetClassName == "CustomFile"
            assert self.jsonLogFileInactiveError.targetClassId == 12
            assert self.jsonLogFileInactiveError.targetClassCode == 0x120
            assert self.jsonLogFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInactiveError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileInactiveError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileInactiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileInactiveError.targetId == 55
            assert self.jsonLogFileInactiveError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileInactiveError.lock()
        assert self.jsonLogFileInactiveError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileInactiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileInactiveError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileInactiveError.update({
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
        assert self.jsonLogFileInactiveError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileInactiveError.targetFileName == "updated.log"
        assert self.jsonLogFileInactiveError.targetFileSize == 88
        assert self.jsonLogFileInactiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileInactiveError.targetId == 43
        assert self.jsonLogFileInactiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileInactiveError(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="json log file inactive error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInactiveError_identity",
            description="instance of json log file inactive error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInactiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file inactive error_identity",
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
                JsonLogFileInactiveError.__init_from_dict__(instance.to_dict()),
                JsonLogFileInactiveError.__init_from_json__(instance.to_json()),
                JsonLogFileInactiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileInactiveError, FileEvent)
        assert isinstance(self.jsonLogFileInactiveError, FileError)
        assert isinstance(self.jsonLogFileInactiveError, FileStateError)
        assert isinstance(self.jsonLogFileInactiveError, FileInactiveError)
        assert isinstance(self.jsonLogFileInactiveError, JsonFileEvent)
        assert isinstance(self.jsonLogFileInactiveError, JsonFileError)
        assert isinstance(self.jsonLogFileInactiveError, JsonFileStateError)
        assert isinstance(self.jsonLogFileInactiveError, JsonFileInactiveError)
        assert isinstance(self.jsonLogFileInactiveError, LogFileEvent)
        assert isinstance(self.jsonLogFileInactiveError, LogFileError)
        assert isinstance(self.jsonLogFileInactiveError, LogFileStateError)
        assert isinstance(self.jsonLogFileInactiveError, LogFileInactiveError)
        assert isinstance(self.jsonLogFileInactiveError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileInactiveError, JsonLogFileError)
        assert isinstance(self.jsonLogFileInactiveError, JsonLogFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileInactiveError.set_target_from_file, self.jsonLogFileInactiveError.set_target_from_instance):
            self.jsonLogFileInactiveError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInactiveError.targetJsonIsValid == True
            assert self.jsonLogFileInactiveError.targetJsonRootType == "lines"
            assert self.jsonLogFileInactiveError.targetJsonLength == 2

            checksum = self.jsonLogFileInactiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInactiveError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileInactiveError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileInactiveError, attrName, newValue)
            assert getattr(self.jsonLogFileInactiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInactiveError, attrName, badValue)

            assert getattr(self.jsonLogFileInactiveError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInactiveError, attrName)
            assert getattr(self.jsonLogFileInactiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInactiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInactiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInactiveError.check_attributes_conformity() == False
            assert self.jsonLogFileInactiveError.to_dict() == {}
            assert str(self.jsonLogFileInactiveError) == "class not conform"

            setattr(self.jsonLogFileInactiveError, f"_{attrName}", goodValue)
            assert self.jsonLogFileInactiveError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileInactiveError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileInactiveError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInactiveError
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

        for setTarget in (self.jsonLogFileInactiveError.set_target_from_file, self.jsonLogFileInactiveError.set_target_from_instance):
            self.jsonLogFileInactiveError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileInactiveError.targetLogIsValid == True
            assert self.jsonLogFileInactiveError.targetLogEntryCount == 2
            assert self.jsonLogFileInactiveError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileInactiveError.targetLogIsValid == False
            assert self.jsonLogFileInactiveError.targetLogEntryCount == 2
            assert self.jsonLogFileInactiveError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileInactiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileInactiveError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileInactiveError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileInactiveError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileInactiveError, attrName, newValue)
            assert getattr(self.jsonLogFileInactiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileInactiveError, attrName, badValue)

            assert getattr(self.jsonLogFileInactiveError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileInactiveError, attrName)
            assert getattr(self.jsonLogFileInactiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileInactiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileInactiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileInactiveError.check_attributes_conformity() == False
            assert self.jsonLogFileInactiveError.to_dict() == {}
            assert str(self.jsonLogFileInactiveError) == "class not conform"

            setattr(self.jsonLogFileInactiveError, f"_{attrName}", goodValue)
            assert self.jsonLogFileInactiveError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileInactiveError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileInactiveError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileInactiveError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileInactiveError.to_dict()
        checksum = self.jsonLogFileInactiveError.checksum

        assert self.jsonLogFileInactiveError.update("not_a_dict") == False
        assert self.jsonLogFileInactiveError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileInactiveError.from_dict("not_a_dict") == False
        assert self.jsonLogFileInactiveError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInactiveError.checksum == checksum

        with mock.patch.object(JsonFileInactiveError, "to_dict", return_value=False):
            assert self.jsonLogFileInactiveError.to_dict() == {}
        with mock.patch.object(JsonFileInactiveError, "from_dict", return_value=False):
            assert self.jsonLogFileInactiveError.from_dict(data) == False
        with mock.patch.object(JsonFileInactiveError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileInactiveError.check_attributes_conformity() == False

        self.jsonLogFileInactiveError.lock()
        assert self.jsonLogFileInactiveError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileInactiveError.from_dict(data) == False