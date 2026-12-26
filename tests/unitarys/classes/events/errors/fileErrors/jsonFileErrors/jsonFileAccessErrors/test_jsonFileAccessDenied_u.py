"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessDenied import *

class Test_jsonFileAccessDenied_u(unittest.TestCase):
    """
        testing class of the JsonFileAccessDenied

            attribute:
                jsonFileAccessDenied: class to test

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
        self.jsonFileAccessDenied = JsonFileAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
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
            event="json file access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonFileAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileAccessDenied, JsonFileAccessDenied)
        assert isinstance(self.jsonFileAccessDenied, FileAccessError)
        assert isinstance(self.jsonFileAccessDenied, ClassAccessError)
        assert isinstance(self.jsonFileAccessDenied, ClassAccessEvent)
        assert isinstance(self.jsonFileAccessDenied, ClassError)
        assert isinstance(self.jsonFileAccessDenied, JsonFileError)
        assert isinstance(self.jsonFileAccessDenied, JsonFileEvent)
        assert isinstance(self.jsonFileAccessDenied, ClassEvent)
        assert isinstance(self.jsonFileAccessDenied, Error)
        assert isinstance(self.jsonFileAccessDenied, Event)
        assert isinstance(self.jsonFileAccessDenied, MainClass)
        assert isinstance(self.jsonFileAccessDenied, Exception)

        assert self.jsonFileAccessDenied.id == 1
        assert self.jsonFileAccessDenied.accessorName == "unauthorizedActor"
        assert self.jsonFileAccessDenied.accessType == "read"
        assert self.jsonFileAccessDenied.targetId == 42
        assert self.jsonFileAccessDenied.eventType == "jsonFileAccessError"
        assert self.jsonFileAccessDenied.event == "json file access denied"
        assert self.jsonFileAccessDenied.eventCode == 403
        assert self.jsonFileAccessDenied.eventLevel == 3
        assert self.jsonFileAccessDenied.classType == "JsonFileAccessDenied"
        assert self.jsonFileAccessDenied.className == "JsonFileAccessDenied"
        assert self.jsonFileAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileAccessError"
        assert defaultErr.event == "json file access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "JsonFileAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileAccessDenied):
            raise defaultErr
        with self.assertRaises(FileAccessError):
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
            JsonFileAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            JsonFileAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            JsonFileAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileAccessDenied.to_dict()
        createdError = JsonFileAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileAccessDenied.to_json()
        createdError = JsonFileAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileAccessDenied.to_bytes()
        createdError = JsonFileAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "jsonFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileAccessDenied.set_target_from_file, self.jsonFileAccessDenied.set_target_from_instance):
            self.jsonFileAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAccessDenied.targetId == 55
            assert self.jsonFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAccessDenied.targetClassName == "CustomFile"
            assert self.jsonFileAccessDenied.targetClassId == 12
            assert self.jsonFileAccessDenied.targetClassCode == 0x120
            assert self.jsonFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.jsonFileAccessDenied.targetFileName == sourceFile.fileName
            assert self.jsonFileAccessDenied.targetFileSize == sourceFile.fileSize
            assert self.jsonFileAccessDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileAccessDenied.targetId == 55
            assert self.jsonFileAccessDenied.targetFileSize == sourceFile.fileSize

        self.jsonFileAccessDenied.lock()
        assert self.jsonFileAccessDenied.set_target_from_file(sourceFile) == False
        assert self.jsonFileAccessDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileAccessDenied.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileAccessDenied.update({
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
        assert self.jsonFileAccessDenied.targetFilePath == "data/updated.json"
        assert self.jsonFileAccessDenied.targetFileName == "updated.json"
        assert self.jsonFileAccessDenied.targetFileSize == 88
        assert self.jsonFileAccessDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileAccessDenied.targetId == 43
        assert self.jsonFileAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            event="json file access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileAccessDenied_identity",
            description="instance of json file access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file access denied error_identity",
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
                JsonFileAccessDenied.__init_from_dict__(instance.to_dict()),
                JsonFileAccessDenied.__init_from_json__(instance.to_json()),
                JsonFileAccessDenied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileAccessDenied, FileEvent)
        assert isinstance(self.jsonFileAccessDenied, FileError)
        assert isinstance(self.jsonFileAccessDenied, FileAccessError)
        assert isinstance(self.jsonFileAccessDenied, FileAccessDenied)
        assert isinstance(self.jsonFileAccessDenied, JsonFileEvent)
        assert isinstance(self.jsonFileAccessDenied, JsonFileError)
        assert isinstance(self.jsonFileAccessDenied, JsonFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileAccessDenied.set_target_from_file, self.jsonFileAccessDenied.set_target_from_instance):
            self.jsonFileAccessDenied.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.jsonFileAccessDenied.targetJsonIsValid == True
            assert self.jsonFileAccessDenied.targetJsonRootType == "object"
            assert self.jsonFileAccessDenied.targetJsonLength == 2

            checksum = self.jsonFileAccessDenied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileAccessDenied.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileAccessDenied()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileAccessDenied(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileAccessDenied(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileAccessDenied(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileAccessDenied, attrName, newValue)
            assert getattr(self.jsonFileAccessDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileAccessDenied, attrName, badValue)

            assert getattr(self.jsonFileAccessDenied, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileAccessDenied, attrName)
            assert getattr(self.jsonFileAccessDenied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileAccessDenied, f"_{attrName}", badValue)
            assert getattr(self.jsonFileAccessDenied, f"check_{attrName}_conformity")() == False
            assert self.jsonFileAccessDenied.check_attributes_conformity() == False
            assert self.jsonFileAccessDenied.to_dict() == {}
            assert str(self.jsonFileAccessDenied) == "class not conform"

            setattr(self.jsonFileAccessDenied, f"_{attrName}", goodValue)
            assert self.jsonFileAccessDenied.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileAccessDenied.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileAccessDenied.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileAccessDenied
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileAccessDenied.to_dict()
        checksum = self.jsonFileAccessDenied.checksum

        assert self.jsonFileAccessDenied.update("not_a_dict") == False
        assert self.jsonFileAccessDenied.update({"unknownKey": 1}) == False
        assert self.jsonFileAccessDenied.from_dict("not_a_dict") == False
        assert self.jsonFileAccessDenied.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileAccessDenied.checksum == checksum

        with mock.patch.object(FileAccessDenied, "to_dict", return_value=False):
            assert self.jsonFileAccessDenied.to_dict() == {}
        with mock.patch.object(FileAccessDenied, "from_dict", return_value=False):
            assert self.jsonFileAccessDenied.from_dict(data) == False
        with mock.patch.object(FileAccessDenied, "check_attributes_conformity", return_value=False):
            assert self.jsonFileAccessDenied.check_attributes_conformity() == False

        self.jsonFileAccessDenied.lock()
        assert self.jsonFileAccessDenied.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileAccessDenied.from_dict(data) == False
