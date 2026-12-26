"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileStateError import *

class Test_jsonFileStateError_u(unittest.TestCase):
    """
        testing class of the JsonFileStateError

            attribute:
                jsonFileStateError: class to test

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
        self.jsonFileStateError = JsonFileStateError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            event="json file state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonFileStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileStateError, JsonFileStateError)
        assert isinstance(self.jsonFileStateError, ClassStateError)
        assert isinstance(self.jsonFileStateError, ClassStateEvent)
        assert isinstance(self.jsonFileStateError, ClassError)
        assert isinstance(self.jsonFileStateError, JsonFileError)
        assert isinstance(self.jsonFileStateError, JsonFileEvent)
        assert isinstance(self.jsonFileStateError, ClassEvent)
        assert isinstance(self.jsonFileStateError, Error)
        assert isinstance(self.jsonFileStateError, Event)
        assert isinstance(self.jsonFileStateError, MainClass)
        assert isinstance(self.jsonFileStateError, Exception)

        assert self.jsonFileStateError.id == 1
        assert self.jsonFileStateError.stateName == "readOnly"
        assert self.jsonFileStateError.oldState == "True"
        assert self.jsonFileStateError.newState == "False"
        assert self.jsonFileStateError.targetId == 42
        assert self.jsonFileStateError.eventType == "jsonFileStateError"
        assert self.jsonFileStateError.event == "json file state error"
        assert self.jsonFileStateError.classType == "JsonFileStateError"
        assert self.jsonFileStateError.className == "JsonFileStateError"
        assert self.jsonFileStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "json file state error"
        assert defaultErr.classType == "JsonFileStateError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileStateError):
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
            JsonFileStateError(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileStateError(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileStateError(newState=123)
        with self.assertRaises(TypeError):
            JsonFileStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileStateError.to_dict()
        createdError = JsonFileStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileStateError.to_json()
        createdError = JsonFileStateError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileStateError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileStateError.to_bytes()
        createdError = JsonFileStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileStateError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileStateError.set_target_from_file, self.jsonFileStateError.set_target_from_instance):
            self.jsonFileStateError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStateError.targetId == 55
            assert self.jsonFileStateError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStateError.targetClassName == "CustomFile"
            assert self.jsonFileStateError.targetClassId == 12
            assert self.jsonFileStateError.targetClassCode == 0x120
            assert self.jsonFileStateError.targetFilePath == sourceFile.filePath
            assert self.jsonFileStateError.targetFileName == sourceFile.fileName
            assert self.jsonFileStateError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileStateError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileStateError.targetId == 55
            assert self.jsonFileStateError.targetFileSize == sourceFile.fileSize

        self.jsonFileStateError.lock()
        assert self.jsonFileStateError.set_target_from_file(sourceFile) == False
        assert self.jsonFileStateError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileStateError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileStateError.update({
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
        assert self.jsonFileStateError.targetFilePath == "data/updated.json"
        assert self.jsonFileStateError.targetFileName == "updated.json"
        assert self.jsonFileStateError.targetFileSize == 88
        assert self.jsonFileStateError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileStateError.targetId == 43
        assert self.jsonFileStateError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileStateError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileStateError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileStateError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileStateError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileStateError, attrName, new=badValue):
                assert self.jsonFileStateError.check_attributes_conformity() == False
                assert self.jsonFileStateError.to_dict() == {}
                assert str(self.jsonFileStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileStateError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileStateError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonFileStateError.to_dict()
        checksum = self.jsonFileStateError.checksum

        assert self.jsonFileStateError.update(False) == False
        assert self.jsonFileStateError.update({"unknownOnly": 123}) == False
        assert self.jsonFileStateError.from_dict(False) == False
        assert self.jsonFileStateError.from_dict({"bad": "dict"}) == False

        with patch.object(FileStateError, 'from_dict', return_value=False):
            assert self.jsonFileStateError.from_dict(data) == False

        with patch.object(FileStateError, 'to_dict', return_value=False):
            assert self.jsonFileStateError.to_dict() == {}

        assert self.jsonFileStateError.checksum == checksum

        self.jsonFileStateError.lock()
        checksum = self.jsonFileStateError.checksum
        assert self.jsonFileStateError.update({"targetFileSize": 999}) == False
        assert self.jsonFileStateError.from_dict(data) == False
        assert self.jsonFileStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="json file state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateError_identity",
            description="instance of json file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json file state error of the core_identity",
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
                JsonFileStateError.__init_from_dict__(instance.to_dict()),
                JsonFileStateError.__init_from_json__(instance.to_json()),
                JsonFileStateError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileStateError, FileEvent)
        assert isinstance(self.jsonFileStateError, FileError)
        assert isinstance(self.jsonFileStateError, FileStateError)
        assert isinstance(self.jsonFileStateError, JsonFileEvent)
        assert isinstance(self.jsonFileStateError, JsonFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileStateError.set_target_from_file, self.jsonFileStateError.set_target_from_instance):
            self.jsonFileStateError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStateError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStateError.targetFilePath == sourceFile.filePath
            assert self.jsonFileStateError.targetJsonIsValid == True
            assert self.jsonFileStateError.targetJsonRootType == "object"
            assert self.jsonFileStateError.targetJsonLength == 2

            checksum = self.jsonFileStateError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileStateError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileStateError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileStateError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileStateError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileStateError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileStateError, attrName, newValue)
            assert getattr(self.jsonFileStateError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileStateError, attrName, badValue)

            assert getattr(self.jsonFileStateError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileStateError, attrName)
            assert getattr(self.jsonFileStateError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileStateError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileStateError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileStateError.check_attributes_conformity() == False
            assert self.jsonFileStateError.to_dict() == {}
            assert str(self.jsonFileStateError) == "class not conform"

            setattr(self.jsonFileStateError, f"_{attrName}", goodValue)
            assert self.jsonFileStateError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileStateError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileStateError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileStateError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileStateError.to_dict()
        checksum = self.jsonFileStateError.checksum

        assert self.jsonFileStateError.update("not_a_dict") == False
        assert self.jsonFileStateError.update({"unknownKey": 1}) == False
        assert self.jsonFileStateError.from_dict("not_a_dict") == False
        assert self.jsonFileStateError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileStateError.checksum == checksum

        with mock.patch.object(FileStateError, "to_dict", return_value=False):
            assert self.jsonFileStateError.to_dict() == {}
        with mock.patch.object(FileStateError, "from_dict", return_value=False):
            assert self.jsonFileStateError.from_dict(data) == False
        with mock.patch.object(FileStateError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileStateError.check_attributes_conformity() == False

        self.jsonFileStateError.lock()
        assert self.jsonFileStateError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileStateError.from_dict(data) == False
