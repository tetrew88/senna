"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileDeleted import *

class Test_bytesConfigFileDeleted_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileDeleted

            attribute:
                bytesConfigFileDeleted: class to test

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
        self.bytesConfigFileDeleted = BytesConfigFileDeleted(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="delete",
            destinationPath="",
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
            event="bytes config file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileDeleted, BytesConfigFileDeleted)
        assert isinstance(self.bytesConfigFileDeleted, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileDeleted, FileOperationEvent)
        assert isinstance(self.bytesConfigFileDeleted, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileDeleted, ClassEvent)
        assert isinstance(self.bytesConfigFileDeleted, Event)
        assert isinstance(self.bytesConfigFileDeleted, MainClass)
        assert isinstance(self.bytesConfigFileDeleted, Exception)

        assert self.bytesConfigFileDeleted.id == 1
        assert self.bytesConfigFileDeleted.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileDeleted.fileAction == "delete"
        assert self.bytesConfigFileDeleted.destinationPath == ""
        assert self.bytesConfigFileDeleted.targetFileSize == 100
        assert self.bytesConfigFileDeleted.targetFileName == "report.bin"
        assert self.bytesConfigFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileDeleted.targetId == 42
        assert self.bytesConfigFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileDeleted.eventType == "bytesConfigFileManipulationEvent"
        assert self.bytesConfigFileDeleted.event == "bytes config file deleted"
        assert self.bytesConfigFileDeleted.classType == "BytesConfigFileDeleted"
        assert self.bytesConfigFileDeleted.className == "BytesConfigFileDeleted"
        assert self.bytesConfigFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileManipulationEvent"
        assert defaultEvt.event == "bytes config file deleted"
        assert defaultEvt.classType == "BytesConfigFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileDeleted):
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
            BytesConfigFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileDeleted.to_dict()
        createdEvent = BytesConfigFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDeleted.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileDeleted.to_json()
        createdEvent = BytesConfigFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileDeleted.to_bytes()
        createdEvent = BytesConfigFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileDeleted.set_target_from_file, self.bytesConfigFileDeleted.set_target_from_instance):
            self.bytesConfigFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDeleted.targetId == 55
            assert self.bytesConfigFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDeleted.targetClassName == "CustomFile"
            assert self.bytesConfigFileDeleted.targetClassId == 12
            assert self.bytesConfigFileDeleted.targetClassCode == 0x120
            assert self.bytesConfigFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDeleted.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileDeleted.lock()
        assert self.bytesConfigFileDeleted.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileDeleted.update({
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
        assert self.bytesConfigFileDeleted.targetFileSize == 88
        assert self.bytesConfigFileDeleted.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileDeleted.targetFileName == "updated.bin"
        assert self.bytesConfigFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileDeleted.targetId == 43
        assert self.bytesConfigFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileDeleted(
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
            event="bytes config file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of bytes config file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file deleted event_identity",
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
                BytesConfigFileDeleted.__init_from_dict__(instance.to_dict()),
                BytesConfigFileDeleted.__init_from_json__(instance.to_json()),
                BytesConfigFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileDeleted, FileEvent)
        assert isinstance(self.bytesConfigFileDeleted, FileOperationEvent)
        assert isinstance(self.bytesConfigFileDeleted, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileDeleted, FileDeleted)
        assert isinstance(self.bytesConfigFileDeleted, BytesFileEvent)
        assert isinstance(self.bytesConfigFileDeleted, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileDeleted, BytesFileManipulationEvent)
        assert isinstance(self.bytesConfigFileDeleted, BytesFileDeleted)
        assert isinstance(self.bytesConfigFileDeleted, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileDeleted, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileDeleted, ConfigFileManipulationEvent)
        assert isinstance(self.bytesConfigFileDeleted, ConfigFileDeleted)
        assert isinstance(self.bytesConfigFileDeleted, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileDeleted, BytesConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileDeleted, BytesConfigFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileDeleted.set_target_from_file, self.bytesConfigFileDeleted.set_target_from_instance):
            self.bytesConfigFileDeleted.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDeleted.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileDeleted.targetBytesFormat == "png"
            assert self.bytesConfigFileDeleted.targetBytesIsBinary == True

            checksum = self.bytesConfigFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileDeleted.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileDeleted()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileDeleted, attrName, newValue)
            assert getattr(self.bytesConfigFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileDeleted, attrName, badValue)

            assert getattr(self.bytesConfigFileDeleted, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileDeleted, attrName)
            assert getattr(self.bytesConfigFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileDeleted.check_attributes_conformity() == False
            assert self.bytesConfigFileDeleted.to_dict() == {}
            assert str(self.bytesConfigFileDeleted) == "class not conform"

            setattr(self.bytesConfigFileDeleted, f"_{attrName}", goodValue)
            assert self.bytesConfigFileDeleted.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileDeleted.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileDeleted.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileDeleted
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

        for setTarget in (self.bytesConfigFileDeleted.set_target_from_file, self.bytesConfigFileDeleted.set_target_from_instance):
            self.bytesConfigFileDeleted.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDeleted.targetConfigIsValid == True
            assert self.bytesConfigFileDeleted.targetConfigFormat == "bytes"
            assert self.bytesConfigFileDeleted.targetConfigIsComplete == True

            checksum = self.bytesConfigFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileDeleted.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileDeleted()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeleted(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileDeleted, attrName, newValue)
            assert getattr(self.bytesConfigFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileDeleted, attrName, badValue)

            assert getattr(self.bytesConfigFileDeleted, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileDeleted, attrName)
            assert getattr(self.bytesConfigFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileDeleted.check_attributes_conformity() == False
            assert self.bytesConfigFileDeleted.to_dict() == {}
            assert str(self.bytesConfigFileDeleted) == "class not conform"

            setattr(self.bytesConfigFileDeleted, f"_{attrName}", goodValue)
            assert self.bytesConfigFileDeleted.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileDeleted.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileDeleted.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileDeleted
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileDeleted.to_dict()
        checksum = self.bytesConfigFileDeleted.checksum

        assert self.bytesConfigFileDeleted.update("not_a_dict") == False
        assert self.bytesConfigFileDeleted.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileDeleted.from_dict("not_a_dict") == False
        assert self.bytesConfigFileDeleted.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileDeleted.checksum == checksum

        with mock.patch.object(BytesFileDeleted, "to_dict", return_value=False):
            assert self.bytesConfigFileDeleted.to_dict() == {}
        with mock.patch.object(BytesFileDeleted, "from_dict", return_value=False):
            assert self.bytesConfigFileDeleted.from_dict(data) == False
        with mock.patch.object(BytesFileDeleted, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileDeleted.check_attributes_conformity() == False

        self.bytesConfigFileDeleted.lock()
        assert self.bytesConfigFileDeleted.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileDeleted.from_dict(data) == False