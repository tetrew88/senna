"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileInitialized import *

class Test_bytesConfigFileInitialized_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileInitialized

            attribute:
                bytesConfigFileInitialized: class to test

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
        self.bytesConfigFileInitialized = BytesConfigFileInitialized(
            id=1,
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
            eventType="bytesConfigFileLifeCycleEvent",
            event="bytes config file initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileInitialized, BytesConfigFileInitialized)
        assert isinstance(self.bytesConfigFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileInitialized, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileInitialized, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileInitialized, ClassEvent)
        assert isinstance(self.bytesConfigFileInitialized, Event)
        assert isinstance(self.bytesConfigFileInitialized, MainClass)
        assert isinstance(self.bytesConfigFileInitialized, Exception)

        assert self.bytesConfigFileInitialized.id == 1
        assert self.bytesConfigFileInitialized.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileInitialized.targetFileName == "report.bin"
        assert self.bytesConfigFileInitialized.targetFileSize == 100
        assert self.bytesConfigFileInitialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileInitialized.targetId == 42
        assert self.bytesConfigFileInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileInitialized.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileInitialized.targetClassId == 10
        assert self.bytesConfigFileInitialized.targetClassCode == 0x100
        assert self.bytesConfigFileInitialized.eventType == "bytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileInitialized.event == "bytes config file initialized"
        assert self.bytesConfigFileInitialized.classType == "BytesConfigFileInitialized"
        assert self.bytesConfigFileInitialized.className == "BytesConfigFileInitialized"
        assert self.bytesConfigFileInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileInitialized = BytesConfigFileInitialized(readOnly=False)
        assert defaultFileInitialized.id == 0
        assert defaultFileInitialized.targetId == 0
        assert defaultFileInitialized.targetClassUuid == ""
        assert defaultFileInitialized.eventType == "bytesConfigFileLifeCycleEvent"
        assert defaultFileInitialized.event == "bytes config file initialized"
        assert defaultFileInitialized.classType == "BytesConfigFileInitialized"
        assert defaultFileInitialized.className == "BytesConfigFileInitialized"
        assert defaultFileInitialized.isConform == True

        with self.assertRaises(BytesConfigFileInitialized):
            raise defaultFileInitialized
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFileInitialized
        with self.assertRaises(Event):
            raise defaultFileInitialized

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileInitialized.to_dict()
        createdEvent = BytesConfigFileInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesConfigFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileInitialized.to_json()
        createdEvent = BytesConfigFileInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileInitialized.id
        assert createdEvent.targetId == self.bytesConfigFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileInitialized.to_bytes()
        createdEvent = BytesConfigFileInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileInitialized.id
        assert createdEvent.targetId == self.bytesConfigFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileInitialized.set_target_from_file, self.bytesConfigFileInitialized.set_target_from_instance):
            self.bytesConfigFileInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileInitialized.targetId == 55
            assert self.bytesConfigFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileInitialized.targetClassName == "CustomFile"
            assert self.bytesConfigFileInitialized.targetClassId == 12
            assert self.bytesConfigFileInitialized.targetClassCode == 0x120
            assert self.bytesConfigFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileInitialized.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileInitialized.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileInitialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileInitialized.targetId == 55
            assert self.bytesConfigFileInitialized.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileInitialized.lock()
        assert self.bytesConfigFileInitialized.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileInitialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileInitialized.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileInitialized.update({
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
        assert self.bytesConfigFileInitialized.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileInitialized.targetFileName == "updated.bin"
        assert self.bytesConfigFileInitialized.targetFileSize == 88
        assert self.bytesConfigFileInitialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileInitialized.targetId == 43
        assert self.bytesConfigFileInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileInitialized(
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes config file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of bytes config file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file initialized event_identity",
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
                BytesConfigFileInitialized.__init_from_dict__(instance.to_dict()),
                BytesConfigFileInitialized.__init_from_json__(instance.to_json()),
                BytesConfigFileInitialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileInitialized, FileEvent)
        assert isinstance(self.bytesConfigFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileInitialized, FileInitialized)
        assert isinstance(self.bytesConfigFileInitialized, BytesFileEvent)
        assert isinstance(self.bytesConfigFileInitialized, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileInitialized, BytesFileInitialized)
        assert isinstance(self.bytesConfigFileInitialized, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileInitialized, ConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileInitialized, ConfigFileInitialized)
        assert isinstance(self.bytesConfigFileInitialized, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileInitialized, BytesConfigFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileInitialized.set_target_from_file, self.bytesConfigFileInitialized.set_target_from_instance):
            self.bytesConfigFileInitialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileInitialized.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileInitialized.targetBytesFormat == "png"
            assert self.bytesConfigFileInitialized.targetBytesIsBinary == True

            checksum = self.bytesConfigFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileInitialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileInitialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileInitialized, attrName, newValue)
            assert getattr(self.bytesConfigFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileInitialized, attrName, badValue)

            assert getattr(self.bytesConfigFileInitialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileInitialized, attrName)
            assert getattr(self.bytesConfigFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileInitialized.check_attributes_conformity() == False
            assert self.bytesConfigFileInitialized.to_dict() == {}
            assert str(self.bytesConfigFileInitialized) == "class not conform"

            setattr(self.bytesConfigFileInitialized, f"_{attrName}", goodValue)
            assert self.bytesConfigFileInitialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileInitialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileInitialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileInitialized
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

        for setTarget in (self.bytesConfigFileInitialized.set_target_from_file, self.bytesConfigFileInitialized.set_target_from_instance):
            self.bytesConfigFileInitialized.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileInitialized.targetConfigIsValid == True
            assert self.bytesConfigFileInitialized.targetConfigFormat == "bytes"
            assert self.bytesConfigFileInitialized.targetConfigIsComplete == True

            checksum = self.bytesConfigFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileInitialized.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileInitialized()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileInitialized(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileInitialized, attrName, newValue)
            assert getattr(self.bytesConfigFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileInitialized, attrName, badValue)

            assert getattr(self.bytesConfigFileInitialized, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileInitialized, attrName)
            assert getattr(self.bytesConfigFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileInitialized.check_attributes_conformity() == False
            assert self.bytesConfigFileInitialized.to_dict() == {}
            assert str(self.bytesConfigFileInitialized) == "class not conform"

            setattr(self.bytesConfigFileInitialized, f"_{attrName}", goodValue)
            assert self.bytesConfigFileInitialized.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileInitialized.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileInitialized.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileInitialized
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileInitialized.to_dict()
        checksum = self.bytesConfigFileInitialized.checksum

        assert self.bytesConfigFileInitialized.update("not_a_dict") == False
        assert self.bytesConfigFileInitialized.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileInitialized.from_dict("not_a_dict") == False
        assert self.bytesConfigFileInitialized.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileInitialized.checksum == checksum

        with mock.patch.object(BytesFileInitialized, "to_dict", return_value=False):
            assert self.bytesConfigFileInitialized.to_dict() == {}
        with mock.patch.object(BytesFileInitialized, "from_dict", return_value=False):
            assert self.bytesConfigFileInitialized.from_dict(data) == False
        with mock.patch.object(BytesFileInitialized, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileInitialized.check_attributes_conformity() == False

        self.bytesConfigFileInitialized.lock()
        assert self.bytesConfigFileInitialized.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileInitialized.from_dict(data) == False