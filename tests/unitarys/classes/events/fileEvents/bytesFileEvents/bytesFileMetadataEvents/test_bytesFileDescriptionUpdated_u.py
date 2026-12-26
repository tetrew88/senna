"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileDescriptionUpdated import *

class Test_bytesFileDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the BytesFileDescriptionUpdated

            attribute:
                bytesFileDescriptionUpdated: class to test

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
        self.bytesFileDescriptionUpdated = BytesFileDescriptionUpdated(
            id=1,
            metadataField="description",
            modifiedKeys=[],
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
            event="bytes file description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileDescriptionUpdated, BytesFileDescriptionUpdated)
        assert isinstance(self.bytesFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, ClassEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, Event)
        assert isinstance(self.bytesFileDescriptionUpdated, MainClass)
        assert isinstance(self.bytesFileDescriptionUpdated, Exception)

        assert self.bytesFileDescriptionUpdated.id == 1
        assert self.bytesFileDescriptionUpdated.metadataField == "description"
        assert self.bytesFileDescriptionUpdated.modifiedKeys == []
        assert self.bytesFileDescriptionUpdated.targetFilePath == "data/report.bin"
        assert self.bytesFileDescriptionUpdated.targetFileName == "report.bin"
        assert self.bytesFileDescriptionUpdated.targetFileSize == 100
        assert self.bytesFileDescriptionUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileDescriptionUpdated.targetId == 42
        assert self.bytesFileDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileDescriptionUpdated.eventType == "bytesFileMetadataEvent"
        assert self.bytesFileDescriptionUpdated.event == "bytes file description updated"
        assert self.bytesFileDescriptionUpdated.classType == "BytesFileDescriptionUpdated"
        assert self.bytesFileDescriptionUpdated.className == "BytesFileDescriptionUpdated"
        assert self.bytesFileDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileMetadataEvent"
        assert defaultEvt.event == "bytes file description updated"
        assert defaultEvt.classType == "BytesFileDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileDescriptionUpdated):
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
            BytesFileDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileDescriptionUpdated.to_dict()
        createdEvent = BytesFileDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileDescriptionUpdated.to_json()
        createdEvent = BytesFileDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileDescriptionUpdated.to_bytes()
        createdEvent = BytesFileDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileDescriptionUpdated.set_target_from_file, self.bytesFileDescriptionUpdated.set_target_from_instance):
            self.bytesFileDescriptionUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDescriptionUpdated.targetId == 55
            assert self.bytesFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDescriptionUpdated.targetClassName == "CustomFile"
            assert self.bytesFileDescriptionUpdated.targetClassId == 12
            assert self.bytesFileDescriptionUpdated.targetClassCode == 0x120
            assert self.bytesFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileDescriptionUpdated.targetFileName == sourceFile.fileName
            assert self.bytesFileDescriptionUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileDescriptionUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileDescriptionUpdated.targetId == 55
            assert self.bytesFileDescriptionUpdated.targetFileSize == sourceFile.fileSize

        self.bytesFileDescriptionUpdated.lock()
        assert self.bytesFileDescriptionUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesFileDescriptionUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileDescriptionUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileDescriptionUpdated.update({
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
        assert self.bytesFileDescriptionUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesFileDescriptionUpdated.targetFileName == "updated.bin"
        assert self.bytesFileDescriptionUpdated.targetFileSize == 88
        assert self.bytesFileDescriptionUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileDescriptionUpdated.targetId == 43
        assert self.bytesFileDescriptionUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            event="bytes file description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDescriptionUpdated_identity",
            description="instance of bytes file description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file description updated event_identity",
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
                BytesFileDescriptionUpdated.__init_from_dict__(instance.to_dict()),
                BytesFileDescriptionUpdated.__init_from_json__(instance.to_json()),
                BytesFileDescriptionUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileDescriptionUpdated, FileEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, FileDescriptionUpdated)
        assert isinstance(self.bytesFileDescriptionUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileDescriptionUpdated, BytesFileMetadataEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileDescriptionUpdated.set_target_from_file, self.bytesFileDescriptionUpdated.set_target_from_instance):
            self.bytesFileDescriptionUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileDescriptionUpdated.targetBytesIsAnalyzed == True
            assert self.bytesFileDescriptionUpdated.targetBytesFormat == "png"
            assert self.bytesFileDescriptionUpdated.targetBytesIsBinary == True

            checksum = self.bytesFileDescriptionUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileDescriptionUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileDescriptionUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileDescriptionUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileDescriptionUpdated, attrName, newValue)
            assert getattr(self.bytesFileDescriptionUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileDescriptionUpdated, attrName, badValue)

            assert getattr(self.bytesFileDescriptionUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileDescriptionUpdated, attrName)
            assert getattr(self.bytesFileDescriptionUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileDescriptionUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileDescriptionUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileDescriptionUpdated.check_attributes_conformity() == False
            assert self.bytesFileDescriptionUpdated.to_dict() == {}
            assert str(self.bytesFileDescriptionUpdated) == "class not conform"

            setattr(self.bytesFileDescriptionUpdated, f"_{attrName}", goodValue)
            assert self.bytesFileDescriptionUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileDescriptionUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileDescriptionUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileDescriptionUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileDescriptionUpdated.to_dict()
        checksum = self.bytesFileDescriptionUpdated.checksum

        assert self.bytesFileDescriptionUpdated.update("not_a_dict") == False
        assert self.bytesFileDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.bytesFileDescriptionUpdated.from_dict("not_a_dict") == False
        assert self.bytesFileDescriptionUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDescriptionUpdated.checksum == checksum

        with mock.patch.object(FileDescriptionUpdated, "to_dict", return_value=False):
            assert self.bytesFileDescriptionUpdated.to_dict() == {}
        with mock.patch.object(FileDescriptionUpdated, "from_dict", return_value=False):
            assert self.bytesFileDescriptionUpdated.from_dict(data) == False
        with mock.patch.object(FileDescriptionUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileDescriptionUpdated.check_attributes_conformity() == False

        self.bytesFileDescriptionUpdated.lock()
        assert self.bytesFileDescriptionUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDescriptionUpdated.from_dict(data) == False
