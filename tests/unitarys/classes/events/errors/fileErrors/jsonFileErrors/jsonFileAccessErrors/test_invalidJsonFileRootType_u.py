"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFileRootType import *

class Test_invalidJsonFileRootType_u(unittest.TestCase):
    """
        testing class of the InvalidJsonFileRootType

            attribute:
                invalidJsonFileRootType: class to test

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
        self.invalidJsonFileRootType = InvalidJsonFileRootType(
            id=1,
            accessorName="testInspector",
            accessType="check",
            expectedRootType="object",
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
            eventType="jsonFileAccessError",
            event="invalid json file root type",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidJsonFileRootType",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonFileRootType",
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
        assert isinstance(self.invalidJsonFileRootType, InvalidJsonFileRootType)
        assert isinstance(self.invalidJsonFileRootType, JsonFileAccessError)
        assert isinstance(self.invalidJsonFileRootType, ClassAccessError)
        assert isinstance(self.invalidJsonFileRootType, ClassAccessEvent)
        assert isinstance(self.invalidJsonFileRootType, ClassError)
        assert isinstance(self.invalidJsonFileRootType, JsonFileError)
        assert isinstance(self.invalidJsonFileRootType, JsonFileEvent)
        assert isinstance(self.invalidJsonFileRootType, ClassEvent)
        assert isinstance(self.invalidJsonFileRootType, Error)
        assert isinstance(self.invalidJsonFileRootType, Event)
        assert isinstance(self.invalidJsonFileRootType, MainClass)
        assert isinstance(self.invalidJsonFileRootType, Exception)

        assert self.invalidJsonFileRootType.id == 1
        assert self.invalidJsonFileRootType.accessorName == "testInspector"
        assert self.invalidJsonFileRootType.accessType == "check"
        assert self.invalidJsonFileRootType.targetId == 42
        assert self.invalidJsonFileRootType.eventType == "jsonFileAccessError"
        assert self.invalidJsonFileRootType.event == "invalid json file root type"
        assert self.invalidJsonFileRootType.eventCode == 422
        assert self.invalidJsonFileRootType.classType == "InvalidJsonFileRootType"
        assert self.invalidJsonFileRootType.className == "InvalidJsonFileRootType"
        assert self.invalidJsonFileRootType.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonFileRootType(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileAccessError"
        assert defaultErr.event == "invalid json file root type"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidJsonFileRootType"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonFileRootType):
            raise defaultErr
        with self.assertRaises(JsonFileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            InvalidJsonFileRootType(accessorName=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileRootType(accessType=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileRootType(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonFileRootType.to_dict()
        createdError = InvalidJsonFileRootType.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonFileRootType)
        assert isinstance(createdError, JsonFileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileRootType.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileRootType.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidJsonFileRootType.to_json()
        createdError = InvalidJsonFileRootType.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidJsonFileRootType)
        assert isinstance(createdError, JsonFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileRootType.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileRootType.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidJsonFileRootType.to_bytes()
        createdError = InvalidJsonFileRootType.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidJsonFileRootType)
        assert isinstance(createdError, JsonFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileRootType.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileRootType.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidJsonFileRootType.set_target_from_file, self.invalidJsonFileRootType.set_target_from_instance):
            self.invalidJsonFileRootType.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFileRootType.targetId == 55
            assert self.invalidJsonFileRootType.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFileRootType.targetClassName == "CustomFile"
            assert self.invalidJsonFileRootType.targetClassId == 12
            assert self.invalidJsonFileRootType.targetClassCode == 0x120
            assert self.invalidJsonFileRootType.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFileRootType.targetFileName == sourceFile.fileName
            assert self.invalidJsonFileRootType.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonFileRootType.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidJsonFileRootType.targetId == 55
            assert self.invalidJsonFileRootType.targetFileSize == sourceFile.fileSize

        self.invalidJsonFileRootType.lock()
        assert self.invalidJsonFileRootType.set_target_from_file(sourceFile) == False
        assert self.invalidJsonFileRootType.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonFileRootType.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonFileRootType(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonFileRootType.update({
            "expectedRootType": "object",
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
        assert self.invalidJsonFileRootType.targetFilePath == "data/updated.json"
        assert self.invalidJsonFileRootType.targetFileName == "updated.json"
        assert self.invalidJsonFileRootType.targetFileSize == 88
        assert self.invalidJsonFileRootType.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonFileRootType.targetId == 43
        assert self.invalidJsonFileRootType.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonFileRootType(
            accessorName="_identity",
            accessType="inspect_identity",
            expectedRootType="_identity",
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
            eventType="fileAccessError_identity",
            event="failed inspect file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectFile_identity",
            description="instance of invalid json file root type error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid json file root type error_identity",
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
                InvalidJsonFileRootType.__init_from_dict__(instance.to_dict()),
                InvalidJsonFileRootType.__init_from_json__(instance.to_json()),
                InvalidJsonFileRootType.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonFileRootType, FileEvent)
        assert isinstance(self.invalidJsonFileRootType, FileError)
        assert isinstance(self.invalidJsonFileRootType, FileAccessError)
        assert isinstance(self.invalidJsonFileRootType, JsonFileEvent)
        assert isinstance(self.invalidJsonFileRootType, JsonFileError)
        assert isinstance(self.invalidJsonFileRootType, JsonFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidJsonFileRootType.set_target_from_file, self.invalidJsonFileRootType.set_target_from_instance):
            self.invalidJsonFileRootType.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFileRootType.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFileRootType.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFileRootType.targetJsonIsValid == True
            assert self.invalidJsonFileRootType.targetJsonRootType == "object"
            assert self.invalidJsonFileRootType.targetJsonLength == 2

            checksum = self.invalidJsonFileRootType.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonFileRootType.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonFileRootType()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonFileRootType(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonFileRootType(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileRootType(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonFileRootType, attrName, newValue)
            assert getattr(self.invalidJsonFileRootType, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonFileRootType, attrName, badValue)

            assert getattr(self.invalidJsonFileRootType, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonFileRootType, attrName)
            assert getattr(self.invalidJsonFileRootType, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonFileRootType, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonFileRootType, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonFileRootType.check_attributes_conformity() == False
            assert self.invalidJsonFileRootType.to_dict() == {}
            assert str(self.invalidJsonFileRootType) == "class not conform"

            setattr(self.invalidJsonFileRootType, f"_{attrName}", goodValue)
            assert self.invalidJsonFileRootType.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonFileRootType.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonFileRootType.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonFileRootType(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonFileRootType
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.invalidJsonFileRootType.to_dict()
        checksum = self.invalidJsonFileRootType.checksum

        assert self.invalidJsonFileRootType.update("not_a_dict") == False
        assert self.invalidJsonFileRootType.update({"unknownKey": 1}) == False
        assert self.invalidJsonFileRootType.from_dict("not_a_dict") == False
        assert self.invalidJsonFileRootType.from_dict({"targetJsonIsValid": False}) == False
        assert self.invalidJsonFileRootType.checksum == checksum

        with mock.patch.object(JsonFileAccessError, "to_dict", return_value=False):
            assert self.invalidJsonFileRootType.to_dict() == {}
        with mock.patch.object(JsonFileAccessError, "from_dict", return_value=False):
            assert self.invalidJsonFileRootType.from_dict(data) == False
        with mock.patch.object(JsonFileAccessError, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonFileRootType.check_attributes_conformity() == False

        self.invalidJsonFileRootType.lock()
        assert self.invalidJsonFileRootType.update({"targetJsonIsValid": False}) == False
        assert self.invalidJsonFileRootType.from_dict(data) == False


    """expectedRootType tests"""
    def test_expectedRootType(self):
        assert InvalidJsonFileRootType().expectedRootType == "object"

        self.invalidJsonFileRootType.expectedRootType = "array"
        assert self.invalidJsonFileRootType.expectedRootType == "array"
        assert self.invalidJsonFileRootType.update({"expectedRootType": "string"}) == True
        assert self.invalidJsonFileRootType.to_dict()["expectedRootType"] == "string"
        assert "expectedRootType: string" in str(self.invalidJsonFileRootType)

        with self.assertRaises(TypeError):
            InvalidJsonFileRootType(expectedRootType=123)
        with self.assertRaises(TypeError):
            self.invalidJsonFileRootType.expectedRootType = 123

        self.invalidJsonFileRootType._expectedRootType = 123
        assert self.invalidJsonFileRootType.check_expectedRootType_conformity() == False
        assert self.invalidJsonFileRootType.check_attributes_conformity() == False
        assert self.invalidJsonFileRootType.to_dict() == {}
        assert str(self.invalidJsonFileRootType) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.invalidJsonFileRootType.to_dict()

        assert self.invalidJsonFileRootType.update("not_a_dict") == False
        assert self.invalidJsonFileRootType.update({"unknownKey": 1}) == False
        assert self.invalidJsonFileRootType.from_dict("not_a_dict") == False

        self.invalidJsonFileRootType.lock()
        assert self.invalidJsonFileRootType.update({"expectedRootType": "array"}) == False
        assert self.invalidJsonFileRootType.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.invalidJsonFileRootType.expectedRootType = "array"
