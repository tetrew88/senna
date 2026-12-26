"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFilePathUpdated import *

class Test_bytesFilePathUpdated_u(unittest.TestCase):
    """
        testing class of the BytesFilePathUpdated

            attribute:
                bytesFilePathUpdated: class to test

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
        self.bytesFilePathUpdated = BytesFilePathUpdated(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            eventType="bytesFileMetadataEvent",
            event="bytes file path updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFilePathUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFilePathUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePathUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFilePathUpdated, BytesFilePathUpdated)
        assert isinstance(self.bytesFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFilePathUpdated, ClassMetadataEvent)
        assert isinstance(self.bytesFilePathUpdated, BytesFileEvent)
        assert isinstance(self.bytesFilePathUpdated, ClassEvent)
        assert isinstance(self.bytesFilePathUpdated, Event)
        assert isinstance(self.bytesFilePathUpdated, MainClass)
        assert isinstance(self.bytesFilePathUpdated, Exception)

        assert self.bytesFilePathUpdated.id == 1
        assert self.bytesFilePathUpdated.metadataField == "filePath"
        assert self.bytesFilePathUpdated.modifiedKeys == ["filePath"]
        assert self.bytesFilePathUpdated.targetFilePath == "data/report.bin"
        assert self.bytesFilePathUpdated.targetFileName == "report.bin"
        assert self.bytesFilePathUpdated.targetFileSize == 100
        assert self.bytesFilePathUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFilePathUpdated.targetId == 42
        assert self.bytesFilePathUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFilePathUpdated.targetClassName == "TestTargetFile"
        assert self.bytesFilePathUpdated.targetClassId == 10
        assert self.bytesFilePathUpdated.targetClassCode == 0x100
        assert self.bytesFilePathUpdated.eventType == "bytesFileMetadataEvent"
        assert self.bytesFilePathUpdated.event == "bytes file path updated"
        assert self.bytesFilePathUpdated.classType == "BytesFilePathUpdated"
        assert self.bytesFilePathUpdated.className == "BytesFilePathUpdated"
        assert self.bytesFilePathUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFilePathUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "filePath"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesFileMetadataEvent"
        assert defaultEvt.event == "bytes file path updated"
        assert defaultEvt.classType == "BytesFilePathUpdated"
        assert defaultEvt.className == "BytesFilePathUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFilePathUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFilePathUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            BytesFilePathUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesFilePathUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFilePathUpdated.to_dict()
        createdEvent = BytesFilePathUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFilePathUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFilePathUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFilePathUpdated.to_json()
        createdEvent = BytesFilePathUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesFilePathUpdated.id
        assert createdEvent.metadataField == self.bytesFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFilePathUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFilePathUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFilePathUpdated.to_bytes()
        createdEvent = BytesFilePathUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesFilePathUpdated.id
        assert createdEvent.metadataField == self.bytesFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFilePathUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFilePathUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFilePathUpdated.set_target_from_file, self.bytesFilePathUpdated.set_target_from_instance):
            self.bytesFilePathUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFilePathUpdated.targetId == 55
            assert self.bytesFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFilePathUpdated.targetClassName == "CustomFile"
            assert self.bytesFilePathUpdated.targetClassId == 12
            assert self.bytesFilePathUpdated.targetClassCode == 0x120
            assert self.bytesFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFilePathUpdated.targetFileName == sourceFile.fileName
            assert self.bytesFilePathUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesFilePathUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFilePathUpdated.targetId == 55
            assert self.bytesFilePathUpdated.targetFileSize == sourceFile.fileSize

        self.bytesFilePathUpdated.lock()
        assert self.bytesFilePathUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesFilePathUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFilePathUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFilePathUpdated.update({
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
        assert self.bytesFilePathUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesFilePathUpdated.targetFileName == "updated.bin"
        assert self.bytesFilePathUpdated.targetFileSize == 88
        assert self.bytesFilePathUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFilePathUpdated.targetId == 43
        assert self.bytesFilePathUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFilePathUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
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
            eventType="fileMetadataEvent_identity",
            event="bytes file path updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of bytes file path updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file path updated event_identity",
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
                BytesFilePathUpdated.__init_from_dict__(instance.to_dict()),
                BytesFilePathUpdated.__init_from_json__(instance.to_json()),
                BytesFilePathUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesFilePathUpdated, FileEvent)
        assert isinstance(self.bytesFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFilePathUpdated, FilePathUpdated)
        assert isinstance(self.bytesFilePathUpdated, BytesFileEvent)
        assert isinstance(self.bytesFilePathUpdated, BytesFileMetadataEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFilePathUpdated.set_target_from_file, self.bytesFilePathUpdated.set_target_from_instance):
            self.bytesFilePathUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFilePathUpdated.targetBytesIsAnalyzed == True
            assert self.bytesFilePathUpdated.targetBytesFormat == "png"
            assert self.bytesFilePathUpdated.targetBytesIsBinary == True

            checksum = self.bytesFilePathUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFilePathUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFilePathUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFilePathUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFilePathUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFilePathUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFilePathUpdated, attrName, newValue)
            assert getattr(self.bytesFilePathUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFilePathUpdated, attrName, badValue)

            assert getattr(self.bytesFilePathUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFilePathUpdated, attrName)
            assert getattr(self.bytesFilePathUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFilePathUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesFilePathUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesFilePathUpdated.check_attributes_conformity() == False
            assert self.bytesFilePathUpdated.to_dict() == {}
            assert str(self.bytesFilePathUpdated) == "class not conform"

            setattr(self.bytesFilePathUpdated, f"_{attrName}", goodValue)
            assert self.bytesFilePathUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFilePathUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFilePathUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFilePathUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFilePathUpdated.to_dict()
        checksum = self.bytesFilePathUpdated.checksum

        assert self.bytesFilePathUpdated.update("not_a_dict") == False
        assert self.bytesFilePathUpdated.update({"unknownKey": 1}) == False
        assert self.bytesFilePathUpdated.from_dict("not_a_dict") == False
        assert self.bytesFilePathUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFilePathUpdated.checksum == checksum

        with mock.patch.object(FilePathUpdated, "to_dict", return_value=False):
            assert self.bytesFilePathUpdated.to_dict() == {}
        with mock.patch.object(FilePathUpdated, "from_dict", return_value=False):
            assert self.bytesFilePathUpdated.from_dict(data) == False
        with mock.patch.object(FilePathUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesFilePathUpdated.check_attributes_conformity() == False

        self.bytesFilePathUpdated.lock()
        assert self.bytesFilePathUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFilePathUpdated.from_dict(data) == False
