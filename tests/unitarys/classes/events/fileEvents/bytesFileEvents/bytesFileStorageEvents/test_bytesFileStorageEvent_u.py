"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileStorageEvent import *

class Test_bytesFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileStorageEvent

            attribute:
                bytesFileStorageEvent: class to test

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
        self.bytesFileStorageEvent = BytesFileStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileStorageEvent",
            event="bytes file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileStorageEvent",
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
        assert isinstance(self.bytesFileStorageEvent, BytesFileStorageEvent)
        assert isinstance(self.bytesFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.bytesFileStorageEvent, BytesFileEvent)
        assert isinstance(self.bytesFileStorageEvent, ClassEvent)
        assert isinstance(self.bytesFileStorageEvent, Event)
        assert isinstance(self.bytesFileStorageEvent, MainClass)
        assert isinstance(self.bytesFileStorageEvent, Exception)

        assert self.bytesFileStorageEvent.id == 1
        assert self.bytesFileStorageEvent.storageName == "memory_registry"
        assert self.bytesFileStorageEvent.storageAction == "register"
        assert self.bytesFileStorageEvent.targetFilePath == "data/report.bin"
        assert self.bytesFileStorageEvent.targetFileName == "report.bin"
        assert self.bytesFileStorageEvent.targetFileSize == 100
        assert self.bytesFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileStorageEvent.targetId == 42
        assert self.bytesFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileStorageEvent.eventType == "bytesFileStorageEvent"
        assert self.bytesFileStorageEvent.classType == "BytesFileStorageEvent"
        assert self.bytesFileStorageEvent.className == "BytesFileStorageEvent"
        assert self.bytesFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesFileStorageEvent"
        assert defaultEvent.event == "bytes file storage event"
        assert defaultEvent.classType == "BytesFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(BytesFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileStorageEvent.to_dict()
        createdEvent = BytesFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileStorageEvent.to_json()
        createdEvent = BytesFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileStorageEvent)
        assert createdEvent.storageName == self.bytesFileStorageEvent.storageName
        assert createdEvent.storageAction == self.bytesFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileStorageEvent.to_bytes()
        createdEvent = BytesFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileStorageEvent)
        assert createdEvent.storageName == self.bytesFileStorageEvent.storageName
        assert createdEvent.storageAction == self.bytesFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.bytesFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.bytesFileStorageEvent.storageName = "sqlite_db"
        assert self.bytesFileStorageEvent.storageName == "sqlite_db"

        self.bytesFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileStorageEvent.storageName = "blocked"
        self.bytesFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.bytesFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.bytesFileStorageEvent.storageAction = "save"
        assert self.bytesFileStorageEvent.storageAction == "save"

        self.bytesFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileStorageEvent.storageAction = "blocked"
        self.bytesFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.bytesFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.bytesFileStorageEvent, "_storageName", new=123):
            assert self.bytesFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.bytesFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.bytesFileStorageEvent, "_storageAction", new=123):
            assert self.bytesFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.bytesFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.bytesFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileStorageEvent.update(updateData) == True
        assert self.bytesFileStorageEvent.id == 99
        assert self.bytesFileStorageEvent.storageName == "redis_cache"
        assert self.bytesFileStorageEvent.storageAction == "load"
        assert self.bytesFileStorageEvent.targetId == 88

        assert self.bytesFileStorageEvent.update(False) == False
        assert self.bytesFileStorageEvent.update({"unknownOnly": 123}) == False

        self.bytesFileStorageEvent._readOnly = True
        assert self.bytesFileStorageEvent.update(updateData) == False
        self.bytesFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileStorageEvent, 'check_conformity', return_value=False):
            assert self.bytesFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.bytesFileStorageEvent.from_dict(data) == True
        assert self.bytesFileStorageEvent.storageName == "file_store"
        assert self.bytesFileStorageEvent.storageAction == "save"

        assert self.bytesFileStorageEvent.from_dict(False) == False
        assert self.bytesFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileStorageEvent._readOnly = True
        assert self.bytesFileStorageEvent.from_dict(data) == False
        self.bytesFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.bytesFileStorageEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileStorageEvent.set_target_from_file, self.bytesFileStorageEvent.set_target_from_instance):
            self.bytesFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStorageEvent.targetId == 55
            assert self.bytesFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStorageEvent.targetClassName == "CustomFile"
            assert self.bytesFileStorageEvent.targetClassId == 12
            assert self.bytesFileStorageEvent.targetClassCode == 0x120
            assert self.bytesFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.bytesFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileStorageEvent.targetId == 55
            assert self.bytesFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.bytesFileStorageEvent.lock()
        assert self.bytesFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.bytesFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileStorageEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileStorageEvent.targetFilePath == "data/updated.bin"
        assert self.bytesFileStorageEvent.targetFileName == "updated.bin"
        assert self.bytesFileStorageEvent.targetFileSize == 88
        assert self.bytesFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileStorageEvent.targetId == 43
        assert self.bytesFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileStorageEvent, attrName, new=badValue):
                assert self.bytesFileStorageEvent.check_attributes_conformity() == False
                assert self.bytesFileStorageEvent.to_dict() == {}
                assert str(self.bytesFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileStorageEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of bytes file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file storage event_identity",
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
                BytesFileStorageEvent.__init_from_dict__(instance.to_dict()),
                BytesFileStorageEvent.__init_from_json__(instance.to_json()),
                BytesFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileStorageEvent, FileEvent)
        assert isinstance(self.bytesFileStorageEvent, FileStorageEvent)
        assert isinstance(self.bytesFileStorageEvent, BytesFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileStorageEvent.set_target_from_file, self.bytesFileStorageEvent.set_target_from_instance):
            self.bytesFileStorageEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileStorageEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileStorageEvent.targetBytesFormat == "png"
            assert self.bytesFileStorageEvent.targetBytesIsBinary == True

            checksum = self.bytesFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileStorageEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileStorageEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileStorageEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileStorageEvent, attrName, newValue)
            assert getattr(self.bytesFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileStorageEvent, attrName, badValue)

            assert getattr(self.bytesFileStorageEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileStorageEvent, attrName)
            assert getattr(self.bytesFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileStorageEvent.check_attributes_conformity() == False
            assert self.bytesFileStorageEvent.to_dict() == {}
            assert str(self.bytesFileStorageEvent) == "class not conform"

            setattr(self.bytesFileStorageEvent, f"_{attrName}", goodValue)
            assert self.bytesFileStorageEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileStorageEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileStorageEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileStorageEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileStorageEvent.to_dict()
        checksum = self.bytesFileStorageEvent.checksum

        assert self.bytesFileStorageEvent.update("not_a_dict") == False
        assert self.bytesFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileStorageEvent.from_dict("not_a_dict") == False
        assert self.bytesFileStorageEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStorageEvent.checksum == checksum

        with mock.patch.object(FileStorageEvent, "to_dict", return_value=False):
            assert self.bytesFileStorageEvent.to_dict() == {}
        with mock.patch.object(FileStorageEvent, "from_dict", return_value=False):
            assert self.bytesFileStorageEvent.from_dict(data) == False
        with mock.patch.object(FileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileStorageEvent.check_attributes_conformity() == False

        self.bytesFileStorageEvent.lock()
        assert self.bytesFileStorageEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStorageEvent.from_dict(data) == False
