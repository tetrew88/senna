"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileSourceNameUpdated import *

class Test_bytesFileSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the BytesFileSourceNameUpdated

            attribute:
                bytesFileSourceNameUpdated: class to test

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
        self.bytesFileSourceNameUpdated = BytesFileSourceNameUpdated(
            id=1,
            metadataField="sourceName",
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
            event="bytes file source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileSourceNameUpdated, BytesFileSourceNameUpdated)
        assert isinstance(self.bytesFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, ClassEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, Event)
        assert isinstance(self.bytesFileSourceNameUpdated, MainClass)
        assert isinstance(self.bytesFileSourceNameUpdated, Exception)

        assert self.bytesFileSourceNameUpdated.id == 1
        assert self.bytesFileSourceNameUpdated.metadataField == "sourceName"
        assert self.bytesFileSourceNameUpdated.modifiedKeys == []
        assert self.bytesFileSourceNameUpdated.targetFilePath == "data/report.bin"
        assert self.bytesFileSourceNameUpdated.targetFileName == "report.bin"
        assert self.bytesFileSourceNameUpdated.targetFileSize == 100
        assert self.bytesFileSourceNameUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileSourceNameUpdated.targetId == 42
        assert self.bytesFileSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileSourceNameUpdated.eventType == "bytesFileMetadataEvent"
        assert self.bytesFileSourceNameUpdated.event == "bytes file source name updated"
        assert self.bytesFileSourceNameUpdated.classType == "BytesFileSourceNameUpdated"
        assert self.bytesFileSourceNameUpdated.className == "BytesFileSourceNameUpdated"
        assert self.bytesFileSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileMetadataEvent"
        assert defaultEvt.event == "bytes file source name updated"
        assert defaultEvt.classType == "BytesFileSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileSourceNameUpdated):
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
            BytesFileSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileSourceNameUpdated.to_dict()
        createdEvent = BytesFileSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileSourceNameUpdated.to_json()
        createdEvent = BytesFileSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileSourceNameUpdated.to_bytes()
        createdEvent = BytesFileSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileSourceNameUpdated.set_target_from_file, self.bytesFileSourceNameUpdated.set_target_from_instance):
            self.bytesFileSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileSourceNameUpdated.targetId == 55
            assert self.bytesFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileSourceNameUpdated.targetClassName == "CustomFile"
            assert self.bytesFileSourceNameUpdated.targetClassId == 12
            assert self.bytesFileSourceNameUpdated.targetClassCode == 0x120
            assert self.bytesFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileSourceNameUpdated.targetFileName == sourceFile.fileName
            assert self.bytesFileSourceNameUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileSourceNameUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileSourceNameUpdated.targetId == 55
            assert self.bytesFileSourceNameUpdated.targetFileSize == sourceFile.fileSize

        self.bytesFileSourceNameUpdated.lock()
        assert self.bytesFileSourceNameUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesFileSourceNameUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileSourceNameUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileSourceNameUpdated.update({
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
        assert self.bytesFileSourceNameUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesFileSourceNameUpdated.targetFileName == "updated.bin"
        assert self.bytesFileSourceNameUpdated.targetFileSize == 88
        assert self.bytesFileSourceNameUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileSourceNameUpdated.targetId == 43
        assert self.bytesFileSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            event="bytes file source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSourceNameUpdated_identity",
            description="instance of bytes file source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file source name updated event_identity",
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
                BytesFileSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                BytesFileSourceNameUpdated.__init_from_json__(instance.to_json()),
                BytesFileSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileSourceNameUpdated, FileEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, FileSourceNameUpdated)
        assert isinstance(self.bytesFileSourceNameUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileSourceNameUpdated, BytesFileMetadataEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileSourceNameUpdated.set_target_from_file, self.bytesFileSourceNameUpdated.set_target_from_instance):
            self.bytesFileSourceNameUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileSourceNameUpdated.targetBytesIsAnalyzed == True
            assert self.bytesFileSourceNameUpdated.targetBytesFormat == "png"
            assert self.bytesFileSourceNameUpdated.targetBytesIsBinary == True

            checksum = self.bytesFileSourceNameUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileSourceNameUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileSourceNameUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileSourceNameUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileSourceNameUpdated, attrName, newValue)
            assert getattr(self.bytesFileSourceNameUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileSourceNameUpdated, attrName, badValue)

            assert getattr(self.bytesFileSourceNameUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileSourceNameUpdated, attrName)
            assert getattr(self.bytesFileSourceNameUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileSourceNameUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileSourceNameUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileSourceNameUpdated.check_attributes_conformity() == False
            assert self.bytesFileSourceNameUpdated.to_dict() == {}
            assert str(self.bytesFileSourceNameUpdated) == "class not conform"

            setattr(self.bytesFileSourceNameUpdated, f"_{attrName}", goodValue)
            assert self.bytesFileSourceNameUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileSourceNameUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileSourceNameUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileSourceNameUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileSourceNameUpdated.to_dict()
        checksum = self.bytesFileSourceNameUpdated.checksum

        assert self.bytesFileSourceNameUpdated.update("not_a_dict") == False
        assert self.bytesFileSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.bytesFileSourceNameUpdated.from_dict("not_a_dict") == False
        assert self.bytesFileSourceNameUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileSourceNameUpdated.checksum == checksum

        with mock.patch.object(FileSourceNameUpdated, "to_dict", return_value=False):
            assert self.bytesFileSourceNameUpdated.to_dict() == {}
        with mock.patch.object(FileSourceNameUpdated, "from_dict", return_value=False):
            assert self.bytesFileSourceNameUpdated.from_dict(data) == False
        with mock.patch.object(FileSourceNameUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileSourceNameUpdated.check_attributes_conformity() == False

        self.bytesFileSourceNameUpdated.lock()
        assert self.bytesFileSourceNameUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileSourceNameUpdated.from_dict(data) == False
