"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessDenied import *

class Test_jsonConfigFileAccessDenied_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileAccessDenied

            attribute:
                jsonConfigFileAccessDenied: class to test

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
        self.jsonConfigFileAccessDenied = JsonConfigFileAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileAccessError",
            event="json config file access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileAccessDenied",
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
        assert isinstance(self.jsonConfigFileAccessDenied, JsonConfigFileAccessDenied)
        assert isinstance(self.jsonConfigFileAccessDenied, FileAccessError)
        assert isinstance(self.jsonConfigFileAccessDenied, ClassAccessError)
        assert isinstance(self.jsonConfigFileAccessDenied, ClassAccessEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, ClassError)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, ClassEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, Error)
        assert isinstance(self.jsonConfigFileAccessDenied, Event)
        assert isinstance(self.jsonConfigFileAccessDenied, MainClass)
        assert isinstance(self.jsonConfigFileAccessDenied, Exception)

        assert self.jsonConfigFileAccessDenied.id == 1
        assert self.jsonConfigFileAccessDenied.accessorName == "unauthorizedActor"
        assert self.jsonConfigFileAccessDenied.accessType == "read"
        assert self.jsonConfigFileAccessDenied.targetId == 42
        assert self.jsonConfigFileAccessDenied.eventType == "jsonConfigFileAccessError"
        assert self.jsonConfigFileAccessDenied.event == "json config file access denied"
        assert self.jsonConfigFileAccessDenied.eventCode == 403
        assert self.jsonConfigFileAccessDenied.eventLevel == 3
        assert self.jsonConfigFileAccessDenied.classType == "JsonConfigFileAccessDenied"
        assert self.jsonConfigFileAccessDenied.className == "JsonConfigFileAccessDenied"
        assert self.jsonConfigFileAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonConfigFileAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileAccessError"
        assert defaultErr.event == "json config file access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "JsonConfigFileAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonConfigFileAccessDenied):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileAccessDenied.to_dict()
        createdError = JsonConfigFileAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonConfigFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileAccessDenied.to_json()
        createdError = JsonConfigFileAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, JsonConfigFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileAccessDenied.to_bytes()
        createdError = JsonConfigFileAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonConfigFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileAccessDenied.set_target_from_file, self.jsonConfigFileAccessDenied.set_target_from_instance):
            self.jsonConfigFileAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAccessDenied.targetId == 55
            assert self.jsonConfigFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAccessDenied.targetClassName == "CustomFile"
            assert self.jsonConfigFileAccessDenied.targetClassId == 12
            assert self.jsonConfigFileAccessDenied.targetClassCode == 0x120
            assert self.jsonConfigFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAccessDenied.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileAccessDenied.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileAccessDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileAccessDenied.targetId == 55
            assert self.jsonConfigFileAccessDenied.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileAccessDenied.lock()
        assert self.jsonConfigFileAccessDenied.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileAccessDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileAccessDenied.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileAccessDenied.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileAccessDenied.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileAccessDenied.targetFileName == "updated.json"
        assert self.jsonConfigFileAccessDenied.targetFileSize == 88
        assert self.jsonConfigFileAccessDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileAccessDenied.targetId == 43
        assert self.jsonConfigFileAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="json config file access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileAccessDenied_identity",
            description="instance of json config file access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file access denied error_identity",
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
                JsonConfigFileAccessDenied.__init_from_dict__(instance.to_dict()),
                JsonConfigFileAccessDenied.__init_from_json__(instance.to_json()),
                JsonConfigFileAccessDenied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileAccessDenied, FileEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, FileError)
        assert isinstance(self.jsonConfigFileAccessDenied, FileAccessError)
        assert isinstance(self.jsonConfigFileAccessDenied, FileAccessDenied)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonFileEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonFileError)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonFileAccessError)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonFileAccessDenied)
        assert isinstance(self.jsonConfigFileAccessDenied, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, ConfigFileError)
        assert isinstance(self.jsonConfigFileAccessDenied, ConfigFileAccessError)
        assert isinstance(self.jsonConfigFileAccessDenied, ConfigFileAccessDenied)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonConfigFileError)
        assert isinstance(self.jsonConfigFileAccessDenied, JsonConfigFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileAccessDenied.set_target_from_file, self.jsonConfigFileAccessDenied.set_target_from_instance):
            self.jsonConfigFileAccessDenied.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAccessDenied.targetJsonIsValid == True
            assert self.jsonConfigFileAccessDenied.targetJsonRootType == "object"
            assert self.jsonConfigFileAccessDenied.targetJsonLength == 2

            checksum = self.jsonConfigFileAccessDenied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAccessDenied.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileAccessDenied()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileAccessDenied, attrName, newValue)
            assert getattr(self.jsonConfigFileAccessDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAccessDenied, attrName, badValue)

            assert getattr(self.jsonConfigFileAccessDenied, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileAccessDenied, attrName)
            assert getattr(self.jsonConfigFileAccessDenied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAccessDenied, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAccessDenied, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAccessDenied.check_attributes_conformity() == False
            assert self.jsonConfigFileAccessDenied.to_dict() == {}
            assert str(self.jsonConfigFileAccessDenied) == "class not conform"

            setattr(self.jsonConfigFileAccessDenied, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAccessDenied.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileAccessDenied.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileAccessDenied.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAccessDenied
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileAccessDenied.set_target_from_file, self.jsonConfigFileAccessDenied.set_target_from_instance):
            self.jsonConfigFileAccessDenied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAccessDenied.targetConfigIsValid == True
            assert self.jsonConfigFileAccessDenied.targetConfigFormat == "json"
            assert self.jsonConfigFileAccessDenied.targetConfigIsComplete == True

            checksum = self.jsonConfigFileAccessDenied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAccessDenied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileAccessDenied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessDenied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileAccessDenied, attrName, newValue)
            assert getattr(self.jsonConfigFileAccessDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAccessDenied, attrName, badValue)

            assert getattr(self.jsonConfigFileAccessDenied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileAccessDenied, attrName)
            assert getattr(self.jsonConfigFileAccessDenied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAccessDenied, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAccessDenied, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAccessDenied.check_attributes_conformity() == False
            assert self.jsonConfigFileAccessDenied.to_dict() == {}
            assert str(self.jsonConfigFileAccessDenied) == "class not conform"

            setattr(self.jsonConfigFileAccessDenied, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAccessDenied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileAccessDenied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileAccessDenied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAccessDenied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileAccessDenied.to_dict()
        checksum = self.jsonConfigFileAccessDenied.checksum

        assert self.jsonConfigFileAccessDenied.update("not_a_dict") == False
        assert self.jsonConfigFileAccessDenied.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileAccessDenied.from_dict("not_a_dict") == False
        assert self.jsonConfigFileAccessDenied.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAccessDenied.checksum == checksum

        with mock.patch.object(JsonFileAccessDenied, "to_dict", return_value=False):
            assert self.jsonConfigFileAccessDenied.to_dict() == {}
        with mock.patch.object(JsonFileAccessDenied, "from_dict", return_value=False):
            assert self.jsonConfigFileAccessDenied.from_dict(data) == False
        with mock.patch.object(JsonFileAccessDenied, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileAccessDenied.check_attributes_conformity() == False

        self.jsonConfigFileAccessDenied.lock()
        assert self.jsonConfigFileAccessDenied.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAccessDenied.from_dict(data) == False