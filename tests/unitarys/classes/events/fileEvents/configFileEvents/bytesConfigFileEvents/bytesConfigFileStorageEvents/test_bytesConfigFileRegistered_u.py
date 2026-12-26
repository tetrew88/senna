"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileRegistered import *

class Test_bytesConfigFileRegistered_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileRegistered

            attribute:
                bytesConfigFileRegistered: class to test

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
        self.bytesConfigFileRegistered = BytesConfigFileRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            eventType="bytesConfigFileStorageEvent",
            event="bytes config file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileRegistered, BytesConfigFileRegistered)
        assert isinstance(self.bytesConfigFileRegistered, FileStorageEvent)
        assert isinstance(self.bytesConfigFileRegistered, ClassStorageEvent)
        assert isinstance(self.bytesConfigFileRegistered, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileRegistered, ClassEvent)
        assert isinstance(self.bytesConfigFileRegistered, Event)
        assert isinstance(self.bytesConfigFileRegistered, MainClass)
        assert isinstance(self.bytesConfigFileRegistered, Exception)

        assert self.bytesConfigFileRegistered.id == 1
        assert self.bytesConfigFileRegistered.storageName == "memory_registry"
        assert self.bytesConfigFileRegistered.storageAction == "register"
        assert self.bytesConfigFileRegistered.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileRegistered.targetFileName == "report.bin"
        assert self.bytesConfigFileRegistered.targetFileSize == 100
        assert self.bytesConfigFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileRegistered.targetId == 42
        assert self.bytesConfigFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileRegistered.eventType == "bytesConfigFileStorageEvent"
        assert self.bytesConfigFileRegistered.event == "bytes config file registered"
        assert self.bytesConfigFileRegistered.classType == "BytesConfigFileRegistered"
        assert self.bytesConfigFileRegistered.className == "BytesConfigFileRegistered"
        assert self.bytesConfigFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileStorageEvent"
        assert defaultEvt.event == "bytes config file registered"
        assert defaultEvt.classType == "BytesConfigFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileRegistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileRegistered.to_dict()
        createdEvent = BytesConfigFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileRegistered.to_json()
        createdEvent = BytesConfigFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileRegistered.to_bytes()
        createdEvent = BytesConfigFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileRegistered.set_target_from_file, self.bytesConfigFileRegistered.set_target_from_instance):
            self.bytesConfigFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRegistered.targetId == 55
            assert self.bytesConfigFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRegistered.targetClassName == "CustomFile"
            assert self.bytesConfigFileRegistered.targetClassId == 12
            assert self.bytesConfigFileRegistered.targetClassCode == 0x120
            assert self.bytesConfigFileRegistered.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRegistered.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileRegistered.targetId == 55
            assert self.bytesConfigFileRegistered.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileRegistered.lock()
        assert self.bytesConfigFileRegistered.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileRegistered.update({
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
        assert self.bytesConfigFileRegistered.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileRegistered.targetFileName == "updated.bin"
        assert self.bytesConfigFileRegistered.targetFileSize == 88
        assert self.bytesConfigFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileRegistered.targetId == 43
        assert self.bytesConfigFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            eventType="fileStorageEvent_identity",
            event="bytes config file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of bytes config file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file registered event_identity",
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
                BytesConfigFileRegistered.__init_from_dict__(instance.to_dict()),
                BytesConfigFileRegistered.__init_from_json__(instance.to_json()),
                BytesConfigFileRegistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileRegistered, FileEvent)
        assert isinstance(self.bytesConfigFileRegistered, FileStorageEvent)
        assert isinstance(self.bytesConfigFileRegistered, FileRegistered)
        assert isinstance(self.bytesConfigFileRegistered, BytesFileEvent)
        assert isinstance(self.bytesConfigFileRegistered, BytesFileStorageEvent)
        assert isinstance(self.bytesConfigFileRegistered, BytesFileRegistered)
        assert isinstance(self.bytesConfigFileRegistered, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileRegistered, ConfigFileStorageEvent)
        assert isinstance(self.bytesConfigFileRegistered, ConfigFileRegistered)
        assert isinstance(self.bytesConfigFileRegistered, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileRegistered, BytesConfigFileStorageEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileRegistered.set_target_from_file, self.bytesConfigFileRegistered.set_target_from_instance):
            self.bytesConfigFileRegistered.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRegistered.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRegistered.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileRegistered.targetBytesFormat == "png"
            assert self.bytesConfigFileRegistered.targetBytesIsBinary == True

            checksum = self.bytesConfigFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileRegistered.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileRegistered()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileRegistered, attrName, newValue)
            assert getattr(self.bytesConfigFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileRegistered, attrName, badValue)

            assert getattr(self.bytesConfigFileRegistered, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileRegistered, attrName)
            assert getattr(self.bytesConfigFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileRegistered.check_attributes_conformity() == False
            assert self.bytesConfigFileRegistered.to_dict() == {}
            assert str(self.bytesConfigFileRegistered) == "class not conform"

            setattr(self.bytesConfigFileRegistered, f"_{attrName}", goodValue)
            assert self.bytesConfigFileRegistered.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileRegistered.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileRegistered.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileRegistered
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

        for setTarget in (self.bytesConfigFileRegistered.set_target_from_file, self.bytesConfigFileRegistered.set_target_from_instance):
            self.bytesConfigFileRegistered.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRegistered.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRegistered.targetConfigIsValid == True
            assert self.bytesConfigFileRegistered.targetConfigFormat == "bytes"
            assert self.bytesConfigFileRegistered.targetConfigIsComplete == True

            checksum = self.bytesConfigFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileRegistered.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileRegistered()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRegistered(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileRegistered, attrName, newValue)
            assert getattr(self.bytesConfigFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileRegistered, attrName, badValue)

            assert getattr(self.bytesConfigFileRegistered, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileRegistered, attrName)
            assert getattr(self.bytesConfigFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileRegistered.check_attributes_conformity() == False
            assert self.bytesConfigFileRegistered.to_dict() == {}
            assert str(self.bytesConfigFileRegistered) == "class not conform"

            setattr(self.bytesConfigFileRegistered, f"_{attrName}", goodValue)
            assert self.bytesConfigFileRegistered.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileRegistered.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileRegistered.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileRegistered
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileRegistered.to_dict()
        checksum = self.bytesConfigFileRegistered.checksum

        assert self.bytesConfigFileRegistered.update("not_a_dict") == False
        assert self.bytesConfigFileRegistered.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileRegistered.from_dict("not_a_dict") == False
        assert self.bytesConfigFileRegistered.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileRegistered.checksum == checksum

        with mock.patch.object(BytesFileRegistered, "to_dict", return_value=False):
            assert self.bytesConfigFileRegistered.to_dict() == {}
        with mock.patch.object(BytesFileRegistered, "from_dict", return_value=False):
            assert self.bytesConfigFileRegistered.from_dict(data) == False
        with mock.patch.object(BytesFileRegistered, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileRegistered.check_attributes_conformity() == False

        self.bytesConfigFileRegistered.lock()
        assert self.bytesConfigFileRegistered.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileRegistered.from_dict(data) == False