"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileLifeCycleEvent import *

class Test_bytesConfigFileLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileLifeCycleEvent

            attribute:
                bytesConfigFileLifeCycleEvent: class to test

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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesConfigFileLifeCycleEvent = BytesConfigFileLifeCycleEvent(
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
            event="bytes config file life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileLifeCycleEvent, BytesConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, Event)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, MainClass)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, Exception)

        assert self.bytesConfigFileLifeCycleEvent.id == 1
        assert self.bytesConfigFileLifeCycleEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileLifeCycleEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileLifeCycleEvent.targetFileSize == 100
        assert self.bytesConfigFileLifeCycleEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileLifeCycleEvent.targetId == 42
        assert self.bytesConfigFileLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileLifeCycleEvent.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileLifeCycleEvent.targetClassId == 10
        assert self.bytesConfigFileLifeCycleEvent.targetClassCode == 0x100
        assert self.bytesConfigFileLifeCycleEvent.eventType == "bytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileLifeCycleEvent.event == "bytes config file life cycle event"
        assert self.bytesConfigFileLifeCycleEvent.classType == "BytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileLifeCycleEvent.className == "BytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "bytesConfigFileLifeCycleEvent"
        assert defaultEvent.event == "bytes config file life cycle event"
        assert defaultEvent.classType == "BytesConfigFileLifeCycleEvent"
        assert defaultEvent.className == "BytesConfigFileLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileLifeCycleEvent.to_dict()
        createdEvent = BytesConfigFileLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileLifeCycleEvent)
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
            BytesConfigFileLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileLifeCycleEvent.to_json()
        createdEvent = BytesConfigFileLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.bytesConfigFileLifeCycleEvent.id
        assert createdEvent.targetId == self.bytesConfigFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileLifeCycleEvent.to_bytes()
        createdEvent = BytesConfigFileLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.bytesConfigFileLifeCycleEvent.id
        assert createdEvent.targetId == self.bytesConfigFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileLifeCycleEvent.set_target_from_file, self.bytesConfigFileLifeCycleEvent.set_target_from_instance):
            self.bytesConfigFileLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLifeCycleEvent.targetId == 55
            assert self.bytesConfigFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLifeCycleEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileLifeCycleEvent.targetClassId == 12
            assert self.bytesConfigFileLifeCycleEvent.targetClassCode == 0x120
            assert self.bytesConfigFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLifeCycleEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileLifeCycleEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileLifeCycleEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileLifeCycleEvent.targetId == 55
            assert self.bytesConfigFileLifeCycleEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileLifeCycleEvent.lock()
        assert self.bytesConfigFileLifeCycleEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileLifeCycleEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileLifeCycleEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileLifeCycleEvent.update({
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
        assert self.bytesConfigFileLifeCycleEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileLifeCycleEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileLifeCycleEvent.targetFileSize == 88
        assert self.bytesConfigFileLifeCycleEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileLifeCycleEvent.targetId == 43
        assert self.bytesConfigFileLifeCycleEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileLifeCycleEvent, attrName, new=badValue):
                assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileLifeCycleEvent.to_dict() == {}
                assert str(self.bytesConfigFileLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileLifeCycleEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileLifeCycleEvent(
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
            event="bytes config file life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLifeCycleEvent_identity",
            description="instance of bytes config file life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file life cycle event_identity",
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
                BytesConfigFileLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileLifeCycleEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileLifeCycleEvent, FileEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, ConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileLifeCycleEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileLifeCycleEvent.set_target_from_file, self.bytesConfigFileLifeCycleEvent.set_target_from_instance):
            self.bytesConfigFileLifeCycleEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLifeCycleEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileLifeCycleEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileLifeCycleEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLifeCycleEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileLifeCycleEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileLifeCycleEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLifeCycleEvent, attrName)
            assert getattr(self.bytesConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileLifeCycleEvent.to_dict() == {}
            assert str(self.bytesConfigFileLifeCycleEvent) == "class not conform"

            setattr(self.bytesConfigFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileLifeCycleEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileLifeCycleEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLifeCycleEvent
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

        for setTarget in (self.bytesConfigFileLifeCycleEvent.set_target_from_file, self.bytesConfigFileLifeCycleEvent.set_target_from_instance):
            self.bytesConfigFileLifeCycleEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLifeCycleEvent.targetConfigIsValid == True
            assert self.bytesConfigFileLifeCycleEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileLifeCycleEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLifeCycleEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileLifeCycleEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLifeCycleEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileLifeCycleEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLifeCycleEvent, attrName)
            assert getattr(self.bytesConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileLifeCycleEvent.to_dict() == {}
            assert str(self.bytesConfigFileLifeCycleEvent) == "class not conform"

            setattr(self.bytesConfigFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileLifeCycleEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileLifeCycleEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLifeCycleEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileLifeCycleEvent.to_dict()
        checksum = self.bytesConfigFileLifeCycleEvent.checksum

        assert self.bytesConfigFileLifeCycleEvent.update("not_a_dict") == False
        assert self.bytesConfigFileLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileLifeCycleEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileLifeCycleEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLifeCycleEvent.checksum == checksum

        with mock.patch.object(BytesFileLifeCycleEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileLifeCycleEvent.to_dict() == {}
        with mock.patch.object(BytesFileLifeCycleEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileLifeCycleEvent.from_dict(data) == False
        with mock.patch.object(BytesFileLifeCycleEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileLifeCycleEvent.check_attributes_conformity() == False

        self.bytesConfigFileLifeCycleEvent.lock()
        assert self.bytesConfigFileLifeCycleEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLifeCycleEvent.from_dict(data) == False