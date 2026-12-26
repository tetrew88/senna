"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileStorageEvent import *

class Test_bytesConfigFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileStorageEvent

            attribute:
                bytesConfigFileStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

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
        self.bytesConfigFileStorageEvent = BytesConfigFileStorageEvent(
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
            event="bytes config file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileStorageEvent, BytesConfigFileStorageEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, Event)
        assert isinstance(self.bytesConfigFileStorageEvent, MainClass)
        assert isinstance(self.bytesConfigFileStorageEvent, Exception)

        assert self.bytesConfigFileStorageEvent.id == 1
        assert self.bytesConfigFileStorageEvent.storageName == "memory_registry"
        assert self.bytesConfigFileStorageEvent.storageAction == "register"
        assert self.bytesConfigFileStorageEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileStorageEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileStorageEvent.targetFileSize == 100
        assert self.bytesConfigFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileStorageEvent.targetId == 42
        assert self.bytesConfigFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileStorageEvent.eventType == "bytesConfigFileStorageEvent"
        assert self.bytesConfigFileStorageEvent.classType == "BytesConfigFileStorageEvent"
        assert self.bytesConfigFileStorageEvent.className == "BytesConfigFileStorageEvent"
        assert self.bytesConfigFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesConfigFileStorageEvent"
        assert defaultEvent.event == "bytes config file storage event"
        assert defaultEvent.classType == "BytesConfigFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileStorageEvent.to_dict()
        createdEvent = BytesConfigFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileStorageEvent.to_json()
        createdEvent = BytesConfigFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileStorageEvent)
        assert createdEvent.storageName == self.bytesConfigFileStorageEvent.storageName
        assert createdEvent.storageAction == self.bytesConfigFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileStorageEvent.to_bytes()
        createdEvent = BytesConfigFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileStorageEvent)
        assert createdEvent.storageName == self.bytesConfigFileStorageEvent.storageName
        assert createdEvent.storageAction == self.bytesConfigFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.bytesConfigFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.bytesConfigFileStorageEvent.storageName = "sqlite_db"
        assert self.bytesConfigFileStorageEvent.storageName == "sqlite_db"

        self.bytesConfigFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileStorageEvent.storageName = "blocked"
        self.bytesConfigFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.bytesConfigFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.bytesConfigFileStorageEvent.storageAction = "save"
        assert self.bytesConfigFileStorageEvent.storageAction == "save"

        self.bytesConfigFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileStorageEvent.storageAction = "blocked"
        self.bytesConfigFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.bytesConfigFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.bytesConfigFileStorageEvent, "_storageName", new=123):
            assert self.bytesConfigFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.bytesConfigFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.bytesConfigFileStorageEvent, "_storageAction", new=123):
            assert self.bytesConfigFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileStorageEvent.update(updateData) == True
        assert self.bytesConfigFileStorageEvent.id == 99
        assert self.bytesConfigFileStorageEvent.storageName == "redis_cache"
        assert self.bytesConfigFileStorageEvent.storageAction == "load"
        assert self.bytesConfigFileStorageEvent.targetId == 88

        assert self.bytesConfigFileStorageEvent.update(False) == False
        assert self.bytesConfigFileStorageEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileStorageEvent._readOnly = True
        assert self.bytesConfigFileStorageEvent.update(updateData) == False
        self.bytesConfigFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileStorageEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.bytesConfigFileStorageEvent.from_dict(data) == True
        assert self.bytesConfigFileStorageEvent.storageName == "file_store"
        assert self.bytesConfigFileStorageEvent.storageAction == "save"

        assert self.bytesConfigFileStorageEvent.from_dict(False) == False
        assert self.bytesConfigFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileStorageEvent._readOnly = True
        assert self.bytesConfigFileStorageEvent.from_dict(data) == False
        self.bytesConfigFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileStorageEvent) == "class not conform"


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

        for setTarget in (self.bytesConfigFileStorageEvent.set_target_from_file, self.bytesConfigFileStorageEvent.set_target_from_instance):
            self.bytesConfigFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStorageEvent.targetId == 55
            assert self.bytesConfigFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStorageEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileStorageEvent.targetClassId == 12
            assert self.bytesConfigFileStorageEvent.targetClassCode == 0x120
            assert self.bytesConfigFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileStorageEvent.targetId == 55
            assert self.bytesConfigFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileStorageEvent.lock()
        assert self.bytesConfigFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileStorageEvent.update({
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
        assert self.bytesConfigFileStorageEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileStorageEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileStorageEvent.targetFileSize == 88
        assert self.bytesConfigFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileStorageEvent.targetId == 43
        assert self.bytesConfigFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileStorageEvent, attrName, new=badValue):
                assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileStorageEvent.to_dict() == {}
                assert str(self.bytesConfigFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileStorageEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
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
            event="bytes config file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of bytes config file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file storage event_identity",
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
                BytesConfigFileStorageEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileStorageEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileStorageEvent, FileEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, FileStorageEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, BytesFileStorageEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, ConfigFileStorageEvent)
        assert isinstance(self.bytesConfigFileStorageEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileStorageEvent.set_target_from_file, self.bytesConfigFileStorageEvent.set_target_from_instance):
            self.bytesConfigFileStorageEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStorageEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileStorageEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileStorageEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStorageEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileStorageEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStorageEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStorageEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileStorageEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStorageEvent, attrName)
            assert getattr(self.bytesConfigFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileStorageEvent.to_dict() == {}
            assert str(self.bytesConfigFileStorageEvent) == "class not conform"

            setattr(self.bytesConfigFileStorageEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileStorageEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileStorageEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStorageEvent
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

        for setTarget in (self.bytesConfigFileStorageEvent.set_target_from_file, self.bytesConfigFileStorageEvent.set_target_from_instance):
            self.bytesConfigFileStorageEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStorageEvent.targetConfigIsValid == True
            assert self.bytesConfigFileStorageEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileStorageEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStorageEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileStorageEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStorageEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStorageEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileStorageEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStorageEvent, attrName)
            assert getattr(self.bytesConfigFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileStorageEvent.to_dict() == {}
            assert str(self.bytesConfigFileStorageEvent) == "class not conform"

            setattr(self.bytesConfigFileStorageEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileStorageEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileStorageEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStorageEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileStorageEvent.to_dict()
        checksum = self.bytesConfigFileStorageEvent.checksum

        assert self.bytesConfigFileStorageEvent.update("not_a_dict") == False
        assert self.bytesConfigFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileStorageEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileStorageEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStorageEvent.checksum == checksum

        with mock.patch.object(BytesFileStorageEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileStorageEvent.to_dict() == {}
        with mock.patch.object(BytesFileStorageEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileStorageEvent.from_dict(data) == False
        with mock.patch.object(BytesFileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileStorageEvent.check_attributes_conformity() == False

        self.bytesConfigFileStorageEvent.lock()
        assert self.bytesConfigFileStorageEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStorageEvent.from_dict(data) == False