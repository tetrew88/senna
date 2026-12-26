"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileLocked import *

class Test_bytesConfigFileLocked_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileLocked

            attribute:
                bytesConfigFileLocked: class to test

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
        self.bytesConfigFileLocked = BytesConfigFileLocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileLocked",
            event="bytes config file locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileLocked, BytesConfigFileLocked)
        assert isinstance(self.bytesConfigFileLocked, FileStateChanged)
        assert isinstance(self.bytesConfigFileLocked, FileStateEvent)
        assert isinstance(self.bytesConfigFileLocked, ClassStateEvent)
        assert isinstance(self.bytesConfigFileLocked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLocked, ClassEvent)
        assert isinstance(self.bytesConfigFileLocked, Event)
        assert isinstance(self.bytesConfigFileLocked, MainClass)
        assert isinstance(self.bytesConfigFileLocked, Exception)

        assert self.bytesConfigFileLocked.id == 1
        assert self.bytesConfigFileLocked.stateName == "readOnly"
        assert self.bytesConfigFileLocked.oldState == "False"
        assert self.bytesConfigFileLocked.newState == "True"
        assert self.bytesConfigFileLocked.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileLocked.targetFileName == "report.bin"
        assert self.bytesConfigFileLocked.targetFileSize == 100
        assert self.bytesConfigFileLocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileLocked.targetId == 42
        assert self.bytesConfigFileLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileLocked.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileLocked.targetClassId == 10
        assert self.bytesConfigFileLocked.targetClassCode == 0x100
        assert self.bytesConfigFileLocked.eventType == "bytesConfigFileLocked"
        assert self.bytesConfigFileLocked.event == "bytes config file locked"
        assert self.bytesConfigFileLocked.classType == "BytesConfigFileLocked"
        assert self.bytesConfigFileLocked.className == "BytesConfigFileLocked"
        assert self.bytesConfigFileLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileLocked = BytesConfigFileLocked(readOnly=False)
        assert defaultFileLocked.id == 0
        assert defaultFileLocked.stateName == "readOnly"
        assert defaultFileLocked.oldState == "False"
        assert defaultFileLocked.newState == "True"
        assert defaultFileLocked.targetId == 0
        assert defaultFileLocked.targetClassUuid == ""
        assert defaultFileLocked.eventType == "bytesConfigFileStateEvent"
        assert defaultFileLocked.event == "bytes config file locked"
        assert defaultFileLocked.classType == "BytesConfigFileLocked"
        assert defaultFileLocked.className == "BytesConfigFileLocked"
        assert defaultFileLocked.isConform == True

        with self.assertRaises(BytesConfigFileLocked):
            raise defaultFileLocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileLocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileLocked
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassEvent):
            raise defaultFileLocked
        with self.assertRaises(Event):
            raise defaultFileLocked

        with self.assertRaises(TypeError):
            BytesConfigFileLocked(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileLocked.to_dict()
        createdEvent = BytesConfigFileLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesConfigFileLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileLocked.to_json()
        createdEvent = BytesConfigFileLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileLocked.id
        assert createdEvent.stateName == self.bytesConfigFileLocked.stateName
        assert createdEvent.oldState == self.bytesConfigFileLocked.oldState
        assert createdEvent.newState == self.bytesConfigFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileLocked.to_bytes()
        createdEvent = BytesConfigFileLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileLocked.id
        assert createdEvent.stateName == self.bytesConfigFileLocked.stateName
        assert createdEvent.oldState == self.bytesConfigFileLocked.oldState
        assert createdEvent.newState == self.bytesConfigFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileLocked.set_target_from_file, self.bytesConfigFileLocked.set_target_from_instance):
            self.bytesConfigFileLocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLocked.targetId == 55
            assert self.bytesConfigFileLocked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLocked.targetClassName == "CustomFile"
            assert self.bytesConfigFileLocked.targetClassId == 12
            assert self.bytesConfigFileLocked.targetClassCode == 0x120
            assert self.bytesConfigFileLocked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLocked.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileLocked.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileLocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileLocked.targetId == 55
            assert self.bytesConfigFileLocked.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileLocked.lock()
        assert self.bytesConfigFileLocked.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileLocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileLocked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileLocked.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileLocked.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileLocked.targetFileName == "updated.bin"
        assert self.bytesConfigFileLocked.targetFileSize == 88
        assert self.bytesConfigFileLocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileLocked.targetId == 43
        assert self.bytesConfigFileLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            eventType="fileStateEvent_identity",
            event="bytes config file locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLocked_identity",
            description="instance of bytes config file locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file locked event_identity",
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
                BytesConfigFileLocked.__init_from_dict__(instance.to_dict()),
                BytesConfigFileLocked.__init_from_json__(instance.to_json()),
                BytesConfigFileLocked.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesConfigFileLocked, FileEvent)
        assert isinstance(self.bytesConfigFileLocked, FileStateEvent)
        assert isinstance(self.bytesConfigFileLocked, FileStateChanged)
        assert isinstance(self.bytesConfigFileLocked, FileLocked)
        assert isinstance(self.bytesConfigFileLocked, BytesFileEvent)
        assert isinstance(self.bytesConfigFileLocked, BytesFileStateEvent)
        assert isinstance(self.bytesConfigFileLocked, BytesFileStateChanged)
        assert isinstance(self.bytesConfigFileLocked, BytesFileLocked)
        assert isinstance(self.bytesConfigFileLocked, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileLocked, ConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileLocked, ConfigFileStateChanged)
        assert isinstance(self.bytesConfigFileLocked, ConfigFileLocked)
        assert isinstance(self.bytesConfigFileLocked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLocked, BytesConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileLocked, BytesConfigFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileLocked.set_target_from_file, self.bytesConfigFileLocked.set_target_from_instance):
            self.bytesConfigFileLocked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLocked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLocked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLocked.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileLocked.targetBytesFormat == "png"
            assert self.bytesConfigFileLocked.targetBytesIsBinary == True

            checksum = self.bytesConfigFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLocked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileLocked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLocked, attrName, newValue)
            assert getattr(self.bytesConfigFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLocked, attrName, badValue)

            assert getattr(self.bytesConfigFileLocked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLocked, attrName)
            assert getattr(self.bytesConfigFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLocked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLocked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLocked.check_attributes_conformity() == False
            assert self.bytesConfigFileLocked.to_dict() == {}
            assert str(self.bytesConfigFileLocked) == "class not conform"

            setattr(self.bytesConfigFileLocked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLocked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileLocked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileLocked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLocked
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileLocked.set_target_from_file, self.bytesConfigFileLocked.set_target_from_instance):
            self.bytesConfigFileLocked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLocked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLocked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLocked.targetConfigIsValid == True
            assert self.bytesConfigFileLocked.targetConfigFormat == "bytes"
            assert self.bytesConfigFileLocked.targetConfigIsComplete == True

            checksum = self.bytesConfigFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLocked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileLocked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLocked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLocked, attrName, newValue)
            assert getattr(self.bytesConfigFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLocked, attrName, badValue)

            assert getattr(self.bytesConfigFileLocked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLocked, attrName)
            assert getattr(self.bytesConfigFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLocked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLocked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLocked.check_attributes_conformity() == False
            assert self.bytesConfigFileLocked.to_dict() == {}
            assert str(self.bytesConfigFileLocked) == "class not conform"

            setattr(self.bytesConfigFileLocked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLocked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileLocked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileLocked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLocked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileLocked.to_dict()
        checksum = self.bytesConfigFileLocked.checksum

        assert self.bytesConfigFileLocked.update("not_a_dict") == False
        assert self.bytesConfigFileLocked.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileLocked.from_dict("not_a_dict") == False
        assert self.bytesConfigFileLocked.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLocked.checksum == checksum

        with mock.patch.object(BytesFileLocked, "to_dict", return_value=False):
            assert self.bytesConfigFileLocked.to_dict() == {}
        with mock.patch.object(BytesFileLocked, "from_dict", return_value=False):
            assert self.bytesConfigFileLocked.from_dict(data) == False
        with mock.patch.object(BytesFileLocked, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileLocked.check_attributes_conformity() == False

        self.bytesConfigFileLocked.lock()
        assert self.bytesConfigFileLocked.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLocked.from_dict(data) == False