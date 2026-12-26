"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileRegistered import *

class Test_bytesFileRegistered_u(unittest.TestCase):
    """
        testing class of the BytesFileRegistered

            attribute:
                bytesFileRegistered: class to test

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
        self.bytesFileRegistered = BytesFileRegistered(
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
            event="bytes file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileRegistered",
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
        assert isinstance(self.bytesFileRegistered, BytesFileRegistered)
        assert isinstance(self.bytesFileRegistered, FileStorageEvent)
        assert isinstance(self.bytesFileRegistered, ClassStorageEvent)
        assert isinstance(self.bytesFileRegistered, BytesFileEvent)
        assert isinstance(self.bytesFileRegistered, ClassEvent)
        assert isinstance(self.bytesFileRegistered, Event)
        assert isinstance(self.bytesFileRegistered, MainClass)
        assert isinstance(self.bytesFileRegistered, Exception)

        assert self.bytesFileRegistered.id == 1
        assert self.bytesFileRegistered.storageName == "memory_registry"
        assert self.bytesFileRegistered.storageAction == "register"
        assert self.bytesFileRegistered.targetFilePath == "data/report.bin"
        assert self.bytesFileRegistered.targetFileName == "report.bin"
        assert self.bytesFileRegistered.targetFileSize == 100
        assert self.bytesFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileRegistered.targetId == 42
        assert self.bytesFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileRegistered.eventType == "bytesFileStorageEvent"
        assert self.bytesFileRegistered.event == "bytes file registered"
        assert self.bytesFileRegistered.classType == "BytesFileRegistered"
        assert self.bytesFileRegistered.className == "BytesFileRegistered"
        assert self.bytesFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileStorageEvent"
        assert defaultEvt.event == "bytes file registered"
        assert defaultEvt.classType == "BytesFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileRegistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            BytesFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            BytesFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileRegistered.to_dict()
        createdEvent = BytesFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileRegistered.to_json()
        createdEvent = BytesFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileRegistered.to_bytes()
        createdEvent = BytesFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileRegistered.set_target_from_file, self.bytesFileRegistered.set_target_from_instance):
            self.bytesFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileRegistered.targetId == 55
            assert self.bytesFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.bytesFileRegistered.targetClassName == "CustomFile"
            assert self.bytesFileRegistered.targetClassId == 12
            assert self.bytesFileRegistered.targetClassCode == 0x120
            assert self.bytesFileRegistered.targetFilePath == sourceFile.filePath
            assert self.bytesFileRegistered.targetFileName == sourceFile.fileName
            assert self.bytesFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.bytesFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileRegistered.targetId == 55
            assert self.bytesFileRegistered.targetFileSize == sourceFile.fileSize

        self.bytesFileRegistered.lock()
        assert self.bytesFileRegistered.set_target_from_file(sourceFile) == False
        assert self.bytesFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileRegistered.update({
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
        assert self.bytesFileRegistered.targetFilePath == "data/updated.bin"
        assert self.bytesFileRegistered.targetFileName == "updated.bin"
        assert self.bytesFileRegistered.targetFileSize == 88
        assert self.bytesFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileRegistered.targetId == 43
        assert self.bytesFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            event="bytes file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of bytes file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file registered event_identity",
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
                BytesFileRegistered.__init_from_dict__(instance.to_dict()),
                BytesFileRegistered.__init_from_json__(instance.to_json()),
                BytesFileRegistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileRegistered, FileEvent)
        assert isinstance(self.bytesFileRegistered, FileStorageEvent)
        assert isinstance(self.bytesFileRegistered, FileRegistered)
        assert isinstance(self.bytesFileRegistered, BytesFileEvent)
        assert isinstance(self.bytesFileRegistered, BytesFileStorageEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileRegistered.set_target_from_file, self.bytesFileRegistered.set_target_from_instance):
            self.bytesFileRegistered.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.bytesFileRegistered.targetFilePath == sourceFile.filePath
            assert self.bytesFileRegistered.targetBytesIsAnalyzed == True
            assert self.bytesFileRegistered.targetBytesFormat == "png"
            assert self.bytesFileRegistered.targetBytesIsBinary == True

            checksum = self.bytesFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileRegistered.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileRegistered()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileRegistered(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileRegistered(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileRegistered(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileRegistered, attrName, newValue)
            assert getattr(self.bytesFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileRegistered, attrName, badValue)

            assert getattr(self.bytesFileRegistered, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileRegistered, attrName)
            assert getattr(self.bytesFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.bytesFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.bytesFileRegistered.check_attributes_conformity() == False
            assert self.bytesFileRegistered.to_dict() == {}
            assert str(self.bytesFileRegistered) == "class not conform"

            setattr(self.bytesFileRegistered, f"_{attrName}", goodValue)
            assert self.bytesFileRegistered.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileRegistered.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileRegistered.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileRegistered
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileRegistered.to_dict()
        checksum = self.bytesFileRegistered.checksum

        assert self.bytesFileRegistered.update("not_a_dict") == False
        assert self.bytesFileRegistered.update({"unknownKey": 1}) == False
        assert self.bytesFileRegistered.from_dict("not_a_dict") == False
        assert self.bytesFileRegistered.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileRegistered.checksum == checksum

        with mock.patch.object(FileRegistered, "to_dict", return_value=False):
            assert self.bytesFileRegistered.to_dict() == {}
        with mock.patch.object(FileRegistered, "from_dict", return_value=False):
            assert self.bytesFileRegistered.from_dict(data) == False
        with mock.patch.object(FileRegistered, "check_attributes_conformity", return_value=False):
            assert self.bytesFileRegistered.check_attributes_conformity() == False

        self.bytesFileRegistered.lock()
        assert self.bytesFileRegistered.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileRegistered.from_dict(data) == False
