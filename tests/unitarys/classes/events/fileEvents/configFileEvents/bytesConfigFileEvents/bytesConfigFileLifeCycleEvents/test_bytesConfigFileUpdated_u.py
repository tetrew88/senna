"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileUpdated import *

class Test_bytesConfigFileUpdated_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileUpdated

            attribute:
                bytesConfigFileUpdated: class to test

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
        self.bytesConfigFileUpdated = BytesConfigFileUpdated(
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
            event="bytes config file updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileUpdated, BytesConfigFileUpdated)
        assert isinstance(self.bytesConfigFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileUpdated, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileUpdated, ClassEvent)
        assert isinstance(self.bytesConfigFileUpdated, Event)
        assert isinstance(self.bytesConfigFileUpdated, MainClass)
        assert isinstance(self.bytesConfigFileUpdated, Exception)

        assert self.bytesConfigFileUpdated.id == 1
        assert self.bytesConfigFileUpdated.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileUpdated.targetFileName == "report.bin"
        assert self.bytesConfigFileUpdated.targetFileSize == 100
        assert self.bytesConfigFileUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileUpdated.targetId == 42
        assert self.bytesConfigFileUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileUpdated.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileUpdated.targetClassId == 10
        assert self.bytesConfigFileUpdated.targetClassCode == 0x100
        assert self.bytesConfigFileUpdated.eventType == "bytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileUpdated.event == "bytes config file updated"
        assert self.bytesConfigFileUpdated.classType == "BytesConfigFileUpdated"
        assert self.bytesConfigFileUpdated.className == "BytesConfigFileUpdated"
        assert self.bytesConfigFileUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUpdated = BytesConfigFileUpdated(readOnly=False)
        assert defaultFileUpdated.id == 0
        assert defaultFileUpdated.targetId == 0
        assert defaultFileUpdated.targetClassUuid == ""
        assert defaultFileUpdated.eventType == "bytesConfigFileLifeCycleEvent"
        assert defaultFileUpdated.event == "bytes config file updated"
        assert defaultFileUpdated.classType == "BytesConfigFileUpdated"
        assert defaultFileUpdated.className == "BytesConfigFileUpdated"
        assert defaultFileUpdated.isConform == True

        with self.assertRaises(BytesConfigFileUpdated):
            raise defaultFileUpdated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassEvent):
            raise defaultFileUpdated
        with self.assertRaises(Event):
            raise defaultFileUpdated

        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileUpdated.to_dict()
        createdEvent = BytesConfigFileUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileUpdated)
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
            BytesConfigFileUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileUpdated.to_json()
        createdEvent = BytesConfigFileUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileUpdated.id
        assert createdEvent.targetId == self.bytesConfigFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileUpdated.to_bytes()
        createdEvent = BytesConfigFileUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileUpdated.id
        assert createdEvent.targetId == self.bytesConfigFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileUpdated.set_target_from_file, self.bytesConfigFileUpdated.set_target_from_instance):
            self.bytesConfigFileUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUpdated.targetId == 55
            assert self.bytesConfigFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUpdated.targetClassName == "CustomFile"
            assert self.bytesConfigFileUpdated.targetClassId == 12
            assert self.bytesConfigFileUpdated.targetClassCode == 0x120
            assert self.bytesConfigFileUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUpdated.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileUpdated.targetId == 55
            assert self.bytesConfigFileUpdated.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileUpdated.lock()
        assert self.bytesConfigFileUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileUpdated.update({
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
        assert self.bytesConfigFileUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileUpdated.targetFileName == "updated.bin"
        assert self.bytesConfigFileUpdated.targetFileSize == 88
        assert self.bytesConfigFileUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileUpdated.targetId == 43
        assert self.bytesConfigFileUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileUpdated(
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
            event="bytes config file updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUpdated_identity",
            description="instance of bytes config file updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file updated event_identity",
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
                BytesConfigFileUpdated.__init_from_dict__(instance.to_dict()),
                BytesConfigFileUpdated.__init_from_json__(instance.to_json()),
                BytesConfigFileUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileUpdated, FileEvent)
        assert isinstance(self.bytesConfigFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileUpdated, FileUpdated)
        assert isinstance(self.bytesConfigFileUpdated, BytesFileEvent)
        assert isinstance(self.bytesConfigFileUpdated, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileUpdated, BytesFileUpdated)
        assert isinstance(self.bytesConfigFileUpdated, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileUpdated, ConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileUpdated, ConfigFileUpdated)
        assert isinstance(self.bytesConfigFileUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileUpdated, BytesConfigFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileUpdated.set_target_from_file, self.bytesConfigFileUpdated.set_target_from_instance):
            self.bytesConfigFileUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUpdated.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileUpdated.targetBytesFormat == "png"
            assert self.bytesConfigFileUpdated.targetBytesIsBinary == True

            checksum = self.bytesConfigFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileUpdated, attrName)
            assert getattr(self.bytesConfigFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileUpdated.to_dict() == {}
            assert str(self.bytesConfigFileUpdated) == "class not conform"

            setattr(self.bytesConfigFileUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileUpdated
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

        for setTarget in (self.bytesConfigFileUpdated.set_target_from_file, self.bytesConfigFileUpdated.set_target_from_instance):
            self.bytesConfigFileUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileUpdated.targetConfigIsValid == True
            assert self.bytesConfigFileUpdated.targetConfigFormat == "bytes"
            assert self.bytesConfigFileUpdated.targetConfigIsComplete == True

            checksum = self.bytesConfigFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileUpdated, attrName)
            assert getattr(self.bytesConfigFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileUpdated.to_dict() == {}
            assert str(self.bytesConfigFileUpdated) == "class not conform"

            setattr(self.bytesConfigFileUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileUpdated.to_dict()
        checksum = self.bytesConfigFileUpdated.checksum

        assert self.bytesConfigFileUpdated.update("not_a_dict") == False
        assert self.bytesConfigFileUpdated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileUpdated.from_dict("not_a_dict") == False
        assert self.bytesConfigFileUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileUpdated.checksum == checksum

        with mock.patch.object(BytesFileUpdated, "to_dict", return_value=False):
            assert self.bytesConfigFileUpdated.to_dict() == {}
        with mock.patch.object(BytesFileUpdated, "from_dict", return_value=False):
            assert self.bytesConfigFileUpdated.from_dict(data) == False
        with mock.patch.object(BytesFileUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileUpdated.check_attributes_conformity() == False

        self.bytesConfigFileUpdated.lock()
        assert self.bytesConfigFileUpdated.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileUpdated.from_dict(data) == False