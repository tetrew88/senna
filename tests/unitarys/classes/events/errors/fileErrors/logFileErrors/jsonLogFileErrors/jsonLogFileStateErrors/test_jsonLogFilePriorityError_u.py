"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFilePriorityError import *

class Test_jsonLogFilePriorityError_u(unittest.TestCase):
    """
        testing class of the JsonLogFilePriorityError

            attribute:
                jsonLogFilePriorityError: class to test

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
        self.jsonLogFilePriorityError = JsonLogFilePriorityError(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="json log file priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFilePriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFilePriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFilePriorityError, JsonLogFilePriorityError)
        assert isinstance(self.jsonLogFilePriorityError, FileStateError)
        assert isinstance(self.jsonLogFilePriorityError, ClassStateError)
        assert isinstance(self.jsonLogFilePriorityError, ClassStateEvent)
        assert isinstance(self.jsonLogFilePriorityError, ClassError)
        assert isinstance(self.jsonLogFilePriorityError, JsonLogFileError)
        assert isinstance(self.jsonLogFilePriorityError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFilePriorityError, ClassEvent)
        assert isinstance(self.jsonLogFilePriorityError, Error)
        assert isinstance(self.jsonLogFilePriorityError, Event)
        assert isinstance(self.jsonLogFilePriorityError, MainClass)
        assert isinstance(self.jsonLogFilePriorityError, Exception)

        assert self.jsonLogFilePriorityError.id == 1
        assert self.jsonLogFilePriorityError.stateName == "priority"
        assert self.jsonLogFilePriorityError.oldState == "1"
        assert self.jsonLogFilePriorityError.newState == "3"
        assert self.jsonLogFilePriorityError.targetId == 42
        assert self.jsonLogFilePriorityError.eventType == "jsonLogFileStateError"
        assert self.jsonLogFilePriorityError.event == "json log file priority error"
        assert self.jsonLogFilePriorityError.eventCode == 403
        assert self.jsonLogFilePriorityError.classType == "JsonLogFilePriorityError"
        assert self.jsonLogFilePriorityError.className == "JsonLogFilePriorityError"
        assert self.jsonLogFilePriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFilePriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStateError"
        assert defaultErr.event == "json log file priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFilePriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFilePriorityError):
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
            JsonLogFilePriorityError(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFilePriorityError.to_dict()
        createdError = JsonLogFilePriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFilePriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFilePriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFilePriorityError.to_json()
        createdError = JsonLogFilePriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFilePriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFilePriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFilePriorityError.to_bytes()
        createdError = JsonLogFilePriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFilePriorityError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "jsonLogFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFilePriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFilePriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFilePriorityError.set_target_from_file, self.jsonLogFilePriorityError.set_target_from_instance):
            self.jsonLogFilePriorityError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFilePriorityError.targetId == 55
            assert self.jsonLogFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFilePriorityError.targetClassName == "CustomFile"
            assert self.jsonLogFilePriorityError.targetClassId == 12
            assert self.jsonLogFilePriorityError.targetClassCode == 0x120
            assert self.jsonLogFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFilePriorityError.targetFileName == sourceFile.fileName
            assert self.jsonLogFilePriorityError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFilePriorityError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFilePriorityError.targetId == 55
            assert self.jsonLogFilePriorityError.targetFileSize == sourceFile.fileSize

        self.jsonLogFilePriorityError.lock()
        assert self.jsonLogFilePriorityError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFilePriorityError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFilePriorityError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFilePriorityError.update({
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
        assert self.jsonLogFilePriorityError.targetFilePath == "data/updated.log"
        assert self.jsonLogFilePriorityError.targetFileName == "updated.log"
        assert self.jsonLogFilePriorityError.targetFileSize == 88
        assert self.jsonLogFilePriorityError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFilePriorityError.targetId == 43
        assert self.jsonLogFilePriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFilePriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="json log file priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FilePriorityError_identity",
            description="instance of json log file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file priority error_identity",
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
                JsonLogFilePriorityError.__init_from_dict__(instance.to_dict()),
                JsonLogFilePriorityError.__init_from_json__(instance.to_json()),
                JsonLogFilePriorityError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFilePriorityError, FileEvent)
        assert isinstance(self.jsonLogFilePriorityError, FileError)
        assert isinstance(self.jsonLogFilePriorityError, FileStateError)
        assert isinstance(self.jsonLogFilePriorityError, FilePriorityError)
        assert isinstance(self.jsonLogFilePriorityError, JsonFileEvent)
        assert isinstance(self.jsonLogFilePriorityError, JsonFileError)
        assert isinstance(self.jsonLogFilePriorityError, JsonFileStateError)
        assert isinstance(self.jsonLogFilePriorityError, JsonFilePriorityError)
        assert isinstance(self.jsonLogFilePriorityError, LogFileEvent)
        assert isinstance(self.jsonLogFilePriorityError, LogFileError)
        assert isinstance(self.jsonLogFilePriorityError, LogFileStateError)
        assert isinstance(self.jsonLogFilePriorityError, LogFilePriorityError)
        assert isinstance(self.jsonLogFilePriorityError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFilePriorityError, JsonLogFileError)
        assert isinstance(self.jsonLogFilePriorityError, JsonLogFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFilePriorityError.set_target_from_file, self.jsonLogFilePriorityError.set_target_from_instance):
            self.jsonLogFilePriorityError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFilePriorityError.targetJsonIsValid == True
            assert self.jsonLogFilePriorityError.targetJsonRootType == "lines"
            assert self.jsonLogFilePriorityError.targetJsonLength == 2

            checksum = self.jsonLogFilePriorityError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFilePriorityError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFilePriorityError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFilePriorityError, attrName, newValue)
            assert getattr(self.jsonLogFilePriorityError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFilePriorityError, attrName, badValue)

            assert getattr(self.jsonLogFilePriorityError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFilePriorityError, attrName)
            assert getattr(self.jsonLogFilePriorityError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFilePriorityError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFilePriorityError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFilePriorityError.check_attributes_conformity() == False
            assert self.jsonLogFilePriorityError.to_dict() == {}
            assert str(self.jsonLogFilePriorityError) == "class not conform"

            setattr(self.jsonLogFilePriorityError, f"_{attrName}", goodValue)
            assert self.jsonLogFilePriorityError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFilePriorityError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFilePriorityError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFilePriorityError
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

        for setTarget in (self.jsonLogFilePriorityError.set_target_from_file, self.jsonLogFilePriorityError.set_target_from_instance):
            self.jsonLogFilePriorityError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFilePriorityError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFilePriorityError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFilePriorityError.targetLogIsValid == True
            assert self.jsonLogFilePriorityError.targetLogEntryCount == 2
            assert self.jsonLogFilePriorityError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFilePriorityError.targetLogIsValid == False
            assert self.jsonLogFilePriorityError.targetLogEntryCount == 2
            assert self.jsonLogFilePriorityError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFilePriorityError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFilePriorityError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFilePriorityError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFilePriorityError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFilePriorityError, attrName, newValue)
            assert getattr(self.jsonLogFilePriorityError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFilePriorityError, attrName, badValue)

            assert getattr(self.jsonLogFilePriorityError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFilePriorityError, attrName)
            assert getattr(self.jsonLogFilePriorityError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFilePriorityError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFilePriorityError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFilePriorityError.check_attributes_conformity() == False
            assert self.jsonLogFilePriorityError.to_dict() == {}
            assert str(self.jsonLogFilePriorityError) == "class not conform"

            setattr(self.jsonLogFilePriorityError, f"_{attrName}", goodValue)
            assert self.jsonLogFilePriorityError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFilePriorityError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFilePriorityError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFilePriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFilePriorityError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFilePriorityError.to_dict()
        checksum = self.jsonLogFilePriorityError.checksum

        assert self.jsonLogFilePriorityError.update("not_a_dict") == False
        assert self.jsonLogFilePriorityError.update({"unknownKey": 1}) == False
        assert self.jsonLogFilePriorityError.from_dict("not_a_dict") == False
        assert self.jsonLogFilePriorityError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFilePriorityError.checksum == checksum

        with mock.patch.object(JsonFilePriorityError, "to_dict", return_value=False):
            assert self.jsonLogFilePriorityError.to_dict() == {}
        with mock.patch.object(JsonFilePriorityError, "from_dict", return_value=False):
            assert self.jsonLogFilePriorityError.from_dict(data) == False
        with mock.patch.object(JsonFilePriorityError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFilePriorityError.check_attributes_conformity() == False

        self.jsonLogFilePriorityError.lock()
        assert self.jsonLogFilePriorityError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFilePriorityError.from_dict(data) == False