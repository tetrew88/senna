"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFilePriority import *

class Test_failedChangeConfigFilePriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeConfigFilePriority

            attribute:
                failedChangeConfigFilePriority: class to test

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
        self.failedChangeConfigFilePriority = FailedChangeConfigFilePriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="failed change config file priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeConfigFilePriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeConfigFilePriority",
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
        assert isinstance(self.failedChangeConfigFilePriority, FailedChangeConfigFilePriority)
        assert isinstance(self.failedChangeConfigFilePriority, FileStateError)
        assert isinstance(self.failedChangeConfigFilePriority, ClassStateError)
        assert isinstance(self.failedChangeConfigFilePriority, ClassStateEvent)
        assert isinstance(self.failedChangeConfigFilePriority, ClassError)
        assert isinstance(self.failedChangeConfigFilePriority, ConfigFileError)
        assert isinstance(self.failedChangeConfigFilePriority, ConfigFileEvent)
        assert isinstance(self.failedChangeConfigFilePriority, ClassEvent)
        assert isinstance(self.failedChangeConfigFilePriority, Error)
        assert isinstance(self.failedChangeConfigFilePriority, Event)
        assert isinstance(self.failedChangeConfigFilePriority, MainClass)
        assert isinstance(self.failedChangeConfigFilePriority, Exception)

        assert self.failedChangeConfigFilePriority.id == 1
        assert self.failedChangeConfigFilePriority.stateName == "priority"
        assert self.failedChangeConfigFilePriority.oldState == "1"
        assert self.failedChangeConfigFilePriority.newState == "3"
        assert self.failedChangeConfigFilePriority.targetId == 42
        assert self.failedChangeConfigFilePriority.eventType == "configFileStateError"
        assert self.failedChangeConfigFilePriority.event == "failed change config file priority"
        assert self.failedChangeConfigFilePriority.eventCode == 500
        assert self.failedChangeConfigFilePriority.classType == "FailedChangeConfigFilePriority"
        assert self.failedChangeConfigFilePriority.className == "FailedChangeConfigFilePriority"
        assert self.failedChangeConfigFilePriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeConfigFilePriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStateError"
        assert defaultErr.event == "failed change config file priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeConfigFilePriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeConfigFilePriority):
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
            FailedChangeConfigFilePriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeConfigFilePriority.to_dict()
        createdError = FailedChangeConfigFilePriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeConfigFilePriority)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeConfigFilePriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeConfigFilePriority.to_json()
        createdError = FailedChangeConfigFilePriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeConfigFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeConfigFilePriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeConfigFilePriority.to_bytes()
        createdError = FailedChangeConfigFilePriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeConfigFilePriority)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeConfigFilePriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeConfigFilePriority.set_target_from_file, self.failedChangeConfigFilePriority.set_target_from_instance):
            self.failedChangeConfigFilePriority.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeConfigFilePriority.targetId == 55
            assert self.failedChangeConfigFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeConfigFilePriority.targetClassName == "CustomFile"
            assert self.failedChangeConfigFilePriority.targetClassId == 12
            assert self.failedChangeConfigFilePriority.targetClassCode == 0x120
            assert self.failedChangeConfigFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeConfigFilePriority.targetFileName == sourceFile.fileName
            assert self.failedChangeConfigFilePriority.targetFileSize == sourceFile.fileSize
            assert self.failedChangeConfigFilePriority.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeConfigFilePriority.targetId == 55
            assert self.failedChangeConfigFilePriority.targetFileSize == sourceFile.fileSize

        self.failedChangeConfigFilePriority.lock()
        assert self.failedChangeConfigFilePriority.set_target_from_file(sourceFile) == False
        assert self.failedChangeConfigFilePriority.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeConfigFilePriority.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeConfigFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeConfigFilePriority.update({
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
        assert self.failedChangeConfigFilePriority.targetFilePath == "data/updated.toml"
        assert self.failedChangeConfigFilePriority.targetFileName == "updated.toml"
        assert self.failedChangeConfigFilePriority.targetFileSize == 88
        assert self.failedChangeConfigFilePriority.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeConfigFilePriority.targetId == 43
        assert self.failedChangeConfigFilePriority.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeConfigFilePriority(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="failed change config file priority_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFilePriority_identity",
            description="instance of failed change config file priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFilePriority_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change config file priority error_identity",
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
                FailedChangeConfigFilePriority.__init_from_dict__(instance.to_dict()),
                FailedChangeConfigFilePriority.__init_from_json__(instance.to_json()),
                FailedChangeConfigFilePriority.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeConfigFilePriority, FileEvent)
        assert isinstance(self.failedChangeConfigFilePriority, FileError)
        assert isinstance(self.failedChangeConfigFilePriority, FileStateError)
        assert isinstance(self.failedChangeConfigFilePriority, FailedChangeFilePriority)
        assert isinstance(self.failedChangeConfigFilePriority, ConfigFileEvent)
        assert isinstance(self.failedChangeConfigFilePriority, ConfigFileError)
        assert isinstance(self.failedChangeConfigFilePriority, ConfigFileStateError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeConfigFilePriority.set_target_from_file, self.failedChangeConfigFilePriority.set_target_from_instance):
            self.failedChangeConfigFilePriority.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeConfigFilePriority.targetClassUuid == sourceFile.uuid
            assert self.failedChangeConfigFilePriority.targetFilePath == sourceFile.filePath
            assert self.failedChangeConfigFilePriority.targetConfigIsValid == True
            assert self.failedChangeConfigFilePriority.targetConfigFormat == "toml"
            assert self.failedChangeConfigFilePriority.targetConfigIsComplete == True

            checksum = self.failedChangeConfigFilePriority.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeConfigFilePriority.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedChangeConfigFilePriority()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeConfigFilePriority(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedChangeConfigFilePriority, attrName, newValue)
            assert getattr(self.failedChangeConfigFilePriority, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeConfigFilePriority, attrName, badValue)

            assert getattr(self.failedChangeConfigFilePriority, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeConfigFilePriority, attrName)
            assert getattr(self.failedChangeConfigFilePriority, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeConfigFilePriority, f"_{attrName}", badValue)
            assert getattr(self.failedChangeConfigFilePriority, f"check_{attrName}_conformity")() == False
            assert self.failedChangeConfigFilePriority.check_attributes_conformity() == False
            assert self.failedChangeConfigFilePriority.to_dict() == {}
            assert str(self.failedChangeConfigFilePriority) == "class not conform"

            setattr(self.failedChangeConfigFilePriority, f"_{attrName}", goodValue)
            assert self.failedChangeConfigFilePriority.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedChangeConfigFilePriority.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedChangeConfigFilePriority.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedChangeConfigFilePriority(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeConfigFilePriority
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedChangeConfigFilePriority.to_dict()
        checksum = self.failedChangeConfigFilePriority.checksum

        assert self.failedChangeConfigFilePriority.update("not_a_dict") == False
        assert self.failedChangeConfigFilePriority.update({"unknownKey": 1}) == False
        assert self.failedChangeConfigFilePriority.from_dict("not_a_dict") == False
        assert self.failedChangeConfigFilePriority.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedChangeConfigFilePriority.checksum == checksum

        with mock.patch.object(FailedChangeFilePriority, "to_dict", return_value=False):
            assert self.failedChangeConfigFilePriority.to_dict() == {}
        with mock.patch.object(FailedChangeFilePriority, "from_dict", return_value=False):
            assert self.failedChangeConfigFilePriority.from_dict(data) == False
        with mock.patch.object(FailedChangeFilePriority, "check_attributes_conformity", return_value=False):
            assert self.failedChangeConfigFilePriority.check_attributes_conformity() == False

        self.failedChangeConfigFilePriority.lock()
        assert self.failedChangeConfigFilePriority.update({"targetConfigIsValid": False}) == False
        assert self.failedChangeConfigFilePriority.from_dict(data) == False