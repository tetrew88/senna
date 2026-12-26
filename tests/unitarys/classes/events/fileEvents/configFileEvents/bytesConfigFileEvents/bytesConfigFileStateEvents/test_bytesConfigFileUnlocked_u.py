"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileUnlocked import *

class Test_bytesConfigFileUnlocked_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileUnlocked

            attribute:
                bytesConfigFileUnlocked: class to test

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
        self.bytesConfigFileUnlocked = BytesConfigFileUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="bytesConfigFileUnlocked",
            event="bytes config file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileUnlocked, BytesConfigFileUnlocked)
        assert isinstance(self.bytesConfigFileUnlocked, FileStateChanged)
        assert isinstance(self.bytesConfigFileUnlocked, FileStateEvent)
        assert isinstance(self.bytesConfigFileUnlocked, ClassStateEvent)
        assert isinstance(self.bytesConfigFileUnlocked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileUnlocked, ClassEvent)
        assert isinstance(self.bytesConfigFileUnlocked, Event)
        assert isinstance(self.bytesConfigFileUnlocked, MainClass)
        assert isinstance(self.bytesConfigFileUnlocked, Exception)

        assert self.bytesConfigFileUnlocked.id == 1
        assert self.bytesConfigFileUnlocked.stateName == "readOnly"
        assert self.bytesConfigFileUnlocked.oldState == "True"
        assert self.bytesConfigFileUnlocked.newState == "False"
        assert self.bytesConfigFileUnlocked.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileUnlocked.targetFileName == "report.bin"
        assert self.bytesConfigFileUnlocked.targetFileSize == 100
        assert self.bytesConfigFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileUnlocked.targetId == 42
        assert self.bytesConfigFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileUnlocked.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileUnlocked.targetClassId == 10
        assert self.bytesConfigFileUnlocked.targetClassCode == 0x100
        assert self.bytesConfigFileUnlocked.eventType == "bytesConfigFileUnlocked"
        assert self.bytesConfigFileUnlocked.event == "bytes config file unlocked"
        assert self.bytesConfigFileUnlocked.classType == "BytesConfigFileUnlocked"
        assert self.bytesConfigFileUnlocked.className == "BytesConfigFileUnlocked"
        assert self.bytesConfigFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = BytesConfigFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "bytesConfigFileStateEvent"
        assert defaultFileUnlocked.event == "bytes config file unlocked"
        assert defaultFileUnlocked.classType == "BytesConfigFileUnlocked"
        assert defaultFileUnlocked.className == "BytesConfigFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(BytesConfigFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileUnlocked.to_dict()
        createdEvent = BytesConfigFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileUnlocked)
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
        assert createdEvent.eventType == "bytesConfigFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileUnlocked.to_json()
        createdEvent = BytesConfigFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileUnlocked.id
        assert createdEvent.stateName == self.bytesConfigFileUnlocked.stateName
        assert createdEvent.oldState == self.bytesConfigFileUnlocked.oldState
        assert createdEvent.newState == self.bytesConfigFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileUnlocked.to_bytes()
        createdEvent = BytesConfigFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileUnlocked.id
        assert createdEvent.stateName == self.bytesConfigFileUnlocked.stateName
        assert createdEvent.oldState == self.bytesConfigFileUnlocked.oldState
        assert createdEvent.newState == self.bytesConfigFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileUnlocked.set_target_from_file, self.bytesConfigFileUnlocked.set_target_from_instance):
            self.bytesConfigFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUnlocked.targetId == 55
            assert self.bytesConfigFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUnlocked.targetClassName == "CustomFile"
            assert self.bytesConfigFileUnlocked.targetClassId == 12
            assert self.bytesConfigFileUnlocked.targetClassCode == 0x120
            assert self.bytesConfigFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUnlocked.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileUnlocked.targetId == 55
            assert self.bytesConfigFileUnlocked.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileUnlocked.lock()
        assert self.bytesConfigFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileUnlocked.update({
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
        assert self.bytesConfigFileUnlocked.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileUnlocked.targetFileName == "updated.bin"
        assert self.bytesConfigFileUnlocked.targetFileSize == 88
        assert self.bytesConfigFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileUnlocked.targetId == 43
        assert self.bytesConfigFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="bytes config file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of bytes config file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file unlocked event_identity",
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
                BytesConfigFileUnlocked.__init_from_dict__(instance.to_dict()),
                BytesConfigFileUnlocked.__init_from_json__(instance.to_json()),
                BytesConfigFileUnlocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileUnlocked, FileEvent)
        assert isinstance(self.bytesConfigFileUnlocked, FileStateEvent)
        assert isinstance(self.bytesConfigFileUnlocked, FileStateChanged)
        assert isinstance(self.bytesConfigFileUnlocked, FileUnlocked)
        assert isinstance(self.bytesConfigFileUnlocked, BytesFileEvent)
        assert isinstance(self.bytesConfigFileUnlocked, BytesFileStateEvent)
        assert isinstance(self.bytesConfigFileUnlocked, BytesFileStateChanged)
        assert isinstance(self.bytesConfigFileUnlocked, BytesFileUnlocked)
        assert isinstance(self.bytesConfigFileUnlocked, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileUnlocked, ConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileUnlocked, ConfigFileStateChanged)
        assert isinstance(self.bytesConfigFileUnlocked, ConfigFileUnlocked)
        assert isinstance(self.bytesConfigFileUnlocked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileUnlocked, BytesConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileUnlocked, BytesConfigFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileUnlocked.set_target_from_file, self.bytesConfigFileUnlocked.set_target_from_instance):
            self.bytesConfigFileUnlocked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUnlocked.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileUnlocked.targetBytesFormat == "png"
            assert self.bytesConfigFileUnlocked.targetBytesIsBinary == True

            checksum = self.bytesConfigFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileUnlocked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileUnlocked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileUnlocked, attrName, newValue)
            assert getattr(self.bytesConfigFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileUnlocked, attrName, badValue)

            assert getattr(self.bytesConfigFileUnlocked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileUnlocked, attrName)
            assert getattr(self.bytesConfigFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileUnlocked.check_attributes_conformity() == False
            assert self.bytesConfigFileUnlocked.to_dict() == {}
            assert str(self.bytesConfigFileUnlocked) == "class not conform"

            setattr(self.bytesConfigFileUnlocked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileUnlocked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileUnlocked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileUnlocked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileUnlocked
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

        for setTarget in (self.bytesConfigFileUnlocked.set_target_from_file, self.bytesConfigFileUnlocked.set_target_from_instance):
            self.bytesConfigFileUnlocked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUnlocked.targetConfigIsValid == True
            assert self.bytesConfigFileUnlocked.targetConfigFormat == "bytes"
            assert self.bytesConfigFileUnlocked.targetConfigIsComplete == True

            checksum = self.bytesConfigFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileUnlocked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileUnlocked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUnlocked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileUnlocked, attrName, newValue)
            assert getattr(self.bytesConfigFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileUnlocked, attrName, badValue)

            assert getattr(self.bytesConfigFileUnlocked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileUnlocked, attrName)
            assert getattr(self.bytesConfigFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileUnlocked.check_attributes_conformity() == False
            assert self.bytesConfigFileUnlocked.to_dict() == {}
            assert str(self.bytesConfigFileUnlocked) == "class not conform"

            setattr(self.bytesConfigFileUnlocked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileUnlocked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileUnlocked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileUnlocked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileUnlocked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileUnlocked.to_dict()
        checksum = self.bytesConfigFileUnlocked.checksum

        assert self.bytesConfigFileUnlocked.update("not_a_dict") == False
        assert self.bytesConfigFileUnlocked.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileUnlocked.from_dict("not_a_dict") == False
        assert self.bytesConfigFileUnlocked.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileUnlocked.checksum == checksum

        with mock.patch.object(BytesFileUnlocked, "to_dict", return_value=False):
            assert self.bytesConfigFileUnlocked.to_dict() == {}
        with mock.patch.object(BytesFileUnlocked, "from_dict", return_value=False):
            assert self.bytesConfigFileUnlocked.from_dict(data) == False
        with mock.patch.object(BytesFileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileUnlocked.check_attributes_conformity() == False

        self.bytesConfigFileUnlocked.lock()
        assert self.bytesConfigFileUnlocked.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileUnlocked.from_dict(data) == False