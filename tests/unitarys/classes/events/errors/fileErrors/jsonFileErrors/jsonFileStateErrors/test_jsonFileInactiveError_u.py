"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileInactiveError import *

class Test_jsonFileInactiveError_u(unittest.TestCase):
    """
        testing class of the JsonFileInactiveError

            attribute:
                jsonFileInactiveError: class to test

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
        self.jsonFileInactiveError = JsonFileInactiveError(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileStateError",
            event="json file inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileInactiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileInactiveError",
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
        assert isinstance(self.jsonFileInactiveError, JsonFileInactiveError)
        assert isinstance(self.jsonFileInactiveError, FileStateError)
        assert isinstance(self.jsonFileInactiveError, ClassStateError)
        assert isinstance(self.jsonFileInactiveError, ClassStateEvent)
        assert isinstance(self.jsonFileInactiveError, ClassError)
        assert isinstance(self.jsonFileInactiveError, JsonFileError)
        assert isinstance(self.jsonFileInactiveError, JsonFileEvent)
        assert isinstance(self.jsonFileInactiveError, ClassEvent)
        assert isinstance(self.jsonFileInactiveError, Error)
        assert isinstance(self.jsonFileInactiveError, Event)
        assert isinstance(self.jsonFileInactiveError, MainClass)
        assert isinstance(self.jsonFileInactiveError, Exception)

        assert self.jsonFileInactiveError.id == 1
        assert self.jsonFileInactiveError.stateName == "isActive"
        assert self.jsonFileInactiveError.oldState == "False"
        assert self.jsonFileInactiveError.newState == "True"
        assert self.jsonFileInactiveError.targetId == 42
        assert self.jsonFileInactiveError.eventType == "jsonFileStateError"
        assert self.jsonFileInactiveError.event == "json file inactive error"
        assert self.jsonFileInactiveError.eventCode == 409
        assert self.jsonFileInactiveError.classType == "JsonFileInactiveError"
        assert self.jsonFileInactiveError.className == "JsonFileInactiveError"
        assert self.jsonFileInactiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileInactiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "json file inactive error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileInactiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileInactiveError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonFileInactiveError(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileInactiveError(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileInactiveError(newState=123)
        with self.assertRaises(TypeError):
            JsonFileInactiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileInactiveError.to_dict()
        createdError = JsonFileInactiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileInactiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileInactiveError.to_json()
        createdError = JsonFileInactiveError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileInactiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileInactiveError.to_bytes()
        createdError = JsonFileInactiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileInactiveError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileInactiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileInactiveError.set_target_from_file, self.jsonFileInactiveError.set_target_from_instance):
            self.jsonFileInactiveError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileInactiveError.targetId == 55
            assert self.jsonFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileInactiveError.targetClassName == "CustomFile"
            assert self.jsonFileInactiveError.targetClassId == 12
            assert self.jsonFileInactiveError.targetClassCode == 0x120
            assert self.jsonFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.jsonFileInactiveError.targetFileName == sourceFile.fileName
            assert self.jsonFileInactiveError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileInactiveError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileInactiveError.targetId == 55
            assert self.jsonFileInactiveError.targetFileSize == sourceFile.fileSize

        self.jsonFileInactiveError.lock()
        assert self.jsonFileInactiveError.set_target_from_file(sourceFile) == False
        assert self.jsonFileInactiveError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileInactiveError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileInactiveError.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileInactiveError.targetFilePath == "data/updated.json"
        assert self.jsonFileInactiveError.targetFileName == "updated.json"
        assert self.jsonFileInactiveError.targetFileSize == 88
        assert self.jsonFileInactiveError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileInactiveError.targetId == 43
        assert self.jsonFileInactiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileInactiveError(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file inactive error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileInactiveError_identity",
            description="instance of json file inactive error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInactiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file inactive error_identity",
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
                JsonFileInactiveError.__init_from_dict__(instance.to_dict()),
                JsonFileInactiveError.__init_from_json__(instance.to_json()),
                JsonFileInactiveError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileInactiveError, FileEvent)
        assert isinstance(self.jsonFileInactiveError, FileError)
        assert isinstance(self.jsonFileInactiveError, FileStateError)
        assert isinstance(self.jsonFileInactiveError, FileInactiveError)
        assert isinstance(self.jsonFileInactiveError, JsonFileEvent)
        assert isinstance(self.jsonFileInactiveError, JsonFileError)
        assert isinstance(self.jsonFileInactiveError, JsonFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileInactiveError.set_target_from_file, self.jsonFileInactiveError.set_target_from_instance):
            self.jsonFileInactiveError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileInactiveError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileInactiveError.targetFilePath == sourceFile.filePath
            assert self.jsonFileInactiveError.targetJsonIsValid == True
            assert self.jsonFileInactiveError.targetJsonRootType == "object"
            assert self.jsonFileInactiveError.targetJsonLength == 2

            checksum = self.jsonFileInactiveError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileInactiveError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileInactiveError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileInactiveError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileInactiveError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileInactiveError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileInactiveError, attrName, newValue)
            assert getattr(self.jsonFileInactiveError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileInactiveError, attrName, badValue)

            assert getattr(self.jsonFileInactiveError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileInactiveError, attrName)
            assert getattr(self.jsonFileInactiveError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileInactiveError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileInactiveError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileInactiveError.check_attributes_conformity() == False
            assert self.jsonFileInactiveError.to_dict() == {}
            assert str(self.jsonFileInactiveError) == "class not conform"

            setattr(self.jsonFileInactiveError, f"_{attrName}", goodValue)
            assert self.jsonFileInactiveError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileInactiveError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileInactiveError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileInactiveError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileInactiveError.to_dict()
        checksum = self.jsonFileInactiveError.checksum

        assert self.jsonFileInactiveError.update("not_a_dict") == False
        assert self.jsonFileInactiveError.update({"unknownKey": 1}) == False
        assert self.jsonFileInactiveError.from_dict("not_a_dict") == False
        assert self.jsonFileInactiveError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileInactiveError.checksum == checksum

        with mock.patch.object(FileInactiveError, "to_dict", return_value=False):
            assert self.jsonFileInactiveError.to_dict() == {}
        with mock.patch.object(FileInactiveError, "from_dict", return_value=False):
            assert self.jsonFileInactiveError.from_dict(data) == False
        with mock.patch.object(FileInactiveError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileInactiveError.check_attributes_conformity() == False

        self.jsonFileInactiveError.lock()
        assert self.jsonFileInactiveError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileInactiveError.from_dict(data) == False
