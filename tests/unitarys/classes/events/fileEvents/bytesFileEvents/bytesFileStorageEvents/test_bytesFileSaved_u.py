"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileSaved import *

class Test_bytesFileSaved_u(unittest.TestCase):
    """
        testing class of the BytesFileSaved

            attribute:
                bytesFileSaved: class to test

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
        self.bytesFileSaved = BytesFileSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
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
            event="bytes file saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileSaved, BytesFileSaved)
        assert isinstance(self.bytesFileSaved, FileStorageEvent)
        assert isinstance(self.bytesFileSaved, ClassStorageEvent)
        assert isinstance(self.bytesFileSaved, BytesFileEvent)
        assert isinstance(self.bytesFileSaved, ClassEvent)
        assert isinstance(self.bytesFileSaved, Event)
        assert isinstance(self.bytesFileSaved, MainClass)
        assert isinstance(self.bytesFileSaved, Exception)

        assert self.bytesFileSaved.id == 1
        assert self.bytesFileSaved.storageName == "sqlite_store"
        assert self.bytesFileSaved.storageAction == "save"
        assert self.bytesFileSaved.targetFilePath == "data/report.bin"
        assert self.bytesFileSaved.targetFileName == "report.bin"
        assert self.bytesFileSaved.targetFileSize == 100
        assert self.bytesFileSaved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileSaved.targetId == 42
        assert self.bytesFileSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileSaved.eventType == "bytesFileStorageEvent"
        assert self.bytesFileSaved.event == "bytes file saved"
        assert self.bytesFileSaved.classType == "BytesFileSaved"
        assert self.bytesFileSaved.className == "BytesFileSaved"
        assert self.bytesFileSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileStorageEvent"
        assert defaultEvt.event == "bytes file saved"
        assert defaultEvt.classType == "BytesFileSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileSaved):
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
            BytesFileSaved(storageName=123)
        with self.assertRaises(TypeError):
            BytesFileSaved(storageAction=123)
        with self.assertRaises(TypeError):
            BytesFileSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileSaved.to_dict()
        createdEvent = BytesFileSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileSaved.to_json()
        createdEvent = BytesFileSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileSaved.to_bytes()
        createdEvent = BytesFileSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileSaved.set_target_from_file, self.bytesFileSaved.set_target_from_instance):
            self.bytesFileSaved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileSaved.targetId == 55
            assert self.bytesFileSaved.targetClassUuid == sourceFile.uuid
            assert self.bytesFileSaved.targetClassName == "CustomFile"
            assert self.bytesFileSaved.targetClassId == 12
            assert self.bytesFileSaved.targetClassCode == 0x120
            assert self.bytesFileSaved.targetFilePath == sourceFile.filePath
            assert self.bytesFileSaved.targetFileName == sourceFile.fileName
            assert self.bytesFileSaved.targetFileSize == sourceFile.fileSize
            assert self.bytesFileSaved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileSaved.targetId == 55
            assert self.bytesFileSaved.targetFileSize == sourceFile.fileSize

        self.bytesFileSaved.lock()
        assert self.bytesFileSaved.set_target_from_file(sourceFile) == False
        assert self.bytesFileSaved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileSaved.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileSaved.update({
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
        assert self.bytesFileSaved.targetFilePath == "data/updated.bin"
        assert self.bytesFileSaved.targetFileName == "updated.bin"
        assert self.bytesFileSaved.targetFileSize == 88
        assert self.bytesFileSaved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileSaved.targetId == 43
        assert self.bytesFileSaved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileSaved(
            storageName="_identity",
            storageAction="save_identity",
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
            event="bytes file saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSaved_identity",
            description="instance of bytes file saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file saved event_identity",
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
                BytesFileSaved.__init_from_dict__(instance.to_dict()),
                BytesFileSaved.__init_from_json__(instance.to_json()),
                BytesFileSaved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileSaved, FileEvent)
        assert isinstance(self.bytesFileSaved, FileStorageEvent)
        assert isinstance(self.bytesFileSaved, FileSaved)
        assert isinstance(self.bytesFileSaved, BytesFileEvent)
        assert isinstance(self.bytesFileSaved, BytesFileStorageEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileSaved.set_target_from_file, self.bytesFileSaved.set_target_from_instance):
            self.bytesFileSaved.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileSaved.targetClassUuid == sourceFile.uuid
            assert self.bytesFileSaved.targetFilePath == sourceFile.filePath
            assert self.bytesFileSaved.targetBytesIsAnalyzed == True
            assert self.bytesFileSaved.targetBytesFormat == "png"
            assert self.bytesFileSaved.targetBytesIsBinary == True

            checksum = self.bytesFileSaved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileSaved.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileSaved()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileSaved(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileSaved(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileSaved(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileSaved, attrName, newValue)
            assert getattr(self.bytesFileSaved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileSaved, attrName, badValue)

            assert getattr(self.bytesFileSaved, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileSaved, attrName)
            assert getattr(self.bytesFileSaved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileSaved, f"_{attrName}", badValue)
            assert getattr(self.bytesFileSaved, f"check_{attrName}_conformity")() == False
            assert self.bytesFileSaved.check_attributes_conformity() == False
            assert self.bytesFileSaved.to_dict() == {}
            assert str(self.bytesFileSaved) == "class not conform"

            setattr(self.bytesFileSaved, f"_{attrName}", goodValue)
            assert self.bytesFileSaved.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileSaved.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileSaved.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileSaved
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileSaved.to_dict()
        checksum = self.bytesFileSaved.checksum

        assert self.bytesFileSaved.update("not_a_dict") == False
        assert self.bytesFileSaved.update({"unknownKey": 1}) == False
        assert self.bytesFileSaved.from_dict("not_a_dict") == False
        assert self.bytesFileSaved.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileSaved.checksum == checksum

        with mock.patch.object(FileSaved, "to_dict", return_value=False):
            assert self.bytesFileSaved.to_dict() == {}
        with mock.patch.object(FileSaved, "from_dict", return_value=False):
            assert self.bytesFileSaved.from_dict(data) == False
        with mock.patch.object(FileSaved, "check_attributes_conformity", return_value=False):
            assert self.bytesFileSaved.check_attributes_conformity() == False

        self.bytesFileSaved.lock()
        assert self.bytesFileSaved.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileSaved.from_dict(data) == False
