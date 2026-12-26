"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileAppended import *

class Test_bytesFileAppended_u(unittest.TestCase):
    """
        testing class of the BytesFileAppended

            attribute:
                bytesFileAppended: class to test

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
        self.bytesFileAppended = BytesFileAppended(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            fileAction="append",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileWriteEvent",
            event="bytes file appended",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileAppended",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileAppended",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAppendedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileAppended, BytesFileAppended)
        assert isinstance(self.bytesFileAppended, FileWriteEvent)
        assert isinstance(self.bytesFileAppended, FileOperationEvent)
        assert isinstance(self.bytesFileAppended, BytesFileEvent)
        assert isinstance(self.bytesFileAppended, ClassEvent)
        assert isinstance(self.bytesFileAppended, Event)
        assert isinstance(self.bytesFileAppended, MainClass)
        assert isinstance(self.bytesFileAppended, Exception)

        assert self.bytesFileAppended.id == 1
        assert self.bytesFileAppended.targetFilePath == "data/report.bin"
        assert self.bytesFileAppended.fileAction == "append"
        assert self.bytesFileAppended.targetFileSize == 100
        assert self.bytesFileAppended.targetFileName == "report.bin"
        assert self.bytesFileAppended.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileAppended.targetId == 42
        assert self.bytesFileAppended.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileAppended.eventType == "bytesFileWriteEvent"
        assert self.bytesFileAppended.event == "bytes file appended"
        assert self.bytesFileAppended.classType == "BytesFileAppended"
        assert self.bytesFileAppended.className == "BytesFileAppended"
        assert self.bytesFileAppended.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileAppended(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "append"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileWriteEvent"
        assert defaultEvt.event == "bytes file appended"
        assert defaultEvt.classType == "BytesFileAppended"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileAppended):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            BytesFileAppended(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileAppended(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileAppended(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileAppended.to_dict()
        createdEvent = BytesFileAppended.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "append"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAppended.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileAppended.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileAppended.to_json()
        createdEvent = BytesFileAppended.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAppended.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileAppended.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileAppended.to_bytes()
        createdEvent = BytesFileAppended.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAppended.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileAppended.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileAppended.set_target_from_file, self.bytesFileAppended.set_target_from_instance):
            self.bytesFileAppended.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAppended.targetId == 55
            assert self.bytesFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAppended.targetClassName == "CustomFile"
            assert self.bytesFileAppended.targetClassId == 12
            assert self.bytesFileAppended.targetClassCode == 0x120
            assert self.bytesFileAppended.targetFileSize == sourceFile.fileSize
            assert self.bytesFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesFileAppended.targetFileName == sourceFile.fileName
            assert self.bytesFileAppended.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileAppended.lock()
        assert self.bytesFileAppended.set_target_from_file(sourceFile) == False
        assert self.bytesFileAppended.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileAppended.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileAppended.update({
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
        assert self.bytesFileAppended.targetFileSize == 88
        assert self.bytesFileAppended.targetFilePath == "data/updated.bin"
        assert self.bytesFileAppended.targetFileName == "updated.bin"
        assert self.bytesFileAppended.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileAppended.targetId == 43
        assert self.bytesFileAppended.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileAppended(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="bytes file appended_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAppended_identity",
            description="instance of bytes file appended event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAppended_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file appended event_identity",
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
                BytesFileAppended.__init_from_dict__(instance.to_dict()),
                BytesFileAppended.__init_from_json__(instance.to_json()),
                BytesFileAppended.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileAppended, FileEvent)
        assert isinstance(self.bytesFileAppended, FileOperationEvent)
        assert isinstance(self.bytesFileAppended, FileWriteEvent)
        assert isinstance(self.bytesFileAppended, FileAppended)
        assert isinstance(self.bytesFileAppended, BytesFileEvent)
        assert isinstance(self.bytesFileAppended, BytesFileOperationEvent)
        assert isinstance(self.bytesFileAppended, BytesFileWriteEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileAppended.set_target_from_file, self.bytesFileAppended.set_target_from_instance):
            self.bytesFileAppended.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesFileAppended.targetBytesIsAnalyzed == True
            assert self.bytesFileAppended.targetBytesFormat == "png"
            assert self.bytesFileAppended.targetBytesIsBinary == True

            checksum = self.bytesFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileAppended.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileAppended()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileAppended(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileAppended(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileAppended(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileAppended, attrName, newValue)
            assert getattr(self.bytesFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileAppended, attrName, badValue)

            assert getattr(self.bytesFileAppended, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileAppended, attrName)
            assert getattr(self.bytesFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileAppended, f"_{attrName}", badValue)
            assert getattr(self.bytesFileAppended, f"check_{attrName}_conformity")() == False
            assert self.bytesFileAppended.check_attributes_conformity() == False
            assert self.bytesFileAppended.to_dict() == {}
            assert str(self.bytesFileAppended) == "class not conform"

            setattr(self.bytesFileAppended, f"_{attrName}", goodValue)
            assert self.bytesFileAppended.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileAppended.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileAppended.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileAppended
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileAppended.to_dict()
        checksum = self.bytesFileAppended.checksum

        assert self.bytesFileAppended.update("not_a_dict") == False
        assert self.bytesFileAppended.update({"unknownKey": 1}) == False
        assert self.bytesFileAppended.from_dict("not_a_dict") == False
        assert self.bytesFileAppended.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAppended.checksum == checksum

        with mock.patch.object(FileAppended, "to_dict", return_value=False):
            assert self.bytesFileAppended.to_dict() == {}
        with mock.patch.object(FileAppended, "from_dict", return_value=False):
            assert self.bytesFileAppended.from_dict(data) == False
        with mock.patch.object(FileAppended, "check_attributes_conformity", return_value=False):
            assert self.bytesFileAppended.check_attributes_conformity() == False

        self.bytesFileAppended.lock()
        assert self.bytesFileAppended.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAppended.from_dict(data) == False
