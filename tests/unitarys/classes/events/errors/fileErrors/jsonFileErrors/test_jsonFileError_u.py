"""extra import"""
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileError import *

class Test_jsonFileError_u(unittest.TestCase):
    """
        testing class of the JsonFileError

            attribute:
                jsonFileError: class to test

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
        self.jsonFileError = JsonFileError(
            id=1,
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
            eventType="jsonFileError",
            event="json file error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonFileError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileError, JsonFileError)
        assert isinstance(self.jsonFileError, JsonFileEvent)
        assert isinstance(self.jsonFileError, ClassError)
        assert isinstance(self.jsonFileError, ClassEvent)
        assert isinstance(self.jsonFileError, Error)
        assert isinstance(self.jsonFileError, Event)
        assert isinstance(self.jsonFileError, MainClass)
        assert isinstance(self.jsonFileError, Exception)

        assert self.jsonFileError.id == 1
        assert self.jsonFileError.targetId == 42
        assert self.jsonFileError.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileError.targetClassName == "TestTargetFile"
        assert self.jsonFileError.targetClassId == 10
        assert self.jsonFileError.targetClassCode == 0x100
        assert self.jsonFileError.eventId == 20
        assert self.jsonFileError.eventType == "jsonFileError"
        assert self.jsonFileError.event == "json file error"
        assert self.jsonFileError.eventCode == 500
        assert self.jsonFileError.eventLevel == 3
        assert self.jsonFileError.classType == "JsonFileError"
        assert self.jsonFileError.className == "JsonFileError"
        assert self.jsonFileError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileError"
        assert defaultErr.event == "json file error"
        assert defaultErr.classType == "JsonFileError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonFileError(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            JsonFileError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileError.to_dict()
        createdError = JsonFileError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "jsonFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileError.to_json()
        createdError = JsonFileError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.jsonFileError.targetId
        assert createdError.eventType == "jsonFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileError.to_bytes()
        createdError = JsonFileError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.jsonFileError.targetId
        assert createdError.eventType == "jsonFileError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileError.set_target_from_file, self.jsonFileError.set_target_from_instance):
            self.jsonFileError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileError.targetId == 55
            assert self.jsonFileError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileError.targetClassName == "CustomFile"
            assert self.jsonFileError.targetClassId == 12
            assert self.jsonFileError.targetClassCode == 0x120
            assert self.jsonFileError.targetFilePath == sourceFile.filePath
            assert self.jsonFileError.targetFileName == sourceFile.fileName
            assert self.jsonFileError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileError.targetId == 55
            assert self.jsonFileError.targetFileSize == sourceFile.fileSize

        self.jsonFileError.lock()
        assert self.jsonFileError.set_target_from_file(sourceFile) == False
        assert self.jsonFileError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileError.update({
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
        assert self.jsonFileError.targetFilePath == "data/updated.json"
        assert self.jsonFileError.targetFileName == "updated.json"
        assert self.jsonFileError.targetFileSize == 88
        assert self.jsonFileError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileError.targetId == 43
        assert self.jsonFileError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileError(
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
            eventType="fileError_identity",
            event="json file error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileError_identity",
            description="instance of json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json file error of the core_identity",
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
                JsonFileError.__init_from_dict__(instance.to_dict()),
                JsonFileError.__init_from_json__(instance.to_json()),
                JsonFileError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileError, FileEvent)
        assert isinstance(self.jsonFileError, FileError)
        assert isinstance(self.jsonFileError, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileError.set_target_from_file, self.jsonFileError.set_target_from_instance):
            self.jsonFileError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileError.targetFilePath == sourceFile.filePath
            assert self.jsonFileError.targetJsonIsValid == True
            assert self.jsonFileError.targetJsonRootType == "object"
            assert self.jsonFileError.targetJsonLength == 2

            checksum = self.jsonFileError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileError, attrName, newValue)
            assert getattr(self.jsonFileError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileError, attrName, badValue)

            assert getattr(self.jsonFileError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileError, attrName)
            assert getattr(self.jsonFileError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileError.check_attributes_conformity() == False
            assert self.jsonFileError.to_dict() == {}
            assert str(self.jsonFileError) == "class not conform"

            setattr(self.jsonFileError, f"_{attrName}", goodValue)
            assert self.jsonFileError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)
