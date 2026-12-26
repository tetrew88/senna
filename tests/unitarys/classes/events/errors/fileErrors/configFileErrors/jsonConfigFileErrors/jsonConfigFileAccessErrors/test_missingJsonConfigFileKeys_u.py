"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.missingJsonConfigFileKeys import *

class Test_missingJsonConfigFileKeys_u(unittest.TestCase):
    """
        testing class of the MissingJsonConfigFileKeys

            attribute:
                missingJsonConfigFileKeys: class to test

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
        self.missingJsonConfigFileKeys = MissingJsonConfigFileKeys(
            id=1,
            accessorName="testInspector",
            accessType="check",
            missingKeys=["language"],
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
            event="missing json config file keys",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="MissingJsonConfigFileKeys",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="MissingJsonConfigFileKeys",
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
        assert isinstance(self.missingJsonConfigFileKeys, MissingJsonConfigFileKeys)
        assert isinstance(self.missingJsonConfigFileKeys, JsonConfigFileAccessError)
        assert isinstance(self.missingJsonConfigFileKeys, ClassAccessError)
        assert isinstance(self.missingJsonConfigFileKeys, ClassAccessEvent)
        assert isinstance(self.missingJsonConfigFileKeys, ClassError)
        assert isinstance(self.missingJsonConfigFileKeys, JsonConfigFileError)
        assert isinstance(self.missingJsonConfigFileKeys, JsonConfigFileEvent)
        assert isinstance(self.missingJsonConfigFileKeys, ClassEvent)
        assert isinstance(self.missingJsonConfigFileKeys, Error)
        assert isinstance(self.missingJsonConfigFileKeys, Event)
        assert isinstance(self.missingJsonConfigFileKeys, MainClass)
        assert isinstance(self.missingJsonConfigFileKeys, Exception)

        assert self.missingJsonConfigFileKeys.id == 1
        assert self.missingJsonConfigFileKeys.accessorName == "testInspector"
        assert self.missingJsonConfigFileKeys.accessType == "check"
        assert self.missingJsonConfigFileKeys.targetId == 42
        assert self.missingJsonConfigFileKeys.eventType == "jsonConfigFileAccessError"
        assert self.missingJsonConfigFileKeys.event == "missing json config file keys"
        assert self.missingJsonConfigFileKeys.eventCode == 422
        assert self.missingJsonConfigFileKeys.classType == "MissingJsonConfigFileKeys"
        assert self.missingJsonConfigFileKeys.className == "MissingJsonConfigFileKeys"
        assert self.missingJsonConfigFileKeys.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = MissingJsonConfigFileKeys(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileAccessError"
        assert defaultErr.event == "missing json config file keys"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "MissingJsonConfigFileKeys"
        assert defaultErr.isConform == True

        with self.assertRaises(MissingJsonConfigFileKeys):
            raise defaultErr
        with self.assertRaises(JsonConfigFileAccessError):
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
            MissingJsonConfigFileKeys(accessorName=123)
        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(accessType=123)
        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.missingJsonConfigFileKeys.to_dict()
        createdError = MissingJsonConfigFileKeys.__init_from_dict__(validDict)

        assert isinstance(createdError, MissingJsonConfigFileKeys)
        assert isinstance(createdError, JsonConfigFileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MissingJsonConfigFileKeys.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.missingJsonConfigFileKeys.to_json()
        createdError = MissingJsonConfigFileKeys.__init_from_json__(validJson)

        assert isinstance(createdError, MissingJsonConfigFileKeys)
        assert isinstance(createdError, JsonConfigFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys.__init_from_json__(False)
        with self.assertRaises(KeyError):
            MissingJsonConfigFileKeys.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.missingJsonConfigFileKeys.to_bytes()
        createdError = MissingJsonConfigFileKeys.__init_from_bytes__(validBytes)

        assert isinstance(createdError, MissingJsonConfigFileKeys)
        assert isinstance(createdError, JsonConfigFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "jsonConfigFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            MissingJsonConfigFileKeys.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.missingJsonConfigFileKeys.set_target_from_file, self.missingJsonConfigFileKeys.set_target_from_instance):
            self.missingJsonConfigFileKeys.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.missingJsonConfigFileKeys.targetId == 55
            assert self.missingJsonConfigFileKeys.targetClassUuid == sourceFile.uuid
            assert self.missingJsonConfigFileKeys.targetClassName == "CustomFile"
            assert self.missingJsonConfigFileKeys.targetClassId == 12
            assert self.missingJsonConfigFileKeys.targetClassCode == 0x120
            assert self.missingJsonConfigFileKeys.targetFilePath == sourceFile.filePath
            assert self.missingJsonConfigFileKeys.targetFileName == sourceFile.fileName
            assert self.missingJsonConfigFileKeys.targetFileSize == sourceFile.fileSize
            assert self.missingJsonConfigFileKeys.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.missingJsonConfigFileKeys.targetId == 55
            assert self.missingJsonConfigFileKeys.targetFileSize == sourceFile.fileSize

        self.missingJsonConfigFileKeys.lock()
        assert self.missingJsonConfigFileKeys.set_target_from_file(sourceFile) == False
        assert self.missingJsonConfigFileKeys.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.missingJsonConfigFileKeys.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = MissingJsonConfigFileKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.missingJsonConfigFileKeys.update({
            "missingKeys": ["language"],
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
        assert self.missingJsonConfigFileKeys.targetFilePath == "data/updated.json"
        assert self.missingJsonConfigFileKeys.targetFileName == "updated.json"
        assert self.missingJsonConfigFileKeys.targetFileSize == 88
        assert self.missingJsonConfigFileKeys.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.missingJsonConfigFileKeys.targetId == 43
        assert self.missingJsonConfigFileKeys.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return MissingJsonConfigFileKeys(
            accessorName="_identity",
            accessType="inspect_identity",
            missingKeys=["_identity"],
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
            event="failed inspect file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectFile_identity",
            description="instance of missing json config file keys error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a missing json config file keys error_identity",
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
                MissingJsonConfigFileKeys.__init_from_dict__(instance.to_dict()),
                MissingJsonConfigFileKeys.__init_from_json__(instance.to_json()),
                MissingJsonConfigFileKeys.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.missingJsonConfigFileKeys, FileEvent)
        assert isinstance(self.missingJsonConfigFileKeys, FileError)
        assert isinstance(self.missingJsonConfigFileKeys, FileAccessError)
        assert isinstance(self.missingJsonConfigFileKeys, ConfigFileEvent)
        assert isinstance(self.missingJsonConfigFileKeys, ConfigFileError)
        assert isinstance(self.missingJsonConfigFileKeys, ConfigFileAccessError)
        assert isinstance(self.missingJsonConfigFileKeys, MissingConfigFileKeys)
        assert isinstance(self.missingJsonConfigFileKeys, JsonFileEvent)
        assert isinstance(self.missingJsonConfigFileKeys, JsonFileError)
        assert isinstance(self.missingJsonConfigFileKeys, JsonFileAccessError)
        assert isinstance(self.missingJsonConfigFileKeys, JsonConfigFileEvent)
        assert isinstance(self.missingJsonConfigFileKeys, JsonConfigFileError)
        assert isinstance(self.missingJsonConfigFileKeys, JsonConfigFileAccessError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.missingJsonConfigFileKeys.set_target_from_file, self.missingJsonConfigFileKeys.set_target_from_instance):
            self.missingJsonConfigFileKeys.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.missingJsonConfigFileKeys.targetClassUuid == sourceFile.uuid
            assert self.missingJsonConfigFileKeys.targetFilePath == sourceFile.filePath
            assert self.missingJsonConfigFileKeys.targetJsonIsValid == True
            assert self.missingJsonConfigFileKeys.targetJsonRootType == "object"
            assert self.missingJsonConfigFileKeys.targetJsonLength == 2

            checksum = self.missingJsonConfigFileKeys.checksum
            assert setTarget(basicFile) == False
            assert self.missingJsonConfigFileKeys.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = MissingJsonConfigFileKeys()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.missingJsonConfigFileKeys, attrName, newValue)
            assert getattr(self.missingJsonConfigFileKeys, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.missingJsonConfigFileKeys, attrName, badValue)

            assert getattr(self.missingJsonConfigFileKeys, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.missingJsonConfigFileKeys, attrName)
            assert getattr(self.missingJsonConfigFileKeys, f"check_{attrName}_conformity")() == True

            setattr(self.missingJsonConfigFileKeys, f"_{attrName}", badValue)
            assert getattr(self.missingJsonConfigFileKeys, f"check_{attrName}_conformity")() == False
            assert self.missingJsonConfigFileKeys.check_attributes_conformity() == False
            assert self.missingJsonConfigFileKeys.to_dict() == {}
            assert str(self.missingJsonConfigFileKeys) == "class not conform"

            setattr(self.missingJsonConfigFileKeys, f"_{attrName}", goodValue)
            assert self.missingJsonConfigFileKeys.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.missingJsonConfigFileKeys.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.missingJsonConfigFileKeys.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = MissingJsonConfigFileKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.missingJsonConfigFileKeys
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

        for setTarget in (self.missingJsonConfigFileKeys.set_target_from_file, self.missingJsonConfigFileKeys.set_target_from_instance):
            self.missingJsonConfigFileKeys.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.missingJsonConfigFileKeys.targetClassUuid == sourceFile.uuid
            assert self.missingJsonConfigFileKeys.targetFilePath == sourceFile.filePath
            assert self.missingJsonConfigFileKeys.targetConfigIsValid == True
            assert self.missingJsonConfigFileKeys.targetConfigFormat == "json"
            assert self.missingJsonConfigFileKeys.targetConfigIsComplete == True

            checksum = self.missingJsonConfigFileKeys.checksum
            assert setTarget(basicFile) == False
            assert self.missingJsonConfigFileKeys.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = MissingJsonConfigFileKeys()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            MissingJsonConfigFileKeys(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.missingJsonConfigFileKeys, attrName, newValue)
            assert getattr(self.missingJsonConfigFileKeys, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.missingJsonConfigFileKeys, attrName, badValue)

            assert getattr(self.missingJsonConfigFileKeys, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.missingJsonConfigFileKeys, attrName)
            assert getattr(self.missingJsonConfigFileKeys, f"check_{attrName}_conformity")() == True

            setattr(self.missingJsonConfigFileKeys, f"_{attrName}", badValue)
            assert getattr(self.missingJsonConfigFileKeys, f"check_{attrName}_conformity")() == False
            assert self.missingJsonConfigFileKeys.check_attributes_conformity() == False
            assert self.missingJsonConfigFileKeys.to_dict() == {}
            assert str(self.missingJsonConfigFileKeys) == "class not conform"

            setattr(self.missingJsonConfigFileKeys, f"_{attrName}", goodValue)
            assert self.missingJsonConfigFileKeys.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.missingJsonConfigFileKeys.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.missingJsonConfigFileKeys.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = MissingJsonConfigFileKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.missingJsonConfigFileKeys
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.missingJsonConfigFileKeys.to_dict()
        checksum = self.missingJsonConfigFileKeys.checksum

        assert self.missingJsonConfigFileKeys.update("not_a_dict") == False
        assert self.missingJsonConfigFileKeys.update({"unknownKey": 1}) == False
        assert self.missingJsonConfigFileKeys.from_dict("not_a_dict") == False
        assert self.missingJsonConfigFileKeys.from_dict({"targetJsonIsValid": False}) == False
        assert self.missingJsonConfigFileKeys.checksum == checksum

        with mock.patch.object(MissingConfigFileKeys, "to_dict", return_value=False):
            assert self.missingJsonConfigFileKeys.to_dict() == {}
        with mock.patch.object(MissingConfigFileKeys, "from_dict", return_value=False):
            assert self.missingJsonConfigFileKeys.from_dict(data) == False
        with mock.patch.object(MissingConfigFileKeys, "check_attributes_conformity", return_value=False):
            assert self.missingJsonConfigFileKeys.check_attributes_conformity() == False

        self.missingJsonConfigFileKeys.lock()
        assert self.missingJsonConfigFileKeys.update({"targetJsonIsValid": False}) == False
        assert self.missingJsonConfigFileKeys.from_dict(data) == False


    """missingKeys tests"""
    def test_missingKeys(self):
        assert MissingJsonConfigFileKeys().missingKeys == []
        assert self.missingJsonConfigFileKeys.missingKeys == ["language"]

        self.missingJsonConfigFileKeys.missingKeys = ["level"]
        assert self.missingJsonConfigFileKeys.missingKeys == ["level"]
        assert self.missingJsonConfigFileKeys.update({"missingKeys": ["name"]}) == True
        assert self.missingJsonConfigFileKeys.to_dict()["missingKeys"] == ["name"]
        assert "missingKeys: ['name']" in str(self.missingJsonConfigFileKeys)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                MissingJsonConfigFileKeys(missingKeys=badValue)
            with self.assertRaises(TypeError):
                self.missingJsonConfigFileKeys.missingKeys = badValue

        assert self.missingJsonConfigFileKeys.missingKeys == ["name"]
        self.missingJsonConfigFileKeys._missingKeys = [1]
        assert self.missingJsonConfigFileKeys.check_missingKeys_conformity() == False
        assert self.missingJsonConfigFileKeys.check_attributes_conformity() == False
        assert self.missingJsonConfigFileKeys.to_dict() == {}
        assert str(self.missingJsonConfigFileKeys) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.missingJsonConfigFileKeys.to_dict()

        assert self.missingJsonConfigFileKeys.update("not_a_dict") == False
        assert self.missingJsonConfigFileKeys.update({"unknownKey": 1}) == False
        assert self.missingJsonConfigFileKeys.from_dict("not_a_dict") == False

        self.missingJsonConfigFileKeys.lock()
        assert self.missingJsonConfigFileKeys.update({"missingKeys": []}) == False
        assert self.missingJsonConfigFileKeys.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.missingJsonConfigFileKeys.missingKeys = []