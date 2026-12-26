"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileValidity import *

class Test_failedCheckJsonFileValidity_u(unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileValidity

            attribute:
                failedCheckJsonFileValidity: class to test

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
        self.failedCheckJsonFileValidity = FailedCheckJsonFileValidity(
            id=1,
            accessorName="testAccessor",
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
            eventType="jsonFileInformationError",
            event="failed check json file validity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckJsonFileValidity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckJsonFileValidity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileSymlinkTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckJsonFileValidity, FailedCheckJsonFileValidity)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileInformationError)
        assert isinstance(self.failedCheckJsonFileValidity, FileAccessError)
        assert isinstance(self.failedCheckJsonFileValidity, ClassAccessError)
        assert isinstance(self.failedCheckJsonFileValidity, ClassAccessEvent)
        assert isinstance(self.failedCheckJsonFileValidity, ClassError)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileError)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileEvent)
        assert isinstance(self.failedCheckJsonFileValidity, ClassEvent)
        assert isinstance(self.failedCheckJsonFileValidity, Error)
        assert isinstance(self.failedCheckJsonFileValidity, Event)
        assert isinstance(self.failedCheckJsonFileValidity, MainClass)
        assert isinstance(self.failedCheckJsonFileValidity, Exception)

        assert self.failedCheckJsonFileValidity.id == 1
        assert self.failedCheckJsonFileValidity.accessorName == "testAccessor"
        assert self.failedCheckJsonFileValidity.accessType == "check"
        assert self.failedCheckJsonFileValidity.targetId == 42
        assert self.failedCheckJsonFileValidity.eventType == "jsonFileInformationError"
        assert self.failedCheckJsonFileValidity.event == "failed check json file validity"
        assert self.failedCheckJsonFileValidity.eventCode == 500
        assert self.failedCheckJsonFileValidity.classType == "FailedCheckJsonFileValidity"
        assert self.failedCheckJsonFileValidity.className == "FailedCheckJsonFileValidity"
        assert self.failedCheckJsonFileValidity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckJsonFileValidity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileInformationError"
        assert defaultErr.event == "failed check json file validity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckJsonFileValidity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckJsonFileValidity):
            raise defaultErr
        with self.assertRaises(JsonFileInformationError):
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
            FailedCheckJsonFileValidity(accessorName=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity(accessType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckJsonFileValidity.to_dict()
        createdError = FailedCheckJsonFileValidity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckJsonFileValidity)
        assert isinstance(createdError, JsonFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "check"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileValidity.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckJsonFileValidity.to_json()
        createdError = FailedCheckJsonFileValidity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckJsonFileValidity)
        assert isinstance(createdError, JsonFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileValidity.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckJsonFileValidity.to_bytes()
        createdError = FailedCheckJsonFileValidity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckJsonFileValidity)
        assert isinstance(createdError, JsonFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "jsonFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckJsonFileValidity.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckJsonFileValidity.set_target_from_file, self.failedCheckJsonFileValidity.set_target_from_instance):
            self.failedCheckJsonFileValidity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonFileValidity.targetId == 55
            assert self.failedCheckJsonFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonFileValidity.targetClassName == "CustomFile"
            assert self.failedCheckJsonFileValidity.targetClassId == 12
            assert self.failedCheckJsonFileValidity.targetClassCode == 0x120
            assert self.failedCheckJsonFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonFileValidity.targetFileName == sourceFile.fileName
            assert self.failedCheckJsonFileValidity.targetFileSize == sourceFile.fileSize
            assert self.failedCheckJsonFileValidity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckJsonFileValidity.targetId == 55
            assert self.failedCheckJsonFileValidity.targetFileSize == sourceFile.fileSize

        self.failedCheckJsonFileValidity.lock()
        assert self.failedCheckJsonFileValidity.set_target_from_file(sourceFile) == False
        assert self.failedCheckJsonFileValidity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckJsonFileValidity.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckJsonFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckJsonFileValidity.update({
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
        assert self.failedCheckJsonFileValidity.targetFilePath == "data/updated.json"
        assert self.failedCheckJsonFileValidity.targetFileName == "updated.json"
        assert self.failedCheckJsonFileValidity.targetFileSize == 88
        assert self.failedCheckJsonFileValidity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckJsonFileValidity.targetId == 43
        assert self.failedCheckJsonFileValidity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckJsonFileValidity(
            accessorName="_identity",
            accessType="check_identity",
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
            eventType="fileInformationError_identity",
            event="failed check json file validity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileSymlink_identity",
            description="instance of failed check json file validity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileSymlink_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check json file validity error_identity",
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
                FailedCheckJsonFileValidity.__init_from_dict__(instance.to_dict()),
                FailedCheckJsonFileValidity.__init_from_json__(instance.to_json()),
                FailedCheckJsonFileValidity.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckJsonFileValidity, FileEvent)
        assert isinstance(self.failedCheckJsonFileValidity, FileError)
        assert isinstance(self.failedCheckJsonFileValidity, FileAccessError)
        assert isinstance(self.failedCheckJsonFileValidity, FileInformationError)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileEvent)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileError)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileAccessError)
        assert isinstance(self.failedCheckJsonFileValidity, JsonFileInformationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCheckJsonFileValidity.set_target_from_file, self.failedCheckJsonFileValidity.set_target_from_instance):
            self.failedCheckJsonFileValidity.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckJsonFileValidity.targetClassUuid == sourceFile.uuid
            assert self.failedCheckJsonFileValidity.targetFilePath == sourceFile.filePath
            assert self.failedCheckJsonFileValidity.targetJsonIsValid == True
            assert self.failedCheckJsonFileValidity.targetJsonRootType == "object"
            assert self.failedCheckJsonFileValidity.targetJsonLength == 2

            checksum = self.failedCheckJsonFileValidity.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckJsonFileValidity.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedCheckJsonFileValidity()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedCheckJsonFileValidity(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedCheckJsonFileValidity, attrName, newValue)
            assert getattr(self.failedCheckJsonFileValidity, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckJsonFileValidity, attrName, badValue)

            assert getattr(self.failedCheckJsonFileValidity, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckJsonFileValidity, attrName)
            assert getattr(self.failedCheckJsonFileValidity, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckJsonFileValidity, f"_{attrName}", badValue)
            assert getattr(self.failedCheckJsonFileValidity, f"check_{attrName}_conformity")() == False
            assert self.failedCheckJsonFileValidity.check_attributes_conformity() == False
            assert self.failedCheckJsonFileValidity.to_dict() == {}
            assert str(self.failedCheckJsonFileValidity) == "class not conform"

            setattr(self.failedCheckJsonFileValidity, f"_{attrName}", goodValue)
            assert self.failedCheckJsonFileValidity.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedCheckJsonFileValidity.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedCheckJsonFileValidity.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedCheckJsonFileValidity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckJsonFileValidity
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)
