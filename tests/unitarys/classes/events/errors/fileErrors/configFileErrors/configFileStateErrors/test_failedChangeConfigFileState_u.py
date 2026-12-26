"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFileState import *

class Test_failedChangeConfigFileState_u(unittest.TestCase):
    """
        testing class of the FailedChangeConfigFileState

            attribute:
                failedChangeConfigFileState: class to test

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
        self.failedChangeConfigFileState = FailedChangeConfigFileState(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileStateError",
            event="failed change config file state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeConfigFileState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeConfigFileState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFileStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeConfigFileState, FailedChangeConfigFileState)
        assert isinstance(self.failedChangeConfigFileState, FileStateError)
        assert isinstance(self.failedChangeConfigFileState, ClassStateError)
        assert isinstance(self.failedChangeConfigFileState, ClassStateEvent)
        assert isinstance(self.failedChangeConfigFileState, ClassError)
        assert isinstance(self.failedChangeConfigFileState, ConfigFileError)
        assert isinstance(self.failedChangeConfigFileState, ConfigFileEvent)
        assert isinstance(self.failedChangeConfigFileState, ClassEvent)
        assert isinstance(self.failedChangeConfigFileState, Error)
        assert isinstance(self.failedChangeConfigFileState, Event)
        assert isinstance(self.failedChangeConfigFileState, MainClass)
        assert isinstance(self.failedChangeConfigFileState, Exception)

        assert self.failedChangeConfigFileState.id == 1
        assert self.failedChangeConfigFileState.stateName == "isActive"
        assert self.failedChangeConfigFileState.oldState == "True"
        assert self.failedChangeConfigFileState.newState == "False"
        assert self.failedChangeConfigFileState.targetId == 42
        assert self.failedChangeConfigFileState.eventType == "configFileStateError"
        assert self.failedChangeConfigFileState.event == "failed change config file state"
        assert self.failedChangeConfigFileState.eventCode == 500
        assert self.failedChangeConfigFileState.classType == "FailedChangeConfigFileState"
        assert self.failedChangeConfigFileState.className == "FailedChangeConfigFileState"
        assert self.failedChangeConfigFileState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeConfigFileState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStateError"
        assert defaultErr.event == "failed change config file state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeConfigFileState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeConfigFileState):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeConfigFileState.to_dict()
        createdError = FailedChangeConfigFileState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeConfigFileState)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeConfigFileState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeConfigFileState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeConfigFileState.to_json()
        createdError = FailedChangeConfigFileState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeConfigFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeConfigFileState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeConfigFileState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeConfigFileState.to_bytes()
        createdError = FailedChangeConfigFileState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeConfigFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeConfigFileState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeConfigFileState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedChangeConfigFileState.set_target_from_file, self.failedChangeConfigFileState.set_target_from_instance):
            self.failedChangeConfigFileState.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeConfigFileState.targetId == 55
            assert self.failedChangeConfigFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeConfigFileState.targetClassName == "CustomFile"
            assert self.failedChangeConfigFileState.targetClassId == 12
            assert self.failedChangeConfigFileState.targetClassCode == 0x120
            assert self.failedChangeConfigFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeConfigFileState.targetFileName == sourceFile.fileName
            assert self.failedChangeConfigFileState.targetFileSize == sourceFile.fileSize
            assert self.failedChangeConfigFileState.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeConfigFileState.targetId == 55
            assert self.failedChangeConfigFileState.targetFileSize == sourceFile.fileSize

        self.failedChangeConfigFileState.lock()
        assert self.failedChangeConfigFileState.set_target_from_file(sourceFile) == False
        assert self.failedChangeConfigFileState.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeConfigFileState.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeConfigFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeConfigFileState.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedChangeConfigFileState.targetFilePath == "data/updated.toml"
        assert self.failedChangeConfigFileState.targetFileName == "updated.toml"
        assert self.failedChangeConfigFileState.targetFileSize == 88
        assert self.failedChangeConfigFileState.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeConfigFileState.targetId == 43
        assert self.failedChangeConfigFileState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeConfigFileState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="fileStateError_identity",
            event="failed change config file state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFileState_identity",
            description="instance of failed change config file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFileState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change config file state error_identity",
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
                FailedChangeConfigFileState.__init_from_dict__(instance.to_dict()),
                FailedChangeConfigFileState.__init_from_json__(instance.to_json()),
                FailedChangeConfigFileState.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedChangeConfigFileState, FileEvent)
        assert isinstance(self.failedChangeConfigFileState, FileError)
        assert isinstance(self.failedChangeConfigFileState, FileStateError)
        assert isinstance(self.failedChangeConfigFileState, FailedChangeFileState)
        assert isinstance(self.failedChangeConfigFileState, ConfigFileEvent)
        assert isinstance(self.failedChangeConfigFileState, ConfigFileError)
        assert isinstance(self.failedChangeConfigFileState, ConfigFileStateError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeConfigFileState.set_target_from_file, self.failedChangeConfigFileState.set_target_from_instance):
            self.failedChangeConfigFileState.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeConfigFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeConfigFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeConfigFileState.targetConfigIsValid == True
            assert self.failedChangeConfigFileState.targetConfigFormat == "toml"
            assert self.failedChangeConfigFileState.targetConfigIsComplete == True

            checksum = self.failedChangeConfigFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeConfigFileState.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedChangeConfigFileState()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFileState(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedChangeConfigFileState, attrName, newValue)
            assert getattr(self.failedChangeConfigFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeConfigFileState, attrName, badValue)

            assert getattr(self.failedChangeConfigFileState, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeConfigFileState, attrName)
            assert getattr(self.failedChangeConfigFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeConfigFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeConfigFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeConfigFileState.check_attributes_conformity() == False
            assert self.failedChangeConfigFileState.to_dict() == {}
            assert str(self.failedChangeConfigFileState) == "class not conform"

            setattr(self.failedChangeConfigFileState, f"_{attrName}", goodValue)
            assert self.failedChangeConfigFileState.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedChangeConfigFileState.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedChangeConfigFileState.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedChangeConfigFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeConfigFileState
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedChangeConfigFileState.to_dict()
        checksum = self.failedChangeConfigFileState.checksum

        assert self.failedChangeConfigFileState.update("not_a_dict") == False
        assert self.failedChangeConfigFileState.update({"unknownKey": 1}) == False
        assert self.failedChangeConfigFileState.from_dict("not_a_dict") == False
        assert self.failedChangeConfigFileState.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedChangeConfigFileState.checksum == checksum

        with mock.patch.object(FailedChangeFileState, "to_dict", return_value=False):
            assert self.failedChangeConfigFileState.to_dict() == {}
        with mock.patch.object(FailedChangeFileState, "from_dict", return_value=False):
            assert self.failedChangeConfigFileState.from_dict(data) == False
        with mock.patch.object(FailedChangeFileState, "check_attributes_conformity", return_value=False):
            assert self.failedChangeConfigFileState.check_attributes_conformity() == False

        self.failedChangeConfigFileState.lock()
        assert self.failedChangeConfigFileState.update({"targetConfigIsValid": False}) == False
        assert self.failedChangeConfigFileState.from_dict(data) == False