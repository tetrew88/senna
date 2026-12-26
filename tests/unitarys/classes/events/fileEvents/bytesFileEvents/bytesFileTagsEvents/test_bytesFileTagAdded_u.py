"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagAdded import *

class Test_bytesFileTagAdded_u(unittest.TestCase):
    """
        testing class of the BytesFileTagAdded

            attribute:
                bytesFileTagAdded: class to test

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
        self.bytesFileTagAdded = BytesFileTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="bytesFileTagAdded",
            event="bytes file tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileTagAdded, BytesFileTagAdded)
        assert isinstance(self.bytesFileTagAdded, FileTagsEvent)
        assert isinstance(self.bytesFileTagAdded, ClassTagsEvent)
        assert isinstance(self.bytesFileTagAdded, BytesFileEvent)
        assert isinstance(self.bytesFileTagAdded, ClassEvent)
        assert isinstance(self.bytesFileTagAdded, Event)
        assert isinstance(self.bytesFileTagAdded, MainClass)
        assert isinstance(self.bytesFileTagAdded, Exception)

        assert self.bytesFileTagAdded.id == 1
        assert self.bytesFileTagAdded.targetTag == "production_ready"
        assert self.bytesFileTagAdded.tagAction == "added"
        assert self.bytesFileTagAdded.targetFilePath == "data/report.bin"
        assert self.bytesFileTagAdded.targetFileName == "report.bin"
        assert self.bytesFileTagAdded.targetFileSize == 100
        assert self.bytesFileTagAdded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileTagAdded.targetId == 42
        assert self.bytesFileTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileTagAdded.targetClassName == "TestTargetFile"
        assert self.bytesFileTagAdded.targetClassId == 10
        assert self.bytesFileTagAdded.targetClassCode == 0x100
        assert self.bytesFileTagAdded.eventType == "bytesFileTagAdded"
        assert self.bytesFileTagAdded.event == "bytes file tag added"
        assert self.bytesFileTagAdded.classType == "BytesFileTagAdded"
        assert self.bytesFileTagAdded.className == "BytesFileTagAdded"
        assert self.bytesFileTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagAdded = BytesFileTagAdded(readOnly=False)
        assert defaultFileTagAdded.id == 0
        assert defaultFileTagAdded.targetTag == ""
        assert defaultFileTagAdded.tagAction == "added"
        assert defaultFileTagAdded.targetId == 0
        assert defaultFileTagAdded.targetClassUuid == ""
        assert defaultFileTagAdded.eventType == "bytesFileTagsEvent"
        assert defaultFileTagAdded.event == "bytes file tag added"
        assert defaultFileTagAdded.classType == "BytesFileTagAdded"
        assert defaultFileTagAdded.className == "BytesFileTagAdded"
        assert defaultFileTagAdded.isConform == True

        with self.assertRaises(BytesFileTagAdded):
            raise defaultFileTagAdded

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagAdded
        with self.assertRaises(BytesFileEvent):
            raise defaultFileTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFileTagAdded

        with self.assertRaises(Event):
            raise defaultFileTagAdded

        with self.assertRaises(TypeError):
            BytesFileTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            BytesFileTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            BytesFileTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileTagAdded.to_dict()
        createdEvent = BytesFileTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileTagAdded)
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
        assert createdEvent.eventType == "bytesFileTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesFileTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileTagAdded.to_json()
        createdEvent = BytesFileTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesFileTagAdded.id
        assert createdEvent.targetTag == self.bytesFileTagAdded.targetTag
        assert createdEvent.tagAction == self.bytesFileTagAdded.tagAction
        assert createdEvent.targetId == self.bytesFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesFileTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileTagAdded.to_bytes()
        createdEvent = BytesFileTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.bytesFileTagAdded.id
        assert createdEvent.targetTag == self.bytesFileTagAdded.targetTag
        assert createdEvent.tagAction == self.bytesFileTagAdded.tagAction
        assert createdEvent.targetId == self.bytesFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesFileTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileTagAdded.set_target_from_file, self.bytesFileTagAdded.set_target_from_instance):
            self.bytesFileTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTagAdded.targetId == 55
            assert self.bytesFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTagAdded.targetClassName == "CustomFile"
            assert self.bytesFileTagAdded.targetClassId == 12
            assert self.bytesFileTagAdded.targetClassCode == 0x120
            assert self.bytesFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.bytesFileTagAdded.targetFileName == sourceFile.fileName
            assert self.bytesFileTagAdded.targetFileSize == sourceFile.fileSize
            assert self.bytesFileTagAdded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileTagAdded.targetId == 55
            assert self.bytesFileTagAdded.targetFileSize == sourceFile.fileSize

        self.bytesFileTagAdded.lock()
        assert self.bytesFileTagAdded.set_target_from_file(sourceFile) == False
        assert self.bytesFileTagAdded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileTagAdded.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileTagAdded.update({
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
        assert self.bytesFileTagAdded.targetFilePath == "data/updated.bin"
        assert self.bytesFileTagAdded.targetFileName == "updated.bin"
        assert self.bytesFileTagAdded.targetFileSize == 88
        assert self.bytesFileTagAdded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileTagAdded.targetId == 43
        assert self.bytesFileTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="bytes file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of bytes file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file tag added event_identity",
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
                BytesFileTagAdded.__init_from_dict__(instance.to_dict()),
                BytesFileTagAdded.__init_from_json__(instance.to_json()),
                BytesFileTagAdded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileTagAdded, FileEvent)
        assert isinstance(self.bytesFileTagAdded, FileTagsEvent)
        assert isinstance(self.bytesFileTagAdded, FileTagAdded)
        assert isinstance(self.bytesFileTagAdded, BytesFileEvent)
        assert isinstance(self.bytesFileTagAdded, BytesFileTagsEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileTagAdded.set_target_from_file, self.bytesFileTagAdded.set_target_from_instance):
            self.bytesFileTagAdded.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.bytesFileTagAdded.targetBytesIsAnalyzed == True
            assert self.bytesFileTagAdded.targetBytesFormat == "png"
            assert self.bytesFileTagAdded.targetBytesIsBinary == True

            checksum = self.bytesFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileTagAdded.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileTagAdded()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileTagAdded(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileTagAdded(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileTagAdded(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileTagAdded, attrName, newValue)
            assert getattr(self.bytesFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileTagAdded, attrName, badValue)

            assert getattr(self.bytesFileTagAdded, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileTagAdded, attrName)
            assert getattr(self.bytesFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.bytesFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.bytesFileTagAdded.check_attributes_conformity() == False
            assert self.bytesFileTagAdded.to_dict() == {}
            assert str(self.bytesFileTagAdded) == "class not conform"

            setattr(self.bytesFileTagAdded, f"_{attrName}", goodValue)
            assert self.bytesFileTagAdded.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileTagAdded.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileTagAdded.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileTagAdded
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileTagAdded.to_dict()
        checksum = self.bytesFileTagAdded.checksum

        assert self.bytesFileTagAdded.update("not_a_dict") == False
        assert self.bytesFileTagAdded.update({"unknownKey": 1}) == False
        assert self.bytesFileTagAdded.from_dict("not_a_dict") == False
        assert self.bytesFileTagAdded.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTagAdded.checksum == checksum

        with mock.patch.object(FileTagAdded, "to_dict", return_value=False):
            assert self.bytesFileTagAdded.to_dict() == {}
        with mock.patch.object(FileTagAdded, "from_dict", return_value=False):
            assert self.bytesFileTagAdded.from_dict(data) == False
        with mock.patch.object(FileTagAdded, "check_attributes_conformity", return_value=False):
            assert self.bytesFileTagAdded.check_attributes_conformity() == False

        self.bytesFileTagAdded.lock()
        assert self.bytesFileTagAdded.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTagAdded.from_dict(data) == False
