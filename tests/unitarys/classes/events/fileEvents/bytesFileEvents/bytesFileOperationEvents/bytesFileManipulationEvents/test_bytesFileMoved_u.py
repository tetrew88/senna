"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileMoved import *

class Test_bytesFileMoved_u(unittest.TestCase):
    """
        testing class of the BytesFileMoved

            attribute:
                bytesFileMoved: class to test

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
        self.bytesFileMoved = BytesFileMoved(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="move",
            destinationPath="data/archive/report.bin",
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
            event="bytes file moved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileMoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileMoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileMoved, BytesFileMoved)
        assert isinstance(self.bytesFileMoved, FileManipulationEvent)
        assert isinstance(self.bytesFileMoved, FileOperationEvent)
        assert isinstance(self.bytesFileMoved, BytesFileEvent)
        assert isinstance(self.bytesFileMoved, ClassEvent)
        assert isinstance(self.bytesFileMoved, Event)
        assert isinstance(self.bytesFileMoved, MainClass)
        assert isinstance(self.bytesFileMoved, Exception)

        assert self.bytesFileMoved.id == 1
        assert self.bytesFileMoved.targetFilePath == "data/report.bin"
        assert self.bytesFileMoved.fileAction == "move"
        assert self.bytesFileMoved.destinationPath == "data/archive/report.bin"
        assert self.bytesFileMoved.targetFileSize == 100
        assert self.bytesFileMoved.targetFileName == "report.bin"
        assert self.bytesFileMoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileMoved.targetId == 42
        assert self.bytesFileMoved.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileMoved.eventType == "bytesFileManipulationEvent"
        assert self.bytesFileMoved.event == "bytes file moved"
        assert self.bytesFileMoved.classType == "BytesFileMoved"
        assert self.bytesFileMoved.className == "BytesFileMoved"
        assert self.bytesFileMoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileMoved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "move"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileManipulationEvent"
        assert defaultEvt.event == "bytes file moved"
        assert defaultEvt.classType == "BytesFileMoved"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileMoved):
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
            BytesFileMoved(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileMoved(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileMoved(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesFileMoved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileMoved.to_dict()
        createdEvent = BytesFileMoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileMoved.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileMoved.to_json()
        createdEvent = BytesFileMoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileMoved.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileMoved.to_bytes()
        createdEvent = BytesFileMoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileMoved.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileMoved.set_target_from_file, self.bytesFileMoved.set_target_from_instance):
            self.bytesFileMoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileMoved.targetId == 55
            assert self.bytesFileMoved.targetClassUuid == sourceFile.uuid
            assert self.bytesFileMoved.targetClassName == "CustomFile"
            assert self.bytesFileMoved.targetClassId == 12
            assert self.bytesFileMoved.targetClassCode == 0x120
            assert self.bytesFileMoved.targetFileSize == sourceFile.fileSize
            assert self.bytesFileMoved.targetFilePath == sourceFile.filePath
            assert self.bytesFileMoved.targetFileName == sourceFile.fileName
            assert self.bytesFileMoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileMoved.lock()
        assert self.bytesFileMoved.set_target_from_file(sourceFile) == False
        assert self.bytesFileMoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileMoved.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileMoved.update({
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
        assert self.bytesFileMoved.targetFileSize == 88
        assert self.bytesFileMoved.targetFilePath == "data/updated.bin"
        assert self.bytesFileMoved.targetFileName == "updated.bin"
        assert self.bytesFileMoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileMoved.targetId == 43
        assert self.bytesFileMoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileMoved(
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
            event="bytes file moved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMoved_identity",
            description="instance of bytes file moved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file moved event_identity",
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
                BytesFileMoved.__init_from_dict__(instance.to_dict()),
                BytesFileMoved.__init_from_json__(instance.to_json()),
                BytesFileMoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileMoved, FileEvent)
        assert isinstance(self.bytesFileMoved, FileOperationEvent)
        assert isinstance(self.bytesFileMoved, FileManipulationEvent)
        assert isinstance(self.bytesFileMoved, FileMoved)
        assert isinstance(self.bytesFileMoved, BytesFileEvent)
        assert isinstance(self.bytesFileMoved, BytesFileOperationEvent)
        assert isinstance(self.bytesFileMoved, BytesFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileMoved.set_target_from_file, self.bytesFileMoved.set_target_from_instance):
            self.bytesFileMoved.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileMoved.targetClassUuid == sourceFile.uuid
            assert self.bytesFileMoved.targetFilePath == sourceFile.filePath
            assert self.bytesFileMoved.targetBytesIsAnalyzed == True
            assert self.bytesFileMoved.targetBytesFormat == "png"
            assert self.bytesFileMoved.targetBytesIsBinary == True

            checksum = self.bytesFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileMoved.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileMoved()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileMoved(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileMoved(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileMoved(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileMoved, attrName, newValue)
            assert getattr(self.bytesFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileMoved, attrName, badValue)

            assert getattr(self.bytesFileMoved, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileMoved, attrName)
            assert getattr(self.bytesFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileMoved, f"_{attrName}", badValue)
            assert getattr(self.bytesFileMoved, f"check_{attrName}_conformity")() == False
            assert self.bytesFileMoved.check_attributes_conformity() == False
            assert self.bytesFileMoved.to_dict() == {}
            assert str(self.bytesFileMoved) == "class not conform"

            setattr(self.bytesFileMoved, f"_{attrName}", goodValue)
            assert self.bytesFileMoved.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileMoved.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileMoved.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileMoved
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileMoved.to_dict()
        checksum = self.bytesFileMoved.checksum

        assert self.bytesFileMoved.update("not_a_dict") == False
        assert self.bytesFileMoved.update({"unknownKey": 1}) == False
        assert self.bytesFileMoved.from_dict("not_a_dict") == False
        assert self.bytesFileMoved.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileMoved.checksum == checksum

        with mock.patch.object(FileMoved, "to_dict", return_value=False):
            assert self.bytesFileMoved.to_dict() == {}
        with mock.patch.object(FileMoved, "from_dict", return_value=False):
            assert self.bytesFileMoved.from_dict(data) == False
        with mock.patch.object(FileMoved, "check_attributes_conformity", return_value=False):
            assert self.bytesFileMoved.check_attributes_conformity() == False

        self.bytesFileMoved.lock()
        assert self.bytesFileMoved.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileMoved.from_dict(data) == False
