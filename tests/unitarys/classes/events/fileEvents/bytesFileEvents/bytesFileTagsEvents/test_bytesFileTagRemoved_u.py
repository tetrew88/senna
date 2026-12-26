"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagRemoved import *

class Test_bytesFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the BytesFileTagRemoved

            attribute:
                bytesFileTagRemoved: class to test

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
        self.bytesFileTagRemoved = BytesFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="bytesFileTagRemoved",
            event="bytes file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileTagRemoved, BytesFileTagRemoved)
        assert isinstance(self.bytesFileTagRemoved, FileTagsEvent)
        assert isinstance(self.bytesFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.bytesFileTagRemoved, BytesFileEvent)
        assert isinstance(self.bytesFileTagRemoved, ClassEvent)
        assert isinstance(self.bytesFileTagRemoved, Event)
        assert isinstance(self.bytesFileTagRemoved, MainClass)
        assert isinstance(self.bytesFileTagRemoved, Exception)

        assert self.bytesFileTagRemoved.id == 1
        assert self.bytesFileTagRemoved.targetTag == "deprecated_tag"
        assert self.bytesFileTagRemoved.tagAction == "removed"
        assert self.bytesFileTagRemoved.targetFilePath == "data/report.bin"
        assert self.bytesFileTagRemoved.targetFileName == "report.bin"
        assert self.bytesFileTagRemoved.targetFileSize == 100
        assert self.bytesFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileTagRemoved.targetId == 42
        assert self.bytesFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.bytesFileTagRemoved.targetClassId == 10
        assert self.bytesFileTagRemoved.targetClassCode == 0x100
        assert self.bytesFileTagRemoved.eventType == "bytesFileTagRemoved"
        assert self.bytesFileTagRemoved.event == "bytes file tag removed"
        assert self.bytesFileTagRemoved.classType == "BytesFileTagRemoved"
        assert self.bytesFileTagRemoved.className == "BytesFileTagRemoved"
        assert self.bytesFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = BytesFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "bytesFileTagsEvent"
        assert defaultFileTagRemoved.event == "bytes file tag removed"
        assert defaultFileTagRemoved.classType == "BytesFileTagRemoved"
        assert defaultFileTagRemoved.className == "BytesFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(BytesFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(BytesFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            BytesFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            BytesFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            BytesFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileTagRemoved.to_dict()
        createdEvent = BytesFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileTagRemoved.to_json()
        createdEvent = BytesFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesFileTagRemoved.id
        assert createdEvent.targetTag == self.bytesFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.bytesFileTagRemoved.tagAction
        assert createdEvent.targetId == self.bytesFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileTagRemoved.to_bytes()
        createdEvent = BytesFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesFileTagRemoved.id
        assert createdEvent.targetTag == self.bytesFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.bytesFileTagRemoved.tagAction
        assert createdEvent.targetId == self.bytesFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileTagRemoved.set_target_from_file, self.bytesFileTagRemoved.set_target_from_instance):
            self.bytesFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTagRemoved.targetId == 55
            assert self.bytesFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTagRemoved.targetClassName == "CustomFile"
            assert self.bytesFileTagRemoved.targetClassId == 12
            assert self.bytesFileTagRemoved.targetClassCode == 0x120
            assert self.bytesFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.bytesFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.bytesFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.bytesFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileTagRemoved.targetId == 55
            assert self.bytesFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.bytesFileTagRemoved.lock()
        assert self.bytesFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.bytesFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileTagRemoved.update({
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
        assert self.bytesFileTagRemoved.targetFilePath == "data/updated.bin"
        assert self.bytesFileTagRemoved.targetFileName == "updated.bin"
        assert self.bytesFileTagRemoved.targetFileSize == 88
        assert self.bytesFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileTagRemoved.targetId == 43
        assert self.bytesFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of bytes file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file tag removed event_identity",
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
                BytesFileTagRemoved.__init_from_dict__(instance.to_dict()),
                BytesFileTagRemoved.__init_from_json__(instance.to_json()),
                BytesFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileTagRemoved, FileEvent)
        assert isinstance(self.bytesFileTagRemoved, FileTagsEvent)
        assert isinstance(self.bytesFileTagRemoved, FileTagRemoved)
        assert isinstance(self.bytesFileTagRemoved, BytesFileEvent)
        assert isinstance(self.bytesFileTagRemoved, BytesFileTagsEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileTagRemoved.set_target_from_file, self.bytesFileTagRemoved.set_target_from_instance):
            self.bytesFileTagRemoved.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.bytesFileTagRemoved.targetBytesIsAnalyzed == True
            assert self.bytesFileTagRemoved.targetBytesFormat == "png"
            assert self.bytesFileTagRemoved.targetBytesIsBinary == True

            checksum = self.bytesFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileTagRemoved.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileTagRemoved()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileTagRemoved(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileTagRemoved(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileTagRemoved(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileTagRemoved, attrName, newValue)
            assert getattr(self.bytesFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileTagRemoved, attrName, badValue)

            assert getattr(self.bytesFileTagRemoved, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileTagRemoved, attrName)
            assert getattr(self.bytesFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.bytesFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.bytesFileTagRemoved.check_attributes_conformity() == False
            assert self.bytesFileTagRemoved.to_dict() == {}
            assert str(self.bytesFileTagRemoved) == "class not conform"

            setattr(self.bytesFileTagRemoved, f"_{attrName}", goodValue)
            assert self.bytesFileTagRemoved.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileTagRemoved.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileTagRemoved.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileTagRemoved
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileTagRemoved.to_dict()
        checksum = self.bytesFileTagRemoved.checksum

        assert self.bytesFileTagRemoved.update("not_a_dict") == False
        assert self.bytesFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.bytesFileTagRemoved.from_dict("not_a_dict") == False
        assert self.bytesFileTagRemoved.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTagRemoved.checksum == checksum

        with mock.patch.object(FileTagRemoved, "to_dict", return_value=False):
            assert self.bytesFileTagRemoved.to_dict() == {}
        with mock.patch.object(FileTagRemoved, "from_dict", return_value=False):
            assert self.bytesFileTagRemoved.from_dict(data) == False
        with mock.patch.object(FileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.bytesFileTagRemoved.check_attributes_conformity() == False

        self.bytesFileTagRemoved.lock()
        assert self.bytesFileTagRemoved.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTagRemoved.from_dict(data) == False
