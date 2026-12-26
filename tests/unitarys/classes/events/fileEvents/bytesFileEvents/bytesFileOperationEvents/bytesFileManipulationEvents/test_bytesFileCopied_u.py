"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileCopied import *

class Test_bytesFileCopied_u(unittest.TestCase):
    """
        testing class of the BytesFileCopied

            attribute:
                bytesFileCopied: class to test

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
        self.bytesFileCopied = BytesFileCopied(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="copy",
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
            event="bytes file copied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileCopied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileCopied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCopiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileCopied, BytesFileCopied)
        assert isinstance(self.bytesFileCopied, FileManipulationEvent)
        assert isinstance(self.bytesFileCopied, FileOperationEvent)
        assert isinstance(self.bytesFileCopied, BytesFileEvent)
        assert isinstance(self.bytesFileCopied, ClassEvent)
        assert isinstance(self.bytesFileCopied, Event)
        assert isinstance(self.bytesFileCopied, MainClass)
        assert isinstance(self.bytesFileCopied, Exception)

        assert self.bytesFileCopied.id == 1
        assert self.bytesFileCopied.targetFilePath == "data/report.bin"
        assert self.bytesFileCopied.fileAction == "copy"
        assert self.bytesFileCopied.destinationPath == "data/archive/report.bin"
        assert self.bytesFileCopied.targetFileSize == 100
        assert self.bytesFileCopied.targetFileName == "report.bin"
        assert self.bytesFileCopied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileCopied.targetId == 42
        assert self.bytesFileCopied.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileCopied.eventType == "bytesFileManipulationEvent"
        assert self.bytesFileCopied.event == "bytes file copied"
        assert self.bytesFileCopied.classType == "BytesFileCopied"
        assert self.bytesFileCopied.className == "BytesFileCopied"
        assert self.bytesFileCopied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileCopied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "copy"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileManipulationEvent"
        assert defaultEvt.event == "bytes file copied"
        assert defaultEvt.classType == "BytesFileCopied"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileCopied):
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
            BytesFileCopied(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileCopied(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileCopied(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesFileCopied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileCopied.to_dict()
        createdEvent = BytesFileCopied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileCopied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileCopied.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileCopied.to_json()
        createdEvent = BytesFileCopied.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileCopied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileCopied.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileCopied.to_bytes()
        createdEvent = BytesFileCopied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileCopied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileCopied.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileCopied.set_target_from_file, self.bytesFileCopied.set_target_from_instance):
            self.bytesFileCopied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileCopied.targetId == 55
            assert self.bytesFileCopied.targetClassUuid == sourceFile.uuid
            assert self.bytesFileCopied.targetClassName == "CustomFile"
            assert self.bytesFileCopied.targetClassId == 12
            assert self.bytesFileCopied.targetClassCode == 0x120
            assert self.bytesFileCopied.targetFileSize == sourceFile.fileSize
            assert self.bytesFileCopied.targetFilePath == sourceFile.filePath
            assert self.bytesFileCopied.targetFileName == sourceFile.fileName
            assert self.bytesFileCopied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileCopied.lock()
        assert self.bytesFileCopied.set_target_from_file(sourceFile) == False
        assert self.bytesFileCopied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileCopied.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileCopied.update({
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
        assert self.bytesFileCopied.targetFileSize == 88
        assert self.bytesFileCopied.targetFilePath == "data/updated.bin"
        assert self.bytesFileCopied.targetFileName == "updated.bin"
        assert self.bytesFileCopied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileCopied.targetId == 43
        assert self.bytesFileCopied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileCopied(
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
            event="bytes file copied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCopied_identity",
            description="instance of bytes file copied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCopied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file copied event_identity",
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
                BytesFileCopied.__init_from_dict__(instance.to_dict()),
                BytesFileCopied.__init_from_json__(instance.to_json()),
                BytesFileCopied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileCopied, FileEvent)
        assert isinstance(self.bytesFileCopied, FileOperationEvent)
        assert isinstance(self.bytesFileCopied, FileManipulationEvent)
        assert isinstance(self.bytesFileCopied, FileCopied)
        assert isinstance(self.bytesFileCopied, BytesFileEvent)
        assert isinstance(self.bytesFileCopied, BytesFileOperationEvent)
        assert isinstance(self.bytesFileCopied, BytesFileManipulationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileCopied.set_target_from_file, self.bytesFileCopied.set_target_from_instance):
            self.bytesFileCopied.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileCopied.targetClassUuid == sourceFile.uuid
            assert self.bytesFileCopied.targetFilePath == sourceFile.filePath
            assert self.bytesFileCopied.targetBytesIsAnalyzed == True
            assert self.bytesFileCopied.targetBytesFormat == "png"
            assert self.bytesFileCopied.targetBytesIsBinary == True

            checksum = self.bytesFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileCopied.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileCopied()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileCopied(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileCopied(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileCopied(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileCopied, attrName, newValue)
            assert getattr(self.bytesFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileCopied, attrName, badValue)

            assert getattr(self.bytesFileCopied, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileCopied, attrName)
            assert getattr(self.bytesFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileCopied, f"_{attrName}", badValue)
            assert getattr(self.bytesFileCopied, f"check_{attrName}_conformity")() == False
            assert self.bytesFileCopied.check_attributes_conformity() == False
            assert self.bytesFileCopied.to_dict() == {}
            assert str(self.bytesFileCopied) == "class not conform"

            setattr(self.bytesFileCopied, f"_{attrName}", goodValue)
            assert self.bytesFileCopied.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileCopied.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileCopied.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileCopied
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileCopied.to_dict()
        checksum = self.bytesFileCopied.checksum

        assert self.bytesFileCopied.update("not_a_dict") == False
        assert self.bytesFileCopied.update({"unknownKey": 1}) == False
        assert self.bytesFileCopied.from_dict("not_a_dict") == False
        assert self.bytesFileCopied.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileCopied.checksum == checksum

        with mock.patch.object(FileCopied, "to_dict", return_value=False):
            assert self.bytesFileCopied.to_dict() == {}
        with mock.patch.object(FileCopied, "from_dict", return_value=False):
            assert self.bytesFileCopied.from_dict(data) == False
        with mock.patch.object(FileCopied, "check_attributes_conformity", return_value=False):
            assert self.bytesFileCopied.check_attributes_conformity() == False

        self.bytesFileCopied.lock()
        assert self.bytesFileCopied.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileCopied.from_dict(data) == False
