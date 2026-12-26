"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileContentUpdated import *

class Test_bytesConfigFileContentUpdated_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileContentUpdated

            attribute:
                bytesConfigFileContentUpdated: class to test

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
        self.bytesConfigFileContentUpdated = BytesConfigFileContentUpdated(
            id=1,
            modifiedKeys=["name", "level"],
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="update",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileWriteEvent",
            event="bytes config file content updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileContentUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileContentUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWrittenTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileContentUpdated, BytesConfigFileContentUpdated)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesConfigFileWriteEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, FileOperationEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, ClassEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, Event)
        assert isinstance(self.bytesConfigFileContentUpdated, MainClass)
        assert isinstance(self.bytesConfigFileContentUpdated, Exception)

        assert self.bytesConfigFileContentUpdated.id == 1
        assert self.bytesConfigFileContentUpdated.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileContentUpdated.fileAction == "update"
        assert self.bytesConfigFileContentUpdated.targetFileSize == 100
        assert self.bytesConfigFileContentUpdated.targetFileName == "report.bin"
        assert self.bytesConfigFileContentUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileContentUpdated.targetId == 42
        assert self.bytesConfigFileContentUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileContentUpdated.eventType == "bytesConfigFileWriteEvent"
        assert self.bytesConfigFileContentUpdated.event == "bytes config file content updated"
        assert self.bytesConfigFileContentUpdated.classType == "BytesConfigFileContentUpdated"
        assert self.bytesConfigFileContentUpdated.className == "BytesConfigFileContentUpdated"
        assert self.bytesConfigFileContentUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileContentUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "update"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileWriteEvent"
        assert defaultEvt.event == "bytes config file content updated"
        assert defaultEvt.classType == "BytesConfigFileContentUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileContentUpdated):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileWriteEvent):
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
            BytesConfigFileContentUpdated(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileContentUpdated.to_dict()
        createdEvent = BytesConfigFileContentUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileContentUpdated)
        assert isinstance(createdEvent, BytesConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "update"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileContentUpdated.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileContentUpdated.to_json()
        createdEvent = BytesConfigFileContentUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileContentUpdated)
        assert isinstance(createdEvent, BytesConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "update"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileContentUpdated.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileContentUpdated.to_bytes()
        createdEvent = BytesConfigFileContentUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileContentUpdated)
        assert isinstance(createdEvent, BytesConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "update"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileContentUpdated.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileContentUpdated.set_target_from_file, self.bytesConfigFileContentUpdated.set_target_from_instance):
            self.bytesConfigFileContentUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileContentUpdated.targetId == 55
            assert self.bytesConfigFileContentUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileContentUpdated.targetClassName == "CustomFile"
            assert self.bytesConfigFileContentUpdated.targetClassId == 12
            assert self.bytesConfigFileContentUpdated.targetClassCode == 0x120
            assert self.bytesConfigFileContentUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileContentUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileContentUpdated.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileContentUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileContentUpdated.lock()
        assert self.bytesConfigFileContentUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileContentUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileContentUpdated.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileContentUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileContentUpdated.update({
            "targetFileSize": 88,
            "modifiedKeys": ["name", "level"],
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
        assert self.bytesConfigFileContentUpdated.targetFileSize == 88
        assert self.bytesConfigFileContentUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileContentUpdated.targetFileName == "updated.bin"
        assert self.bytesConfigFileContentUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileContentUpdated.targetId == 43
        assert self.bytesConfigFileContentUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileContentUpdated(
            modifiedKeys=["_identity"],
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="bytes config file content updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWritten_identity",
            description="instance of bytes config file content updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWritten_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file content updated event_identity",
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
                BytesConfigFileContentUpdated.__init_from_dict__(instance.to_dict()),
                BytesConfigFileContentUpdated.__init_from_json__(instance.to_json()),
                BytesConfigFileContentUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileContentUpdated, FileEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, FileOperationEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, FileWriteEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesFileEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesFileWriteEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, ConfigFileWriteEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, ConfigFileContentUpdated)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileContentUpdated, BytesConfigFileWriteEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileContentUpdated.set_target_from_file, self.bytesConfigFileContentUpdated.set_target_from_instance):
            self.bytesConfigFileContentUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileContentUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileContentUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileContentUpdated.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileContentUpdated.targetBytesFormat == "png"
            assert self.bytesConfigFileContentUpdated.targetBytesIsBinary == True

            checksum = self.bytesConfigFileContentUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileContentUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileContentUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileContentUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileContentUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileContentUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileContentUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileContentUpdated, attrName)
            assert getattr(self.bytesConfigFileContentUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileContentUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileContentUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileContentUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileContentUpdated.to_dict() == {}
            assert str(self.bytesConfigFileContentUpdated) == "class not conform"

            setattr(self.bytesConfigFileContentUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileContentUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileContentUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileContentUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileContentUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileContentUpdated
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

        for setTarget in (self.bytesConfigFileContentUpdated.set_target_from_file, self.bytesConfigFileContentUpdated.set_target_from_instance):
            self.bytesConfigFileContentUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileContentUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileContentUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileContentUpdated.targetConfigIsValid == True
            assert self.bytesConfigFileContentUpdated.targetConfigFormat == "bytes"
            assert self.bytesConfigFileContentUpdated.targetConfigIsComplete == True

            checksum = self.bytesConfigFileContentUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileContentUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileContentUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileContentUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileContentUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileContentUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileContentUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileContentUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileContentUpdated, attrName)
            assert getattr(self.bytesConfigFileContentUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileContentUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileContentUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileContentUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileContentUpdated.to_dict() == {}
            assert str(self.bytesConfigFileContentUpdated) == "class not conform"

            setattr(self.bytesConfigFileContentUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileContentUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileContentUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileContentUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileContentUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileContentUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileContentUpdated.to_dict()
        checksum = self.bytesConfigFileContentUpdated.checksum

        assert self.bytesConfigFileContentUpdated.update("not_a_dict") == False
        assert self.bytesConfigFileContentUpdated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileContentUpdated.from_dict("not_a_dict") == False
        assert self.bytesConfigFileContentUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileContentUpdated.checksum == checksum

        with mock.patch.object(ConfigFileContentUpdated, "to_dict", return_value=False):
            assert self.bytesConfigFileContentUpdated.to_dict() == {}
        with mock.patch.object(ConfigFileContentUpdated, "from_dict", return_value=False):
            assert self.bytesConfigFileContentUpdated.from_dict(data) == False
        with mock.patch.object(ConfigFileContentUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileContentUpdated.check_attributes_conformity() == False

        self.bytesConfigFileContentUpdated.lock()
        assert self.bytesConfigFileContentUpdated.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileContentUpdated.from_dict(data) == False


    """modifiedKeys tests"""
    def test_modifiedKeys(self):
        assert BytesConfigFileContentUpdated().modifiedKeys == []
        assert self.bytesConfigFileContentUpdated.modifiedKeys == ["name", "level"]

        self.bytesConfigFileContentUpdated.modifiedKeys = ["level"]
        assert self.bytesConfigFileContentUpdated.modifiedKeys == ["level"]
        assert self.bytesConfigFileContentUpdated.update({"modifiedKeys": ["name"]}) == True
        assert self.bytesConfigFileContentUpdated.to_dict()["modifiedKeys"] == ["name"]
        assert "modifiedKeys: ['name']" in str(self.bytesConfigFileContentUpdated)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                BytesConfigFileContentUpdated(modifiedKeys=badValue)
            with self.assertRaises(TypeError):
                self.bytesConfigFileContentUpdated.modifiedKeys = badValue

        assert self.bytesConfigFileContentUpdated.modifiedKeys == ["name"]
        self.bytesConfigFileContentUpdated._modifiedKeys = [1]
        assert self.bytesConfigFileContentUpdated.check_modifiedKeys_conformity() == False
        assert self.bytesConfigFileContentUpdated.check_attributes_conformity() == False
        assert self.bytesConfigFileContentUpdated.to_dict() == {}
        assert str(self.bytesConfigFileContentUpdated) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.bytesConfigFileContentUpdated.to_dict()

        assert self.bytesConfigFileContentUpdated.update("not_a_dict") == False
        assert self.bytesConfigFileContentUpdated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileContentUpdated.from_dict("not_a_dict") == False

        self.bytesConfigFileContentUpdated.lock()
        assert self.bytesConfigFileContentUpdated.update({"modifiedKeys": []}) == False
        assert self.bytesConfigFileContentUpdated.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.bytesConfigFileContentUpdated.modifiedKeys = []