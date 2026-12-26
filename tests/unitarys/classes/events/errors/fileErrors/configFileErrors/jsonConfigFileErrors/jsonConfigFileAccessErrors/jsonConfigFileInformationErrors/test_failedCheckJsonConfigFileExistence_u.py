"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileExistence import *

class Test_failedCheckJsonConfigFileExistence_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonConfigFileExistence

            attribute:
                failedCheckJsonConfigFileExistence: class to test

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
        self.failedCheckJsonConfigFileExistence = FailedCheckJsonConfigFileExistence(
            id=1,
            accessorName="testAccessor",
            accessType="check",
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
            eventType="jsonConfigFileInformationError",
            event="failed check json config file existence",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonConfigFileExistence",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonConfigFileExistence",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileExistenceTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonConfigFileExistence, FailedCheckJsonConfigFileExistence)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ClassAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ClassError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ClassEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, Error)
        assert isinstance(self.failedCheckJsonConfigFileExistence, Event)
        assert isinstance(self.failedCheckJsonConfigFileExistence, MainClass)
        assert isinstance(self.failedCheckJsonConfigFileExistence, Exception)

        assert self.failedCheckJsonConfigFileExistence.id == 1
        assert self.failedCheckJsonConfigFileExistence.accessorName == "testAccessor"
        assert self.failedCheckJsonConfigFileExistence.accessType == "check"
        assert self.failedCheckJsonConfigFileExistence.targetId == 42
        assert self.failedCheckJsonConfigFileExistence.eventType == "jsonConfigFileInformationError"
        assert self.failedCheckJsonConfigFileExistence.event == "failed check json config file existence"
        assert self.failedCheckJsonConfigFileExistence.eventCode == 500
        assert self.failedCheckJsonConfigFileExistence.classType == "FailedCheckJsonConfigFileExistence"
        assert self.failedCheckJsonConfigFileExistence.className == "FailedCheckJsonConfigFileExistence"
        assert self.failedCheckJsonConfigFileExistence.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonConfigFileExistence(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileInformationError"
        assert defaultErr.event == "failed check json config file existence"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonConfigFileExistence"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonConfigFileExistence):
            raise defaultErr
        with self.assertRaises(FileInformationError):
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
            FailedCheckJsonConfigFileExistence(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonConfigFileExistence.to_dict()
        createdError = FailedCheckJsonConfigFileExistence.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonConfigFileExistence)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileExistence.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonConfigFileExistence.to_json()
        createdError = FailedCheckJsonConfigFileExistence.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonConfigFileExistence)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileExistence.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonConfigFileExistence.to_bytes()
        createdError = FailedCheckJsonConfigFileExistence.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonConfigFileExistence)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonConfigFileExistence.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonConfigFileExistence.set_target_from_file, self.failedCheckJsonConfigFileExistence.set_target_from_instance):
            self.failedCheckJsonConfigFileExistence.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileExistence.targetId == 55
            assert self.failedCheckJsonConfigFileExistence.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileExistence.targetClassName == "CustomFile"
            assert self.failedCheckJsonConfigFileExistence.targetClassId == 12
            assert self.failedCheckJsonConfigFileExistence.targetClassCode == 0x120
            assert self.failedCheckJsonConfigFileExistence.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileExistence.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonConfigFileExistence.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonConfigFileExistence.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonConfigFileExistence.targetId == 55
            assert self.failedCheckJsonConfigFileExistence.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonConfigFileExistence.lock()
        assert self.failedCheckJsonConfigFileExistence.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonConfigFileExistence.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonConfigFileExistence.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonConfigFileExistence(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonConfigFileExistence.update({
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
        assert self.failedCheckJsonConfigFileExistence.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonConfigFileExistence.targetFileName == "updated.json"
        assert self.failedCheckJsonConfigFileExistence.targetFileSize == 88
        assert self.failedCheckJsonConfigFileExistence.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonConfigFileExistence.targetId == 43
        assert self.failedCheckJsonConfigFileExistence.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonConfigFileExistence(
            accessorName="_identity",
            accessType="check_identity",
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
            eventType="fileInformationError_identity",
            event="failed check json config file existence_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileExistence_identity",
            description="instance of failed check json config file existence error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileExistence_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json config file existence error_identity",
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
                FailedCheckJsonConfigFileExistence.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonConfigFileExistence.__init_from_json__(instance.to_json()),
                FailedCheckJsonConfigFileExistence.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonConfigFileExistence, FileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FileError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FailedCheckFileExistence)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonFileError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FailedCheckJsonFileExistence)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, ConfigFileInformationError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, FailedCheckConfigFileExistence)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonConfigFileEvent)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonConfigFileError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonConfigFileAccessError)
        assert isinstance(self.failedCheckJsonConfigFileExistence, JsonConfigFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedCheckJsonConfigFileExistence.set_target_from_file, self.failedCheckJsonConfigFileExistence.set_target_from_instance):
            self.failedCheckJsonConfigFileExistence.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileExistence.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileExistence.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileExistence.targetJsonIsValid == True
            assert self.failedCheckJsonConfigFileExistence.targetJsonRootType == "object"
            assert self.failedCheckJsonConfigFileExistence.targetJsonLength == 2

            checksum = self.failedCheckJsonConfigFileExistence.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileExistence.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonConfigFileExistence()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonConfigFileExistence, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileExistence, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileExistence, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileExistence, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileExistence, attrName)
            assert getattr(self.failedCheckJsonConfigFileExistence, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileExistence, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileExistence, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileExistence.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileExistence.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileExistence) == "class not conform"

            setattr(self.failedCheckJsonConfigFileExistence, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileExistence.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileExistence.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonConfigFileExistence.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonConfigFileExistence(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileExistence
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

        for setTarget in (self.failedCheckJsonConfigFileExistence.set_target_from_file, self.failedCheckJsonConfigFileExistence.set_target_from_instance):
            self.failedCheckJsonConfigFileExistence.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonConfigFileExistence.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonConfigFileExistence.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonConfigFileExistence.targetConfigIsValid == True
            assert self.failedCheckJsonConfigFileExistence.targetConfigFormat == "json"
            assert self.failedCheckJsonConfigFileExistence.targetConfigIsComplete == True

            checksum = self.failedCheckJsonConfigFileExistence.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonConfigFileExistence.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCheckJsonConfigFileExistence()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonConfigFileExistence(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCheckJsonConfigFileExistence, attrName, newValue)
            assert getattr(self.failedCheckJsonConfigFileExistence, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonConfigFileExistence, attrName, badValue)

            assert getattr(self.failedCheckJsonConfigFileExistence, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckJsonConfigFileExistence, attrName)
            assert getattr(self.failedCheckJsonConfigFileExistence, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonConfigFileExistence, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonConfigFileExistence, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonConfigFileExistence.check_attributes_conformity() == False
            assert self.failedCheckJsonConfigFileExistence.to_dict() == {}
            assert str(self.failedCheckJsonConfigFileExistence) == "class not conform"

            setattr(self.failedCheckJsonConfigFileExistence, f"_{attrName}", goodValue)
            assert self.failedCheckJsonConfigFileExistence.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCheckJsonConfigFileExistence.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCheckJsonConfigFileExistence.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCheckJsonConfigFileExistence(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonConfigFileExistence
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCheckJsonConfigFileExistence.to_dict()
        checksum = self.failedCheckJsonConfigFileExistence.checksum

        assert self.failedCheckJsonConfigFileExistence.update("not_a_dict") == False
        assert self.failedCheckJsonConfigFileExistence.update({"unknownKey": 1}) == False
        assert self.failedCheckJsonConfigFileExistence.from_dict("not_a_dict") == False
        assert self.failedCheckJsonConfigFileExistence.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileExistence.checksum == checksum

        with mock.patch.object(FailedCheckJsonFileExistence, "to_dict", return_value=False):
            assert self.failedCheckJsonConfigFileExistence.to_dict() == {}
        with mock.patch.object(FailedCheckJsonFileExistence, "from_dict", return_value=False):
            assert self.failedCheckJsonConfigFileExistence.from_dict(data) == False
        with mock.patch.object(FailedCheckJsonFileExistence, "check_attributes_conformity", return_value=False):
            assert self.failedCheckJsonConfigFileExistence.check_attributes_conformity() == False

        self.failedCheckJsonConfigFileExistence.lock()
        assert self.failedCheckJsonConfigFileExistence.update({"targetConfigIsValid": False}) == False
        assert self.failedCheckJsonConfigFileExistence.from_dict(data) == False