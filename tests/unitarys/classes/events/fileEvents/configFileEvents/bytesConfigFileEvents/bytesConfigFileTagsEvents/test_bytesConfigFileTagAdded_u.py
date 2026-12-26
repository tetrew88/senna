"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagAdded import *

class Test_bytesConfigFileTagAdded_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileTagAdded

            attribute:
                bytesConfigFileTagAdded: class to test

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
        self.bytesConfigFileTagAdded = BytesConfigFileTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="bytesConfigFileTagAdded",
            event="bytes config file tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileTagAdded, BytesConfigFileTagAdded)
        assert isinstance(self.bytesConfigFileTagAdded, FileTagsEvent)
        assert isinstance(self.bytesConfigFileTagAdded, ClassTagsEvent)
        assert isinstance(self.bytesConfigFileTagAdded, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagAdded, ClassEvent)
        assert isinstance(self.bytesConfigFileTagAdded, Event)
        assert isinstance(self.bytesConfigFileTagAdded, MainClass)
        assert isinstance(self.bytesConfigFileTagAdded, Exception)

        assert self.bytesConfigFileTagAdded.id == 1
        assert self.bytesConfigFileTagAdded.targetTag == "production_ready"
        assert self.bytesConfigFileTagAdded.tagAction == "added"
        assert self.bytesConfigFileTagAdded.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileTagAdded.targetFileName == "report.bin"
        assert self.bytesConfigFileTagAdded.targetFileSize == 100
        assert self.bytesConfigFileTagAdded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileTagAdded.targetId == 42
        assert self.bytesConfigFileTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileTagAdded.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileTagAdded.targetClassId == 10
        assert self.bytesConfigFileTagAdded.targetClassCode == 0x100
        assert self.bytesConfigFileTagAdded.eventType == "bytesConfigFileTagAdded"
        assert self.bytesConfigFileTagAdded.event == "bytes config file tag added"
        assert self.bytesConfigFileTagAdded.classType == "BytesConfigFileTagAdded"
        assert self.bytesConfigFileTagAdded.className == "BytesConfigFileTagAdded"
        assert self.bytesConfigFileTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagAdded = BytesConfigFileTagAdded(readOnly=False)
        assert defaultFileTagAdded.id == 0
        assert defaultFileTagAdded.targetTag == ""
        assert defaultFileTagAdded.tagAction == "added"
        assert defaultFileTagAdded.targetId == 0
        assert defaultFileTagAdded.targetClassUuid == ""
        assert defaultFileTagAdded.eventType == "bytesConfigFileTagsEvent"
        assert defaultFileTagAdded.event == "bytes config file tag added"
        assert defaultFileTagAdded.classType == "BytesConfigFileTagAdded"
        assert defaultFileTagAdded.className == "BytesConfigFileTagAdded"
        assert defaultFileTagAdded.isConform == True

        with self.assertRaises(BytesConfigFileTagAdded):
            raise defaultFileTagAdded

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagAdded
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFileTagAdded

        with self.assertRaises(Event):
            raise defaultFileTagAdded

        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileTagAdded.to_dict()
        createdEvent = BytesConfigFileTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesConfigFileTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesConfigFileTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileTagAdded.to_json()
        createdEvent = BytesConfigFileTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesConfigFileTagAdded.id
        assert createdEvent.targetTag == self.bytesConfigFileTagAdded.targetTag
        assert createdEvent.tagAction == self.bytesConfigFileTagAdded.tagAction
        assert createdEvent.targetId == self.bytesConfigFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesConfigFileTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileTagAdded.to_bytes()
        createdEvent = BytesConfigFileTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesConfigFileTagAdded.id
        assert createdEvent.targetTag == self.bytesConfigFileTagAdded.targetTag
        assert createdEvent.tagAction == self.bytesConfigFileTagAdded.tagAction
        assert createdEvent.targetId == self.bytesConfigFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesConfigFileTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileTagAdded.set_target_from_file, self.bytesConfigFileTagAdded.set_target_from_instance):
            self.bytesConfigFileTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagAdded.targetId == 55
            assert self.bytesConfigFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagAdded.targetClassName == "CustomFile"
            assert self.bytesConfigFileTagAdded.targetClassId == 12
            assert self.bytesConfigFileTagAdded.targetClassCode == 0x120
            assert self.bytesConfigFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagAdded.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileTagAdded.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileTagAdded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileTagAdded.targetId == 55
            assert self.bytesConfigFileTagAdded.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileTagAdded.lock()
        assert self.bytesConfigFileTagAdded.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileTagAdded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileTagAdded.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileTagAdded.update({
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
        assert self.bytesConfigFileTagAdded.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileTagAdded.targetFileName == "updated.bin"
        assert self.bytesConfigFileTagAdded.targetFileSize == 88
        assert self.bytesConfigFileTagAdded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileTagAdded.targetId == 43
        assert self.bytesConfigFileTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes config file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of bytes config file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file tag added event_identity",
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
                BytesConfigFileTagAdded.__init_from_dict__(instance.to_dict()),
                BytesConfigFileTagAdded.__init_from_json__(instance.to_json()),
                BytesConfigFileTagAdded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileTagAdded, FileEvent)
        assert isinstance(self.bytesConfigFileTagAdded, FileTagsEvent)
        assert isinstance(self.bytesConfigFileTagAdded, FileTagAdded)
        assert isinstance(self.bytesConfigFileTagAdded, BytesFileEvent)
        assert isinstance(self.bytesConfigFileTagAdded, BytesFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagAdded, BytesFileTagAdded)
        assert isinstance(self.bytesConfigFileTagAdded, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagAdded, ConfigFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagAdded, ConfigFileTagAdded)
        assert isinstance(self.bytesConfigFileTagAdded, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagAdded, BytesConfigFileTagsEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileTagAdded.set_target_from_file, self.bytesConfigFileTagAdded.set_target_from_instance):
            self.bytesConfigFileTagAdded.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagAdded.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileTagAdded.targetBytesFormat == "png"
            assert self.bytesConfigFileTagAdded.targetBytesIsBinary == True

            checksum = self.bytesConfigFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagAdded.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileTagAdded()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagAdded, attrName, newValue)
            assert getattr(self.bytesConfigFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagAdded, attrName, badValue)

            assert getattr(self.bytesConfigFileTagAdded, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagAdded, attrName)
            assert getattr(self.bytesConfigFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagAdded.check_attributes_conformity() == False
            assert self.bytesConfigFileTagAdded.to_dict() == {}
            assert str(self.bytesConfigFileTagAdded) == "class not conform"

            setattr(self.bytesConfigFileTagAdded, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagAdded.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileTagAdded.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileTagAdded.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagAdded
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

        for setTarget in (self.bytesConfigFileTagAdded.set_target_from_file, self.bytesConfigFileTagAdded.set_target_from_instance):
            self.bytesConfigFileTagAdded.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagAdded.targetConfigIsValid == True
            assert self.bytesConfigFileTagAdded.targetConfigFormat == "bytes"
            assert self.bytesConfigFileTagAdded.targetConfigIsComplete == True

            checksum = self.bytesConfigFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagAdded.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileTagAdded()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagAdded(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagAdded, attrName, newValue)
            assert getattr(self.bytesConfigFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagAdded, attrName, badValue)

            assert getattr(self.bytesConfigFileTagAdded, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagAdded, attrName)
            assert getattr(self.bytesConfigFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagAdded.check_attributes_conformity() == False
            assert self.bytesConfigFileTagAdded.to_dict() == {}
            assert str(self.bytesConfigFileTagAdded) == "class not conform"

            setattr(self.bytesConfigFileTagAdded, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagAdded.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileTagAdded.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileTagAdded.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagAdded
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileTagAdded.to_dict()
        checksum = self.bytesConfigFileTagAdded.checksum

        assert self.bytesConfigFileTagAdded.update("not_a_dict") == False
        assert self.bytesConfigFileTagAdded.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileTagAdded.from_dict("not_a_dict") == False
        assert self.bytesConfigFileTagAdded.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagAdded.checksum == checksum

        with mock.patch.object(BytesFileTagAdded, "to_dict", return_value=False):
            assert self.bytesConfigFileTagAdded.to_dict() == {}
        with mock.patch.object(BytesFileTagAdded, "from_dict", return_value=False):
            assert self.bytesConfigFileTagAdded.from_dict(data) == False
        with mock.patch.object(BytesFileTagAdded, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileTagAdded.check_attributes_conformity() == False

        self.bytesConfigFileTagAdded.lock()
        assert self.bytesConfigFileTagAdded.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagAdded.from_dict(data) == False