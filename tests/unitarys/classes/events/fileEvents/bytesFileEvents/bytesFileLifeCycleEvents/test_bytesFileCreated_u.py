"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCreated import *

class Test_bytesFileCreated_u(unittest.TestCase):
    """
        testing class of the BytesFileCreated

            attribute:
                bytesFileCreated: class to test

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
        self.bytesFileCreated = BytesFileCreated(
            id=1,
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
            eventType="bytesFileCreated",
            event="bytes file created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileCreated, BytesFileCreated)
        assert isinstance(self.bytesFileCreated, FileLifeCycleEvent)
        assert isinstance(self.bytesFileCreated, ClassLifeCycleEvent)
        assert isinstance(self.bytesFileCreated, BytesFileEvent)
        assert isinstance(self.bytesFileCreated, ClassEvent)
        assert isinstance(self.bytesFileCreated, Event)
        assert isinstance(self.bytesFileCreated, MainClass)
        assert isinstance(self.bytesFileCreated, Exception)

        assert self.bytesFileCreated.id == 1
        assert self.bytesFileCreated.targetFilePath == "data/report.bin"
        assert self.bytesFileCreated.targetFileName == "report.bin"
        assert self.bytesFileCreated.targetFileSize == 100
        assert self.bytesFileCreated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileCreated.targetId == 42
        assert self.bytesFileCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileCreated.targetClassName == "TestTargetFile"
        assert self.bytesFileCreated.targetClassId == 10
        assert self.bytesFileCreated.targetClassCode == 0x100
        assert self.bytesFileCreated.eventType == "bytesFileCreated"
        assert self.bytesFileCreated.event == "bytes file created"
        assert self.bytesFileCreated.classType == "BytesFileCreated"
        assert self.bytesFileCreated.className == "BytesFileCreated"
        assert self.bytesFileCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCreated = BytesFileCreated(readOnly=False)
        assert defaultFileCreated.id == 0
        assert defaultFileCreated.targetId == 0
        assert defaultFileCreated.targetClassUuid == ""
        assert defaultFileCreated.eventType == "bytesFileLifeCycleEvent"
        assert defaultFileCreated.event == "bytes file created"
        assert defaultFileCreated.classType == "BytesFileCreated"
        assert defaultFileCreated.className == "BytesFileCreated"
        assert defaultFileCreated.isConform == True

        with self.assertRaises(BytesFileCreated):
            raise defaultFileCreated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(BytesFileEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassEvent):
            raise defaultFileCreated
        with self.assertRaises(Event):
            raise defaultFileCreated

        with self.assertRaises(TypeError):
            BytesFileCreated(id="bad_int")
        with self.assertRaises(TypeError):
            BytesFileCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileCreated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileCreated.to_dict()
        createdEvent = BytesFileCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesFileCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileCreated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileCreated.to_json()
        createdEvent = BytesFileCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesFileCreated.id
        assert createdEvent.targetId == self.bytesFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileCreated.to_bytes()
        createdEvent = BytesFileCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesFileCreated.id
        assert createdEvent.targetId == self.bytesFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileCreated.set_target_from_file, self.bytesFileCreated.set_target_from_instance):
            self.bytesFileCreated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileCreated.targetId == 55
            assert self.bytesFileCreated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileCreated.targetClassName == "CustomFile"
            assert self.bytesFileCreated.targetClassId == 12
            assert self.bytesFileCreated.targetClassCode == 0x120
            assert self.bytesFileCreated.targetFilePath == sourceFile.filePath
            assert self.bytesFileCreated.targetFileName == sourceFile.fileName
            assert self.bytesFileCreated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileCreated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileCreated.targetId == 55
            assert self.bytesFileCreated.targetFileSize == sourceFile.fileSize

        self.bytesFileCreated.lock()
        assert self.bytesFileCreated.set_target_from_file(sourceFile) == False
        assert self.bytesFileCreated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileCreated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileCreated.update({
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
        assert self.bytesFileCreated.targetFilePath == "data/updated.bin"
        assert self.bytesFileCreated.targetFileName == "updated.bin"
        assert self.bytesFileCreated.targetFileSize == 88
        assert self.bytesFileCreated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileCreated.targetId == 43
        assert self.bytesFileCreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileCreated(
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes file created_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCreated_identity",
            description="instance of bytes file created event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file created event_identity",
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
                BytesFileCreated.__init_from_dict__(instance.to_dict()),
                BytesFileCreated.__init_from_json__(instance.to_json()),
                BytesFileCreated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileCreated, FileEvent)
        assert isinstance(self.bytesFileCreated, FileLifeCycleEvent)
        assert isinstance(self.bytesFileCreated, FileCreated)
        assert isinstance(self.bytesFileCreated, BytesFileEvent)
        assert isinstance(self.bytesFileCreated, BytesFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileCreated.set_target_from_file, self.bytesFileCreated.set_target_from_instance):
            self.bytesFileCreated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileCreated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileCreated.targetFilePath == sourceFile.filePath
            assert self.bytesFileCreated.targetBytesIsAnalyzed == True
            assert self.bytesFileCreated.targetBytesFormat == "png"
            assert self.bytesFileCreated.targetBytesIsBinary == True

            checksum = self.bytesFileCreated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileCreated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileCreated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileCreated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileCreated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileCreated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileCreated, attrName, newValue)
            assert getattr(self.bytesFileCreated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileCreated, attrName, badValue)

            assert getattr(self.bytesFileCreated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileCreated, attrName)
            assert getattr(self.bytesFileCreated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileCreated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileCreated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileCreated.check_attributes_conformity() == False
            assert self.bytesFileCreated.to_dict() == {}
            assert str(self.bytesFileCreated) == "class not conform"

            setattr(self.bytesFileCreated, f"_{attrName}", goodValue)
            assert self.bytesFileCreated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileCreated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileCreated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileCreated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileCreated.to_dict()
        checksum = self.bytesFileCreated.checksum

        assert self.bytesFileCreated.update("not_a_dict") == False
        assert self.bytesFileCreated.update({"unknownKey": 1}) == False
        assert self.bytesFileCreated.from_dict("not_a_dict") == False
        assert self.bytesFileCreated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileCreated.checksum == checksum

        with mock.patch.object(FileCreated, "to_dict", return_value=False):
            assert self.bytesFileCreated.to_dict() == {}
        with mock.patch.object(FileCreated, "from_dict", return_value=False):
            assert self.bytesFileCreated.from_dict(data) == False
        with mock.patch.object(FileCreated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileCreated.check_attributes_conformity() == False

        self.bytesFileCreated.lock()
        assert self.bytesFileCreated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileCreated.from_dict(data) == False
