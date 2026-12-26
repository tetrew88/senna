"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFile import *

class Test_invalidJsonFile_u(unittest.TestCase):
    """
        testing class of the InvalidJsonFile

            attribute:
                invalidJsonFile: class to test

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
        self.invalidJsonFile = InvalidJsonFile(
            id=1,
            accessorName="testInspector",
            accessType="check",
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
            event="invalid json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonFile",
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
        assert isinstance(self.invalidJsonFile, InvalidJsonFile)
        assert isinstance(self.invalidJsonFile, JsonFileAccessError)
        assert isinstance(self.invalidJsonFile, ClassAccessError)
        assert isinstance(self.invalidJsonFile, ClassAccessEvent)
        assert isinstance(self.invalidJsonFile, ClassError)
        assert isinstance(self.invalidJsonFile, JsonFileError)
        assert isinstance(self.invalidJsonFile, JsonFileEvent)
        assert isinstance(self.invalidJsonFile, ClassEvent)
        assert isinstance(self.invalidJsonFile, Error)
        assert isinstance(self.invalidJsonFile, Event)
        assert isinstance(self.invalidJsonFile, MainClass)
        assert isinstance(self.invalidJsonFile, Exception)

        assert self.invalidJsonFile.id == 1
        assert self.invalidJsonFile.accessorName == "testInspector"
        assert self.invalidJsonFile.accessType == "check"
        assert self.invalidJsonFile.targetId == 42
        assert self.invalidJsonFile.eventType == "jsonFileAccessError"
        assert self.invalidJsonFile.event == "invalid json file"
        assert self.invalidJsonFile.eventCode == 422
        assert self.invalidJsonFile.classType == "InvalidJsonFile"
        assert self.invalidJsonFile.className == "InvalidJsonFile"
        assert self.invalidJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileAccessError"
        assert defaultErr.event == "invalid json file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonFile):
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
            InvalidJsonFile(accessorName=123)
        with self.assertRaises(TypeError):
            InvalidJsonFile(accessType=123)
        with self.assertRaises(TypeError):
            InvalidJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonFile.to_dict()
        createdError = InvalidJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonFile)
        assert isinstance(createdError, JsonFileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFile.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidJsonFile.to_json()
        createdError = InvalidJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidJsonFile)
        assert isinstance(createdError, JsonFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFile.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidJsonFile.to_bytes()
        createdError = InvalidJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidJsonFile)
        assert isinstance(createdError, JsonFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFile.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidJsonFile.set_target_from_file, self.invalidJsonFile.set_target_from_instance):
            self.invalidJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFile.targetId == 55
            assert self.invalidJsonFile.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFile.targetClassName == "CustomFile"
            assert self.invalidJsonFile.targetClassId == 12
            assert self.invalidJsonFile.targetClassCode == 0x120
            assert self.invalidJsonFile.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFile.targetFileName == sourceFile.fileName
            assert self.invalidJsonFile.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.invalidJsonFile.targetId == 55
            assert self.invalidJsonFile.targetFileSize == sourceFile.fileSize

        self.invalidJsonFile.lock()
        assert self.invalidJsonFile.set_target_from_file(sourceFile) == False
        assert self.invalidJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonFile.update({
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
        assert self.invalidJsonFile.targetFilePath == "data/updated.json"
        assert self.invalidJsonFile.targetFileName == "updated.json"
        assert self.invalidJsonFile.targetFileSize == 88
        assert self.invalidJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonFile.targetId == 43
        assert self.invalidJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonFile(
            accessorName="_identity",
            accessType="inspect_identity",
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
            description="instance of invalid json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid json file error_identity",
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
                InvalidJsonFile.__init_from_dict__(instance.to_dict()),
                InvalidJsonFile.__init_from_json__(instance.to_json()),
                InvalidJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonFile, FileEvent)
        assert isinstance(self.invalidJsonFile, FileError)
        assert isinstance(self.invalidJsonFile, FileAccessError)
        assert isinstance(self.invalidJsonFile, JsonFileEvent)
        assert isinstance(self.invalidJsonFile, JsonFileError)
        assert isinstance(self.invalidJsonFile, JsonFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidJsonFile.set_target_from_file, self.invalidJsonFile.set_target_from_instance):
            self.invalidJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFile.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFile.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFile.targetJsonIsValid == True
            assert self.invalidJsonFile.targetJsonRootType == "object"
            assert self.invalidJsonFile.targetJsonLength == 2

            checksum = self.invalidJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonFile, attrName, newValue)
            assert getattr(self.invalidJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonFile, attrName, badValue)

            assert getattr(self.invalidJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonFile, attrName)
            assert getattr(self.invalidJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonFile, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonFile, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonFile.check_attributes_conformity() == False
            assert self.invalidJsonFile.to_dict() == {}
            assert str(self.invalidJsonFile) == "class not conform"

            setattr(self.invalidJsonFile, f"_{attrName}", goodValue)
            assert self.invalidJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)
