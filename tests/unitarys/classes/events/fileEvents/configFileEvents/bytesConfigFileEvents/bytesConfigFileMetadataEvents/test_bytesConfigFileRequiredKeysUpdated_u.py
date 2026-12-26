"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileRequiredKeysUpdated import *

class Test_bytesConfigFileRequiredKeysUpdated_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileRequiredKeysUpdated

            attribute:
                bytesConfigFileRequiredKeysUpdated: class to test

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
        self.bytesConfigFileRequiredKeysUpdated = BytesConfigFileRequiredKeysUpdated(
            id=1,
            metadataField="configRequiredKeys",
            modifiedKeys=["configRequiredKeys"],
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
            eventType="bytesConfigFileMetadataEvent",
            event="bytes config file required keys updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileRequiredKeysUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileRequiredKeysUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePathUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, BytesConfigFileRequiredKeysUpdated)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, FileMetadataEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, ClassMetadataEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, ClassEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, Event)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, MainClass)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, Exception)

        assert self.bytesConfigFileRequiredKeysUpdated.id == 1
        assert self.bytesConfigFileRequiredKeysUpdated.metadataField == "configRequiredKeys"
        assert self.bytesConfigFileRequiredKeysUpdated.modifiedKeys == ["configRequiredKeys"]
        assert self.bytesConfigFileRequiredKeysUpdated.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileRequiredKeysUpdated.targetFileName == "report.bin"
        assert self.bytesConfigFileRequiredKeysUpdated.targetFileSize == 100
        assert self.bytesConfigFileRequiredKeysUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileRequiredKeysUpdated.targetId == 42
        assert self.bytesConfigFileRequiredKeysUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileRequiredKeysUpdated.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileRequiredKeysUpdated.targetClassId == 10
        assert self.bytesConfigFileRequiredKeysUpdated.targetClassCode == 0x100
        assert self.bytesConfigFileRequiredKeysUpdated.eventType == "bytesConfigFileMetadataEvent"
        assert self.bytesConfigFileRequiredKeysUpdated.event == "bytes config file required keys updated"
        assert self.bytesConfigFileRequiredKeysUpdated.classType == "BytesConfigFileRequiredKeysUpdated"
        assert self.bytesConfigFileRequiredKeysUpdated.className == "BytesConfigFileRequiredKeysUpdated"
        assert self.bytesConfigFileRequiredKeysUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileRequiredKeysUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "configRequiredKeys"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesConfigFileMetadataEvent"
        assert defaultEvt.event == "bytes config file required keys updated"
        assert defaultEvt.classType == "BytesConfigFileRequiredKeysUpdated"
        assert defaultEvt.className == "BytesConfigFileRequiredKeysUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileRequiredKeysUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileRequiredKeysUpdated.to_dict()
        createdEvent = BytesConfigFileRequiredKeysUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileRequiredKeysUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesConfigFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRequiredKeysUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileRequiredKeysUpdated.to_json()
        createdEvent = BytesConfigFileRequiredKeysUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileRequiredKeysUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesConfigFileRequiredKeysUpdated.id
        assert createdEvent.metadataField == self.bytesConfigFileRequiredKeysUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesConfigFileRequiredKeysUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRequiredKeysUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileRequiredKeysUpdated.to_bytes()
        createdEvent = BytesConfigFileRequiredKeysUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileRequiredKeysUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesConfigFileRequiredKeysUpdated.id
        assert createdEvent.metadataField == self.bytesConfigFileRequiredKeysUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesConfigFileRequiredKeysUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRequiredKeysUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileRequiredKeysUpdated.set_target_from_file, self.bytesConfigFileRequiredKeysUpdated.set_target_from_instance):
            self.bytesConfigFileRequiredKeysUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRequiredKeysUpdated.targetId == 55
            assert self.bytesConfigFileRequiredKeysUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRequiredKeysUpdated.targetClassName == "CustomFile"
            assert self.bytesConfigFileRequiredKeysUpdated.targetClassId == 12
            assert self.bytesConfigFileRequiredKeysUpdated.targetClassCode == 0x120
            assert self.bytesConfigFileRequiredKeysUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRequiredKeysUpdated.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileRequiredKeysUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileRequiredKeysUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileRequiredKeysUpdated.targetId == 55
            assert self.bytesConfigFileRequiredKeysUpdated.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileRequiredKeysUpdated.lock()
        assert self.bytesConfigFileRequiredKeysUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileRequiredKeysUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileRequiredKeysUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileRequiredKeysUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileRequiredKeysUpdated.update({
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
        assert self.bytesConfigFileRequiredKeysUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileRequiredKeysUpdated.targetFileName == "updated.bin"
        assert self.bytesConfigFileRequiredKeysUpdated.targetFileSize == 88
        assert self.bytesConfigFileRequiredKeysUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileRequiredKeysUpdated.targetId == 43
        assert self.bytesConfigFileRequiredKeysUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileRequiredKeysUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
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
            eventType="fileMetadataEvent_identity",
            event="bytes config file required keys updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of bytes config file required keys updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file required keys updated event_identity",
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
                BytesConfigFileRequiredKeysUpdated.__init_from_dict__(instance.to_dict()),
                BytesConfigFileRequiredKeysUpdated.__init_from_json__(instance.to_json()),
                BytesConfigFileRequiredKeysUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, FileEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, FileMetadataEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, ConfigFileMetadataEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, ConfigFileRequiredKeysUpdated)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, BytesFileEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, BytesFileMetadataEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileRequiredKeysUpdated, BytesConfigFileMetadataEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileRequiredKeysUpdated.set_target_from_file, self.bytesConfigFileRequiredKeysUpdated.set_target_from_instance):
            self.bytesConfigFileRequiredKeysUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRequiredKeysUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRequiredKeysUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRequiredKeysUpdated.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileRequiredKeysUpdated.targetBytesFormat == "png"
            assert self.bytesConfigFileRequiredKeysUpdated.targetBytesIsBinary == True

            checksum = self.bytesConfigFileRequiredKeysUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileRequiredKeysUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileRequiredKeysUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileRequiredKeysUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileRequiredKeysUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileRequiredKeysUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileRequiredKeysUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileRequiredKeysUpdated, attrName)
            assert getattr(self.bytesConfigFileRequiredKeysUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileRequiredKeysUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileRequiredKeysUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileRequiredKeysUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileRequiredKeysUpdated.to_dict() == {}
            assert str(self.bytesConfigFileRequiredKeysUpdated) == "class not conform"

            setattr(self.bytesConfigFileRequiredKeysUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileRequiredKeysUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileRequiredKeysUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileRequiredKeysUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileRequiredKeysUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileRequiredKeysUpdated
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

        for setTarget in (self.bytesConfigFileRequiredKeysUpdated.set_target_from_file, self.bytesConfigFileRequiredKeysUpdated.set_target_from_instance):
            self.bytesConfigFileRequiredKeysUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRequiredKeysUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRequiredKeysUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRequiredKeysUpdated.targetConfigIsValid == True
            assert self.bytesConfigFileRequiredKeysUpdated.targetConfigFormat == "bytes"
            assert self.bytesConfigFileRequiredKeysUpdated.targetConfigIsComplete == True

            checksum = self.bytesConfigFileRequiredKeysUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileRequiredKeysUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileRequiredKeysUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRequiredKeysUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileRequiredKeysUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileRequiredKeysUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileRequiredKeysUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileRequiredKeysUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileRequiredKeysUpdated, attrName)
            assert getattr(self.bytesConfigFileRequiredKeysUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileRequiredKeysUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileRequiredKeysUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileRequiredKeysUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileRequiredKeysUpdated.to_dict() == {}
            assert str(self.bytesConfigFileRequiredKeysUpdated) == "class not conform"

            setattr(self.bytesConfigFileRequiredKeysUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileRequiredKeysUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileRequiredKeysUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileRequiredKeysUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileRequiredKeysUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileRequiredKeysUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesConfigFileRequiredKeysUpdated.to_dict()
        checksum = self.bytesConfigFileRequiredKeysUpdated.checksum

        assert self.bytesConfigFileRequiredKeysUpdated.update("not_a_dict") == False
        assert self.bytesConfigFileRequiredKeysUpdated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileRequiredKeysUpdated.from_dict("not_a_dict") == False
        assert self.bytesConfigFileRequiredKeysUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesConfigFileRequiredKeysUpdated.checksum == checksum

        with mock.patch.object(ConfigFileRequiredKeysUpdated, "to_dict", return_value=False):
            assert self.bytesConfigFileRequiredKeysUpdated.to_dict() == {}
        with mock.patch.object(ConfigFileRequiredKeysUpdated, "from_dict", return_value=False):
            assert self.bytesConfigFileRequiredKeysUpdated.from_dict(data) == False
        with mock.patch.object(ConfigFileRequiredKeysUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileRequiredKeysUpdated.check_attributes_conformity() == False

        self.bytesConfigFileRequiredKeysUpdated.lock()
        assert self.bytesConfigFileRequiredKeysUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesConfigFileRequiredKeysUpdated.from_dict(data) == False