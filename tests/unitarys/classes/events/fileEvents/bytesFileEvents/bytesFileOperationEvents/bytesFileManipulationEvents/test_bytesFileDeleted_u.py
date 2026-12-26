"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileDeleted import *

class Test_bytesFileDeleted_u(unittest.TestCase):
    """
        testing class of the BytesFileDeleted

            attribute:
                bytesFileDeleted: class to test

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
        self.bytesFileDeleted = BytesFileDeleted(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileManipulationEvent",
            event="bytes file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileDeleted, BytesFileDeleted)
        assert isinstance(self.bytesFileDeleted, FileManipulationEvent)
        assert isinstance(self.bytesFileDeleted, FileOperationEvent)
        assert isinstance(self.bytesFileDeleted, BytesFileEvent)
        assert isinstance(self.bytesFileDeleted, ClassEvent)
        assert isinstance(self.bytesFileDeleted, Event)
        assert isinstance(self.bytesFileDeleted, MainClass)
        assert isinstance(self.bytesFileDeleted, Exception)

        assert self.bytesFileDeleted.id == 1
        assert self.bytesFileDeleted.targetFilePath == "data/report.bin"
        assert self.bytesFileDeleted.fileAction == "delete"
        assert self.bytesFileDeleted.destinationPath == ""
        assert self.bytesFileDeleted.targetFileSize == 100
        assert self.bytesFileDeleted.targetFileName == "report.bin"
        assert self.bytesFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileDeleted.targetId == 42
        assert self.bytesFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileDeleted.eventType == "bytesFileManipulationEvent"
        assert self.bytesFileDeleted.event == "bytes file deleted"
        assert self.bytesFileDeleted.classType == "BytesFileDeleted"
        assert self.bytesFileDeleted.className == "BytesFileDeleted"
        assert self.bytesFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileManipulationEvent"
        assert defaultEvt.event == "bytes file deleted"
        assert defaultEvt.classType == "BytesFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileDeleted):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileDeleted.to_dict()
        createdEvent = BytesFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileDeleted.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileDeleted.to_json()
        createdEvent = BytesFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileDeleted.to_bytes()
        createdEvent = BytesFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileDeleted.set_target_from_file, self.bytesFileDeleted.set_target_from_instance):
            self.bytesFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDeleted.targetId == 55
            assert self.bytesFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDeleted.targetClassName == "CustomFile"
            assert self.bytesFileDeleted.targetClassId == 12
            assert self.bytesFileDeleted.targetClassCode == 0x120
            assert self.bytesFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.bytesFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesFileDeleted.targetFileName == sourceFile.fileName
            assert self.bytesFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileDeleted.lock()
        assert self.bytesFileDeleted.set_target_from_file(sourceFile) == False
        assert self.bytesFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileDeleted.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileDeleted.targetFileSize == 88
        assert self.bytesFileDeleted.targetFilePath == "data/updated.bin"
        assert self.bytesFileDeleted.targetFileName == "updated.bin"
        assert self.bytesFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileDeleted.targetId == 43
        assert self.bytesFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileDeleted(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="bytes file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of bytes file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file deleted event_identity",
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
                BytesFileDeleted.__init_from_dict__(instance.to_dict()),
                BytesFileDeleted.__init_from_json__(instance.to_json()),
                BytesFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileDeleted, FileEvent)
        assert isinstance(self.bytesFileDeleted, FileOperationEvent)
        assert isinstance(self.bytesFileDeleted, FileManipulationEvent)
        assert isinstance(self.bytesFileDeleted, FileDeleted)
        assert isinstance(self.bytesFileDeleted, BytesFileEvent)
        assert isinstance(self.bytesFileDeleted, BytesFileOperationEvent)
        assert isinstance(self.bytesFileDeleted, BytesFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileDeleted.set_target_from_file, self.bytesFileDeleted.set_target_from_instance):
            self.bytesFileDeleted.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDeleted.targetFilePath == sourceFile.filePath
            assert self.bytesFileDeleted.targetBytesIsAnalyzed == True
            assert self.bytesFileDeleted.targetBytesFormat == "png"
            assert self.bytesFileDeleted.targetBytesIsBinary == True

            checksum = self.bytesFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileDeleted.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileDeleted()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileDeleted(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileDeleted(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileDeleted(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileDeleted, attrName, newValue)
            assert getattr(self.bytesFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileDeleted, attrName, badValue)

            assert getattr(self.bytesFileDeleted, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileDeleted, attrName)
            assert getattr(self.bytesFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.bytesFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.bytesFileDeleted.check_attributes_conformity() == False
            assert self.bytesFileDeleted.to_dict() == {}
            assert str(self.bytesFileDeleted) == "class not conform"

            setattr(self.bytesFileDeleted, f"_{attrName}", goodValue)
            assert self.bytesFileDeleted.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileDeleted.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileDeleted.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileDeleted
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileDeleted.to_dict()
        checksum = self.bytesFileDeleted.checksum

        assert self.bytesFileDeleted.update("not_a_dict") == False
        assert self.bytesFileDeleted.update({"unknownKey": 1}) == False
        assert self.bytesFileDeleted.from_dict("not_a_dict") == False
        assert self.bytesFileDeleted.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDeleted.checksum == checksum

        with mock.patch.object(FileDeleted, "to_dict", return_value=False):
            assert self.bytesFileDeleted.to_dict() == {}
        with mock.patch.object(FileDeleted, "from_dict", return_value=False):
            assert self.bytesFileDeleted.from_dict(data) == False
        with mock.patch.object(FileDeleted, "check_attributes_conformity", return_value=False):
            assert self.bytesFileDeleted.check_attributes_conformity() == False

        self.bytesFileDeleted.lock()
        assert self.bytesFileDeleted.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDeleted.from_dict(data) == False
