"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileDeserialized import *

class Test_bytesConfigFileDeserialized_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileDeserialized

            attribute:
                bytesConfigFileDeserialized: class to test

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
        self.bytesConfigFileDeserialized = BytesConfigFileDeserialized(
            id=1,
            serializationFormat="json",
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
            eventType="bytesConfigFileDeserialized",
            event="bytes config file deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileDeserialized, BytesConfigFileDeserialized)
        assert isinstance(self.bytesConfigFileDeserialized, FileSerializationEvent)
        assert isinstance(self.bytesConfigFileDeserialized, ClassSerializationEvent)
        assert isinstance(self.bytesConfigFileDeserialized, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileDeserialized, ClassEvent)
        assert isinstance(self.bytesConfigFileDeserialized, Event)
        assert isinstance(self.bytesConfigFileDeserialized, MainClass)
        assert isinstance(self.bytesConfigFileDeserialized, Exception)

        assert self.bytesConfigFileDeserialized.id == 1
        assert self.bytesConfigFileDeserialized.serializationFormat == "json"
        assert self.bytesConfigFileDeserialized.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileDeserialized.targetFileName == "report.bin"
        assert self.bytesConfigFileDeserialized.targetFileSize == 100
        assert self.bytesConfigFileDeserialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileDeserialized.targetId == 42
        assert self.bytesConfigFileDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileDeserialized.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileDeserialized.targetClassId == 10
        assert self.bytesConfigFileDeserialized.targetClassCode == 0x100
        assert self.bytesConfigFileDeserialized.eventType == "bytesConfigFileDeserialized"
        assert self.bytesConfigFileDeserialized.event == "bytes config file deserialized"
        assert self.bytesConfigFileDeserialized.classType == "BytesConfigFileDeserialized"
        assert self.bytesConfigFileDeserialized.className == "BytesConfigFileDeserialized"
        assert self.bytesConfigFileDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDeserialized = BytesConfigFileDeserialized(readOnly=False)
        assert defaultFileDeserialized.id == 0
        assert defaultFileDeserialized.serializationFormat == "json"
        assert defaultFileDeserialized.targetId == 0
        assert defaultFileDeserialized.targetClassUuid == ""
        assert defaultFileDeserialized.eventType == "bytesConfigFileSerializationEvent"
        assert defaultFileDeserialized.event == "bytes config file deserialized"
        assert defaultFileDeserialized.classType == "BytesConfigFileDeserialized"
        assert defaultFileDeserialized.className == "BytesConfigFileDeserialized"
        assert defaultFileDeserialized.isConform == True

        with self.assertRaises(BytesConfigFileDeserialized):
            raise defaultFileDeserialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFileDeserialized
        with self.assertRaises(Event):
            raise defaultFileDeserialized

        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileDeserialized.to_dict()
        createdEvent = BytesConfigFileDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesConfigFileDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileDeserialized.to_json()
        createdEvent = BytesConfigFileDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesConfigFileDeserialized.id
        assert createdEvent.serializationFormat == self.bytesConfigFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.bytesConfigFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileDeserialized.to_bytes()
        createdEvent = BytesConfigFileDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesConfigFileDeserialized.id
        assert createdEvent.serializationFormat == self.bytesConfigFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.bytesConfigFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileDeserialized.set_target_from_file, self.bytesConfigFileDeserialized.set_target_from_instance):
            self.bytesConfigFileDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDeserialized.targetId == 55
            assert self.bytesConfigFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDeserialized.targetClassName == "CustomFile"
            assert self.bytesConfigFileDeserialized.targetClassId == 12
            assert self.bytesConfigFileDeserialized.targetClassCode == 0x120
            assert self.bytesConfigFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDeserialized.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileDeserialized.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileDeserialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileDeserialized.targetId == 55
            assert self.bytesConfigFileDeserialized.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileDeserialized.lock()
        assert self.bytesConfigFileDeserialized.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileDeserialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileDeserialized.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileDeserialized.update({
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
        assert self.bytesConfigFileDeserialized.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileDeserialized.targetFileName == "updated.bin"
        assert self.bytesConfigFileDeserialized.targetFileSize == 88
        assert self.bytesConfigFileDeserialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileDeserialized.targetId == 43
        assert self.bytesConfigFileDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileDeserialized(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="bytes config file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of bytes config file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file deserialized event_identity",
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
                BytesConfigFileDeserialized.__init_from_dict__(instance.to_dict()),
                BytesConfigFileDeserialized.__init_from_json__(instance.to_json()),
                BytesConfigFileDeserialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileDeserialized, FileEvent)
        assert isinstance(self.bytesConfigFileDeserialized, FileSerializationEvent)
        assert isinstance(self.bytesConfigFileDeserialized, FileDeserialized)
        assert isinstance(self.bytesConfigFileDeserialized, BytesFileEvent)
        assert isinstance(self.bytesConfigFileDeserialized, BytesFileSerializationEvent)
        assert isinstance(self.bytesConfigFileDeserialized, BytesFileDeserialized)
        assert isinstance(self.bytesConfigFileDeserialized, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileDeserialized, ConfigFileSerializationEvent)
        assert isinstance(self.bytesConfigFileDeserialized, ConfigFileDeserialized)
        assert isinstance(self.bytesConfigFileDeserialized, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileDeserialized, BytesConfigFileSerializationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileDeserialized.set_target_from_file, self.bytesConfigFileDeserialized.set_target_from_instance):
            self.bytesConfigFileDeserialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDeserialized.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileDeserialized.targetBytesFormat == "png"
            assert self.bytesConfigFileDeserialized.targetBytesIsBinary == True

            checksum = self.bytesConfigFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileDeserialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileDeserialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileDeserialized, attrName, newValue)
            assert getattr(self.bytesConfigFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileDeserialized, attrName, badValue)

            assert getattr(self.bytesConfigFileDeserialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileDeserialized, attrName)
            assert getattr(self.bytesConfigFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileDeserialized.check_attributes_conformity() == False
            assert self.bytesConfigFileDeserialized.to_dict() == {}
            assert str(self.bytesConfigFileDeserialized) == "class not conform"

            setattr(self.bytesConfigFileDeserialized, f"_{attrName}", goodValue)
            assert self.bytesConfigFileDeserialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileDeserialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileDeserialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileDeserialized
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

        for setTarget in (self.bytesConfigFileDeserialized.set_target_from_file, self.bytesConfigFileDeserialized.set_target_from_instance):
            self.bytesConfigFileDeserialized.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDeserialized.targetConfigIsValid == True
            assert self.bytesConfigFileDeserialized.targetConfigFormat == "bytes"
            assert self.bytesConfigFileDeserialized.targetConfigIsComplete == True

            checksum = self.bytesConfigFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileDeserialized.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileDeserialized()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDeserialized(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileDeserialized, attrName, newValue)
            assert getattr(self.bytesConfigFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileDeserialized, attrName, badValue)

            assert getattr(self.bytesConfigFileDeserialized, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileDeserialized, attrName)
            assert getattr(self.bytesConfigFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileDeserialized.check_attributes_conformity() == False
            assert self.bytesConfigFileDeserialized.to_dict() == {}
            assert str(self.bytesConfigFileDeserialized) == "class not conform"

            setattr(self.bytesConfigFileDeserialized, f"_{attrName}", goodValue)
            assert self.bytesConfigFileDeserialized.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileDeserialized.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileDeserialized.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileDeserialized
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileDeserialized.to_dict()
        checksum = self.bytesConfigFileDeserialized.checksum

        assert self.bytesConfigFileDeserialized.update("not_a_dict") == False
        assert self.bytesConfigFileDeserialized.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileDeserialized.from_dict("not_a_dict") == False
        assert self.bytesConfigFileDeserialized.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileDeserialized.checksum == checksum

        with mock.patch.object(BytesFileDeserialized, "to_dict", return_value=False):
            assert self.bytesConfigFileDeserialized.to_dict() == {}
        with mock.patch.object(BytesFileDeserialized, "from_dict", return_value=False):
            assert self.bytesConfigFileDeserialized.from_dict(data) == False
        with mock.patch.object(BytesFileDeserialized, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileDeserialized.check_attributes_conformity() == False

        self.bytesConfigFileDeserialized.lock()
        assert self.bytesConfigFileDeserialized.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileDeserialized.from_dict(data) == False