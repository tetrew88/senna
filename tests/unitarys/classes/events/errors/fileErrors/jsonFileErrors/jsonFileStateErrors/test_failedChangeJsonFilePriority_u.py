"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFilePriority import *

class Test_failedChangeJsonFilePriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeJsonFilePriority

            attribute:
                failedChangeJsonFilePriority: class to test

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
        self.failedChangeJsonFilePriority = FailedChangeJsonFilePriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="failed change json file priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeJsonFilePriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeJsonFilePriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFilePriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeJsonFilePriority, FailedChangeJsonFilePriority)
        assert isinstance(self.failedChangeJsonFilePriority, FileStateError)
        assert isinstance(self.failedChangeJsonFilePriority, ClassStateError)
        assert isinstance(self.failedChangeJsonFilePriority, ClassStateEvent)
        assert isinstance(self.failedChangeJsonFilePriority, ClassError)
        assert isinstance(self.failedChangeJsonFilePriority, JsonFileError)
        assert isinstance(self.failedChangeJsonFilePriority, JsonFileEvent)
        assert isinstance(self.failedChangeJsonFilePriority, ClassEvent)
        assert isinstance(self.failedChangeJsonFilePriority, Error)
        assert isinstance(self.failedChangeJsonFilePriority, Event)
        assert isinstance(self.failedChangeJsonFilePriority, MainClass)
        assert isinstance(self.failedChangeJsonFilePriority, Exception)

        assert self.failedChangeJsonFilePriority.id == 1
        assert self.failedChangeJsonFilePriority.stateName == "priority"
        assert self.failedChangeJsonFilePriority.oldState == "1"
        assert self.failedChangeJsonFilePriority.newState == "3"
        assert self.failedChangeJsonFilePriority.targetId == 42
        assert self.failedChangeJsonFilePriority.eventType == "jsonFileStateError"
        assert self.failedChangeJsonFilePriority.event == "failed change json file priority"
        assert self.failedChangeJsonFilePriority.eventCode == 500
        assert self.failedChangeJsonFilePriority.classType == "FailedChangeJsonFilePriority"
        assert self.failedChangeJsonFilePriority.className == "FailedChangeJsonFilePriority"
        assert self.failedChangeJsonFilePriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeJsonFilePriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "failed change json file priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeJsonFilePriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeJsonFilePriority):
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
            FailedChangeJsonFilePriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeJsonFilePriority.to_dict()
        createdError = FailedChangeJsonFilePriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeJsonFilePriority)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonFilePriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeJsonFilePriority.to_json()
        createdError = FailedChangeJsonFilePriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeJsonFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonFilePriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeJsonFilePriority.to_bytes()
        createdError = FailedChangeJsonFilePriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeJsonFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonFilePriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeJsonFilePriority.set_target_from_file, self.failedChangeJsonFilePriority.set_target_from_instance):
            self.failedChangeJsonFilePriority.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonFilePriority.targetId == 55
            assert self.failedChangeJsonFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonFilePriority.targetClassName == "CustomFile"
            assert self.failedChangeJsonFilePriority.targetClassId == 12
            assert self.failedChangeJsonFilePriority.targetClassCode == 0x120
            assert self.failedChangeJsonFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonFilePriority.targetFileName == sourceFile.fileName
            assert self.failedChangeJsonFilePriority.targetFileSize == sourceFile.fileSize
            assert self.failedChangeJsonFilePriority.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeJsonFilePriority.targetId == 55
            assert self.failedChangeJsonFilePriority.targetFileSize == sourceFile.fileSize

        self.failedChangeJsonFilePriority.lock()
        assert self.failedChangeJsonFilePriority.set_target_from_file(sourceFile) == False
        assert self.failedChangeJsonFilePriority.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeJsonFilePriority.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeJsonFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeJsonFilePriority.update({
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
        assert self.failedChangeJsonFilePriority.targetFilePath == "data/updated.json"
        assert self.failedChangeJsonFilePriority.targetFileName == "updated.json"
        assert self.failedChangeJsonFilePriority.targetFileSize == 88
        assert self.failedChangeJsonFilePriority.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeJsonFilePriority.targetId == 43
        assert self.failedChangeJsonFilePriority.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeJsonFilePriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="failed change json file priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFilePriority_identity",
            description="instance of failed change json file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFilePriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change json file priority error_identity",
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
                FailedChangeJsonFilePriority.__init_from_dict__(instance.to_dict()),
                FailedChangeJsonFilePriority.__init_from_json__(instance.to_json()),
                FailedChangeJsonFilePriority.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeJsonFilePriority, FileEvent)
        assert isinstance(self.failedChangeJsonFilePriority, FileError)
        assert isinstance(self.failedChangeJsonFilePriority, FileStateError)
        assert isinstance(self.failedChangeJsonFilePriority, FailedChangeFilePriority)
        assert isinstance(self.failedChangeJsonFilePriority, JsonFileEvent)
        assert isinstance(self.failedChangeJsonFilePriority, JsonFileError)
        assert isinstance(self.failedChangeJsonFilePriority, JsonFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeJsonFilePriority.set_target_from_file, self.failedChangeJsonFilePriority.set_target_from_instance):
            self.failedChangeJsonFilePriority.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonFilePriority.targetJsonIsValid == True
            assert self.failedChangeJsonFilePriority.targetJsonRootType == "object"
            assert self.failedChangeJsonFilePriority.targetJsonLength == 2

            checksum = self.failedChangeJsonFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeJsonFilePriority.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedChangeJsonFilePriority()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFilePriority(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedChangeJsonFilePriority, attrName, newValue)
            assert getattr(self.failedChangeJsonFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeJsonFilePriority, attrName, badValue)

            assert getattr(self.failedChangeJsonFilePriority, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeJsonFilePriority, attrName)
            assert getattr(self.failedChangeJsonFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeJsonFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeJsonFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeJsonFilePriority.check_attributes_conformity() == False
            assert self.failedChangeJsonFilePriority.to_dict() == {}
            assert str(self.failedChangeJsonFilePriority) == "class not conform"

            setattr(self.failedChangeJsonFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeJsonFilePriority.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedChangeJsonFilePriority.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedChangeJsonFilePriority.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedChangeJsonFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeJsonFilePriority
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedChangeJsonFilePriority.to_dict()
        checksum = self.failedChangeJsonFilePriority.checksum

        assert self.failedChangeJsonFilePriority.update("not_a_dict") == False
        assert self.failedChangeJsonFilePriority.update({"unknownKey": 1}) == False
        assert self.failedChangeJsonFilePriority.from_dict("not_a_dict") == False
        assert self.failedChangeJsonFilePriority.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedChangeJsonFilePriority.checksum == checksum

        with mock.patch.object(FailedChangeFilePriority, "to_dict", return_value=False):
            assert self.failedChangeJsonFilePriority.to_dict() == {}
        with mock.patch.object(FailedChangeFilePriority, "from_dict", return_value=False):
            assert self.failedChangeJsonFilePriority.from_dict(data) == False
        with mock.patch.object(FailedChangeFilePriority, "check_attributes_conformity", return_value=False):
            assert self.failedChangeJsonFilePriority.check_attributes_conformity() == False

        self.failedChangeJsonFilePriority.lock()
        assert self.failedChangeJsonFilePriority.update({"targetJsonIsValid": False}) == False
        assert self.failedChangeJsonFilePriority.from_dict(data) == False
