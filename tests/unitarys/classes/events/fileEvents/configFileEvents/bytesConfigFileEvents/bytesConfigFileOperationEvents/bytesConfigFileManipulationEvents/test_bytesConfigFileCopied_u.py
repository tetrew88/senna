"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileCopied import *

class Test_bytesConfigFileCopied_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileCopied

            attribute:
                bytesConfigFileCopied: class to test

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
        self.bytesConfigFileCopied = BytesConfigFileCopied(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="copy",
            destinationPath="data/archive/report.bin",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileManipulationEvent",
            event="bytes config file copied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileCopied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileCopied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCopiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileCopied, BytesConfigFileCopied)
        assert isinstance(self.bytesConfigFileCopied, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileCopied, FileOperationEvent)
        assert isinstance(self.bytesConfigFileCopied, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileCopied, ClassEvent)
        assert isinstance(self.bytesConfigFileCopied, Event)
        assert isinstance(self.bytesConfigFileCopied, MainClass)
        assert isinstance(self.bytesConfigFileCopied, Exception)

        assert self.bytesConfigFileCopied.id == 1
        assert self.bytesConfigFileCopied.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileCopied.fileAction == "copy"
        assert self.bytesConfigFileCopied.destinationPath == "data/archive/report.bin"
        assert self.bytesConfigFileCopied.targetFileSize == 100
        assert self.bytesConfigFileCopied.targetFileName == "report.bin"
        assert self.bytesConfigFileCopied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileCopied.targetId == 42
        assert self.bytesConfigFileCopied.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileCopied.eventType == "bytesConfigFileManipulationEvent"
        assert self.bytesConfigFileCopied.event == "bytes config file copied"
        assert self.bytesConfigFileCopied.classType == "BytesConfigFileCopied"
        assert self.bytesConfigFileCopied.className == "BytesConfigFileCopied"
        assert self.bytesConfigFileCopied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileCopied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "copy"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileManipulationEvent"
        assert defaultEvt.event == "bytes config file copied"
        assert defaultEvt.classType == "BytesConfigFileCopied"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileCopied):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileCopied.to_dict()
        createdEvent = BytesConfigFileCopied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCopied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCopied.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileCopied.to_json()
        createdEvent = BytesConfigFileCopied.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCopied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCopied.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileCopied.to_bytes()
        createdEvent = BytesConfigFileCopied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCopied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCopied.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileCopied.set_target_from_file, self.bytesConfigFileCopied.set_target_from_instance):
            self.bytesConfigFileCopied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCopied.targetId == 55
            assert self.bytesConfigFileCopied.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCopied.targetClassName == "CustomFile"
            assert self.bytesConfigFileCopied.targetClassId == 12
            assert self.bytesConfigFileCopied.targetClassCode == 0x120
            assert self.bytesConfigFileCopied.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileCopied.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCopied.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileCopied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileCopied.lock()
        assert self.bytesConfigFileCopied.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileCopied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileCopied.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileCopied.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileCopied.targetFileSize == 88
        assert self.bytesConfigFileCopied.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileCopied.targetFileName == "updated.bin"
        assert self.bytesConfigFileCopied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileCopied.targetId == 43
        assert self.bytesConfigFileCopied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileCopied(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="bytes config file copied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCopied_identity",
            description="instance of bytes config file copied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCopied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file copied event_identity",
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
                BytesConfigFileCopied.__init_from_dict__(instance.to_dict()),
                BytesConfigFileCopied.__init_from_json__(instance.to_json()),
                BytesConfigFileCopied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileCopied, FileEvent)
        assert isinstance(self.bytesConfigFileCopied, FileOperationEvent)
        assert isinstance(self.bytesConfigFileCopied, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileCopied, FileCopied)
        assert isinstance(self.bytesConfigFileCopied, BytesFileEvent)
        assert isinstance(self.bytesConfigFileCopied, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileCopied, BytesFileManipulationEvent)
        assert isinstance(self.bytesConfigFileCopied, BytesFileCopied)
        assert isinstance(self.bytesConfigFileCopied, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileCopied, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileCopied, ConfigFileManipulationEvent)
        assert isinstance(self.bytesConfigFileCopied, ConfigFileCopied)
        assert isinstance(self.bytesConfigFileCopied, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileCopied, BytesConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileCopied, BytesConfigFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileCopied.set_target_from_file, self.bytesConfigFileCopied.set_target_from_instance):
            self.bytesConfigFileCopied.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCopied.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCopied.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCopied.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileCopied.targetBytesFormat == "png"
            assert self.bytesConfigFileCopied.targetBytesIsBinary == True

            checksum = self.bytesConfigFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileCopied.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileCopied()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileCopied, attrName, newValue)
            assert getattr(self.bytesConfigFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileCopied, attrName, badValue)

            assert getattr(self.bytesConfigFileCopied, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileCopied, attrName)
            assert getattr(self.bytesConfigFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileCopied, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileCopied, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileCopied.check_attributes_conformity() == False
            assert self.bytesConfigFileCopied.to_dict() == {}
            assert str(self.bytesConfigFileCopied) == "class not conform"

            setattr(self.bytesConfigFileCopied, f"_{attrName}", goodValue)
            assert self.bytesConfigFileCopied.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileCopied.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileCopied.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileCopied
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

        for setTarget in (self.bytesConfigFileCopied.set_target_from_file, self.bytesConfigFileCopied.set_target_from_instance):
            self.bytesConfigFileCopied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCopied.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCopied.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCopied.targetConfigIsValid == True
            assert self.bytesConfigFileCopied.targetConfigFormat == "bytes"
            assert self.bytesConfigFileCopied.targetConfigIsComplete == True

            checksum = self.bytesConfigFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileCopied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileCopied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCopied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileCopied, attrName, newValue)
            assert getattr(self.bytesConfigFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileCopied, attrName, badValue)

            assert getattr(self.bytesConfigFileCopied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileCopied, attrName)
            assert getattr(self.bytesConfigFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileCopied, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileCopied, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileCopied.check_attributes_conformity() == False
            assert self.bytesConfigFileCopied.to_dict() == {}
            assert str(self.bytesConfigFileCopied) == "class not conform"

            setattr(self.bytesConfigFileCopied, f"_{attrName}", goodValue)
            assert self.bytesConfigFileCopied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileCopied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileCopied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileCopied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileCopied.to_dict()
        checksum = self.bytesConfigFileCopied.checksum

        assert self.bytesConfigFileCopied.update("not_a_dict") == False
        assert self.bytesConfigFileCopied.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileCopied.from_dict("not_a_dict") == False
        assert self.bytesConfigFileCopied.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileCopied.checksum == checksum

        with mock.patch.object(BytesFileCopied, "to_dict", return_value=False):
            assert self.bytesConfigFileCopied.to_dict() == {}
        with mock.patch.object(BytesFileCopied, "from_dict", return_value=False):
            assert self.bytesConfigFileCopied.from_dict(data) == False
        with mock.patch.object(BytesFileCopied, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileCopied.check_attributes_conformity() == False

        self.bytesConfigFileCopied.lock()
        assert self.bytesConfigFileCopied.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileCopied.from_dict(data) == False