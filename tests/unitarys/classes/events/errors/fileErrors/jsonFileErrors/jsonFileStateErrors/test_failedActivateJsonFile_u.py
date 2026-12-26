"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedActivateJsonFile import *

class Test_failedActivateJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedActivateJsonFile

            attribute:
                failedActivateJsonFile: class to test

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
        self.failedActivateJsonFile = FailedActivateJsonFile(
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
            event="failed activate json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedActivateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedActivateJsonFile, FailedActivateJsonFile)
        assert isinstance(self.failedActivateJsonFile, FileStateError)
        assert isinstance(self.failedActivateJsonFile, ClassStateError)
        assert isinstance(self.failedActivateJsonFile, ClassStateEvent)
        assert isinstance(self.failedActivateJsonFile, ClassError)
        assert isinstance(self.failedActivateJsonFile, JsonFileError)
        assert isinstance(self.failedActivateJsonFile, JsonFileEvent)
        assert isinstance(self.failedActivateJsonFile, ClassEvent)
        assert isinstance(self.failedActivateJsonFile, Error)
        assert isinstance(self.failedActivateJsonFile, Event)
        assert isinstance(self.failedActivateJsonFile, MainClass)
        assert isinstance(self.failedActivateJsonFile, Exception)

        assert self.failedActivateJsonFile.id == 1
        assert self.failedActivateJsonFile.stateName == "isActive"
        assert self.failedActivateJsonFile.oldState == "False"
        assert self.failedActivateJsonFile.newState == "True"
        assert self.failedActivateJsonFile.targetId == 42
        assert self.failedActivateJsonFile.eventType == "jsonFileStateError"
        assert self.failedActivateJsonFile.event == "failed activate json file"
        assert self.failedActivateJsonFile.eventCode == 500
        assert self.failedActivateJsonFile.classType == "FailedActivateJsonFile"
        assert self.failedActivateJsonFile.className == "FailedActivateJsonFile"
        assert self.failedActivateJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "failed activate json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateJsonFile):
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
            FailedActivateJsonFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonFile(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateJsonFile.to_dict()
        createdError = FailedActivateJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateJsonFile)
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
            FailedActivateJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateJsonFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateJsonFile.to_json()
        createdError = FailedActivateJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateJsonFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateJsonFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateJsonFile.to_bytes()
        createdError = FailedActivateJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateJsonFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateJsonFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedActivateJsonFile.set_target_from_file, self.failedActivateJsonFile.set_target_from_instance):
            self.failedActivateJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedActivateJsonFile.targetId == 55
            assert self.failedActivateJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateJsonFile.targetClassName == "CustomFile"
            assert self.failedActivateJsonFile.targetClassId == 12
            assert self.failedActivateJsonFile.targetClassCode == 0x120
            assert self.failedActivateJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateJsonFile.targetFileName == sourceFile.fileName
            assert self.failedActivateJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedActivateJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedActivateJsonFile.targetId == 55
            assert self.failedActivateJsonFile.targetFileSize == sourceFile.fileSize

        self.failedActivateJsonFile.lock()
        assert self.failedActivateJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedActivateJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedActivateJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedActivateJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedActivateJsonFile.update({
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
        assert self.failedActivateJsonFile.targetFilePath == "data/updated.json"
        assert self.failedActivateJsonFile.targetFileName == "updated.json"
        assert self.failedActivateJsonFile.targetFileSize == 88
        assert self.failedActivateJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedActivateJsonFile.targetId == 43
        assert self.failedActivateJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedActivateJsonFile(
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
            event="failed activate file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedActivateFile_identity",
            description="instance of failed activate json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedActivateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed activate json file error_identity",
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
                FailedActivateJsonFile.__init_from_dict__(instance.to_dict()),
                FailedActivateJsonFile.__init_from_json__(instance.to_json()),
                FailedActivateJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedActivateJsonFile, FileEvent)
        assert isinstance(self.failedActivateJsonFile, FileError)
        assert isinstance(self.failedActivateJsonFile, FileStateError)
        assert isinstance(self.failedActivateJsonFile, FailedActivateFile)
        assert isinstance(self.failedActivateJsonFile, JsonFileEvent)
        assert isinstance(self.failedActivateJsonFile, JsonFileError)
        assert isinstance(self.failedActivateJsonFile, JsonFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedActivateJsonFile.set_target_from_file, self.failedActivateJsonFile.set_target_from_instance):
            self.failedActivateJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedActivateJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedActivateJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedActivateJsonFile.targetJsonIsValid == True
            assert self.failedActivateJsonFile.targetJsonRootType == "object"
            assert self.failedActivateJsonFile.targetJsonLength == 2

            checksum = self.failedActivateJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedActivateJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedActivateJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedActivateJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedActivateJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedActivateJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedActivateJsonFile, attrName, newValue)
            assert getattr(self.failedActivateJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateJsonFile, attrName, badValue)

            assert getattr(self.failedActivateJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedActivateJsonFile, attrName)
            assert getattr(self.failedActivateJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedActivateJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedActivateJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedActivateJsonFile.check_attributes_conformity() == False
            assert self.failedActivateJsonFile.to_dict() == {}
            assert str(self.failedActivateJsonFile) == "class not conform"

            setattr(self.failedActivateJsonFile, f"_{attrName}", goodValue)
            assert self.failedActivateJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedActivateJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedActivateJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedActivateJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedActivateJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedActivateJsonFile.to_dict()
        checksum = self.failedActivateJsonFile.checksum

        assert self.failedActivateJsonFile.update("not_a_dict") == False
        assert self.failedActivateJsonFile.update({"unknownKey": 1}) == False
        assert self.failedActivateJsonFile.from_dict("not_a_dict") == False
        assert self.failedActivateJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedActivateJsonFile.checksum == checksum

        with mock.patch.object(FailedActivateFile, "to_dict", return_value=False):
            assert self.failedActivateJsonFile.to_dict() == {}
        with mock.patch.object(FailedActivateFile, "from_dict", return_value=False):
            assert self.failedActivateJsonFile.from_dict(data) == False
        with mock.patch.object(FailedActivateFile, "check_attributes_conformity", return_value=False):
            assert self.failedActivateJsonFile.check_attributes_conformity() == False

        self.failedActivateJsonFile.lock()
        assert self.failedActivateJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedActivateJsonFile.from_dict(data) == False
