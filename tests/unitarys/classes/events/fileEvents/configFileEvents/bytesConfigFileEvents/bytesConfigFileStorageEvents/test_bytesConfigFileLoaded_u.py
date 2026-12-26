"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileLoaded import *

class Test_bytesConfigFileLoaded_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileLoaded

            attribute:
                bytesConfigFileLoaded: class to test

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
        self.bytesConfigFileLoaded = BytesConfigFileLoaded(
            id=1,
            storageName="sqlite_store",
            storageAction="load",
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
            event="bytes config file loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileLoaded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileLoaded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLoadedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileLoaded, BytesConfigFileLoaded)
        assert isinstance(self.bytesConfigFileLoaded, FileStorageEvent)
        assert isinstance(self.bytesConfigFileLoaded, ClassStorageEvent)
        assert isinstance(self.bytesConfigFileLoaded, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLoaded, ClassEvent)
        assert isinstance(self.bytesConfigFileLoaded, Event)
        assert isinstance(self.bytesConfigFileLoaded, MainClass)
        assert isinstance(self.bytesConfigFileLoaded, Exception)

        assert self.bytesConfigFileLoaded.id == 1
        assert self.bytesConfigFileLoaded.storageName == "sqlite_store"
        assert self.bytesConfigFileLoaded.storageAction == "load"
        assert self.bytesConfigFileLoaded.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileLoaded.targetFileName == "report.bin"
        assert self.bytesConfigFileLoaded.targetFileSize == 100
        assert self.bytesConfigFileLoaded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileLoaded.targetId == 42
        assert self.bytesConfigFileLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileLoaded.eventType == "bytesConfigFileStorageEvent"
        assert self.bytesConfigFileLoaded.event == "bytes config file loaded"
        assert self.bytesConfigFileLoaded.classType == "BytesConfigFileLoaded"
        assert self.bytesConfigFileLoaded.className == "BytesConfigFileLoaded"
        assert self.bytesConfigFileLoaded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileLoaded(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "load"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileStorageEvent"
        assert defaultEvt.event == "bytes config file loaded"
        assert defaultEvt.classType == "BytesConfigFileLoaded"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileLoaded):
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
            BytesConfigFileLoaded(storageName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(storageAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileLoaded.to_dict()
        createdEvent = BytesConfigFileLoaded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLoaded.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileLoaded.to_json()
        createdEvent = BytesConfigFileLoaded.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLoaded.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileLoaded.to_bytes()
        createdEvent = BytesConfigFileLoaded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileLoaded.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileLoaded.set_target_from_file, self.bytesConfigFileLoaded.set_target_from_instance):
            self.bytesConfigFileLoaded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLoaded.targetId == 55
            assert self.bytesConfigFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLoaded.targetClassName == "CustomFile"
            assert self.bytesConfigFileLoaded.targetClassId == 12
            assert self.bytesConfigFileLoaded.targetClassCode == 0x120
            assert self.bytesConfigFileLoaded.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLoaded.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileLoaded.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileLoaded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileLoaded.targetId == 55
            assert self.bytesConfigFileLoaded.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileLoaded.lock()
        assert self.bytesConfigFileLoaded.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileLoaded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileLoaded.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileLoaded.update({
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
        assert self.bytesConfigFileLoaded.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileLoaded.targetFileName == "updated.bin"
        assert self.bytesConfigFileLoaded.targetFileSize == 88
        assert self.bytesConfigFileLoaded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileLoaded.targetId == 43
        assert self.bytesConfigFileLoaded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileLoaded(
            storageName="_identity",
            storageAction="load_identity",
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
            event="bytes config file loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLoaded_identity",
            description="instance of bytes config file loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file loaded event_identity",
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
                BytesConfigFileLoaded.__init_from_dict__(instance.to_dict()),
                BytesConfigFileLoaded.__init_from_json__(instance.to_json()),
                BytesConfigFileLoaded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileLoaded, FileEvent)
        assert isinstance(self.bytesConfigFileLoaded, FileStorageEvent)
        assert isinstance(self.bytesConfigFileLoaded, FileLoaded)
        assert isinstance(self.bytesConfigFileLoaded, BytesFileEvent)
        assert isinstance(self.bytesConfigFileLoaded, BytesFileStorageEvent)
        assert isinstance(self.bytesConfigFileLoaded, BytesFileLoaded)
        assert isinstance(self.bytesConfigFileLoaded, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileLoaded, ConfigFileStorageEvent)
        assert isinstance(self.bytesConfigFileLoaded, ConfigFileLoaded)
        assert isinstance(self.bytesConfigFileLoaded, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileLoaded, BytesConfigFileStorageEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileLoaded.set_target_from_file, self.bytesConfigFileLoaded.set_target_from_instance):
            self.bytesConfigFileLoaded.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLoaded.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLoaded.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileLoaded.targetBytesFormat == "png"
            assert self.bytesConfigFileLoaded.targetBytesIsBinary == True

            checksum = self.bytesConfigFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLoaded.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileLoaded()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLoaded, attrName, newValue)
            assert getattr(self.bytesConfigFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLoaded, attrName, badValue)

            assert getattr(self.bytesConfigFileLoaded, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLoaded, attrName)
            assert getattr(self.bytesConfigFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLoaded.check_attributes_conformity() == False
            assert self.bytesConfigFileLoaded.to_dict() == {}
            assert str(self.bytesConfigFileLoaded) == "class not conform"

            setattr(self.bytesConfigFileLoaded, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLoaded.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileLoaded.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileLoaded.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLoaded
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

        for setTarget in (self.bytesConfigFileLoaded.set_target_from_file, self.bytesConfigFileLoaded.set_target_from_instance):
            self.bytesConfigFileLoaded.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileLoaded.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileLoaded.targetConfigIsValid == True
            assert self.bytesConfigFileLoaded.targetConfigFormat == "bytes"
            assert self.bytesConfigFileLoaded.targetConfigIsComplete == True

            checksum = self.bytesConfigFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileLoaded.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileLoaded()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileLoaded(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileLoaded, attrName, newValue)
            assert getattr(self.bytesConfigFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileLoaded, attrName, badValue)

            assert getattr(self.bytesConfigFileLoaded, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileLoaded, attrName)
            assert getattr(self.bytesConfigFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileLoaded.check_attributes_conformity() == False
            assert self.bytesConfigFileLoaded.to_dict() == {}
            assert str(self.bytesConfigFileLoaded) == "class not conform"

            setattr(self.bytesConfigFileLoaded, f"_{attrName}", goodValue)
            assert self.bytesConfigFileLoaded.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileLoaded.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileLoaded.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileLoaded
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileLoaded.to_dict()
        checksum = self.bytesConfigFileLoaded.checksum

        assert self.bytesConfigFileLoaded.update("not_a_dict") == False
        assert self.bytesConfigFileLoaded.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileLoaded.from_dict("not_a_dict") == False
        assert self.bytesConfigFileLoaded.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLoaded.checksum == checksum

        with mock.patch.object(BytesFileLoaded, "to_dict", return_value=False):
            assert self.bytesConfigFileLoaded.to_dict() == {}
        with mock.patch.object(BytesFileLoaded, "from_dict", return_value=False):
            assert self.bytesConfigFileLoaded.from_dict(data) == False
        with mock.patch.object(BytesFileLoaded, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileLoaded.check_attributes_conformity() == False

        self.bytesConfigFileLoaded.lock()
        assert self.bytesConfigFileLoaded.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileLoaded.from_dict(data) == False