"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileUpdated import *

class Test_bytesFileUpdated_u(unittest.TestCase):
    """
        testing class of the BytesFileUpdated

            attribute:
                bytesFileUpdated: class to test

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
        self.bytesFileUpdated = BytesFileUpdated(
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
            eventType="bytesFileLifeCycleEvent",
            event="bytes file updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileUpdated, BytesFileUpdated)
        assert isinstance(self.bytesFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesFileUpdated, ClassLifeCycleEvent)
        assert isinstance(self.bytesFileUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileUpdated, ClassEvent)
        assert isinstance(self.bytesFileUpdated, Event)
        assert isinstance(self.bytesFileUpdated, MainClass)
        assert isinstance(self.bytesFileUpdated, Exception)

        assert self.bytesFileUpdated.id == 1
        assert self.bytesFileUpdated.targetFilePath == "data/report.bin"
        assert self.bytesFileUpdated.targetFileName == "report.bin"
        assert self.bytesFileUpdated.targetFileSize == 100
        assert self.bytesFileUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileUpdated.targetId == 42
        assert self.bytesFileUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileUpdated.targetClassName == "TestTargetFile"
        assert self.bytesFileUpdated.targetClassId == 10
        assert self.bytesFileUpdated.targetClassCode == 0x100
        assert self.bytesFileUpdated.eventType == "bytesFileLifeCycleEvent"
        assert self.bytesFileUpdated.event == "bytes file updated"
        assert self.bytesFileUpdated.classType == "BytesFileUpdated"
        assert self.bytesFileUpdated.className == "BytesFileUpdated"
        assert self.bytesFileUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUpdated = BytesFileUpdated(readOnly=False)
        assert defaultFileUpdated.id == 0
        assert defaultFileUpdated.targetId == 0
        assert defaultFileUpdated.targetClassUuid == ""
        assert defaultFileUpdated.eventType == "bytesFileLifeCycleEvent"
        assert defaultFileUpdated.event == "bytes file updated"
        assert defaultFileUpdated.classType == "BytesFileUpdated"
        assert defaultFileUpdated.className == "BytesFileUpdated"
        assert defaultFileUpdated.isConform == True

        with self.assertRaises(BytesFileUpdated):
            raise defaultFileUpdated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(BytesFileEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassEvent):
            raise defaultFileUpdated
        with self.assertRaises(Event):
            raise defaultFileUpdated

        with self.assertRaises(TypeError):
            BytesFileUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            BytesFileUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileUpdated.to_dict()
        createdEvent = BytesFileUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileUpdated.to_json()
        createdEvent = BytesFileUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesFileUpdated.id
        assert createdEvent.targetId == self.bytesFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileUpdated.to_bytes()
        createdEvent = BytesFileUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesFileUpdated.id
        assert createdEvent.targetId == self.bytesFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileUpdated.set_target_from_file, self.bytesFileUpdated.set_target_from_instance):
            self.bytesFileUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileUpdated.targetId == 55
            assert self.bytesFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileUpdated.targetClassName == "CustomFile"
            assert self.bytesFileUpdated.targetClassId == 12
            assert self.bytesFileUpdated.targetClassCode == 0x120
            assert self.bytesFileUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileUpdated.targetFileName == sourceFile.fileName
            assert self.bytesFileUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileUpdated.targetId == 55
            assert self.bytesFileUpdated.targetFileSize == sourceFile.fileSize

        self.bytesFileUpdated.lock()
        assert self.bytesFileUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesFileUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileUpdated.update({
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
        assert self.bytesFileUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesFileUpdated.targetFileName == "updated.bin"
        assert self.bytesFileUpdated.targetFileSize == 88
        assert self.bytesFileUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileUpdated.targetId == 43
        assert self.bytesFileUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileUpdated(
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
            event="bytes file updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUpdated_identity",
            description="instance of bytes file updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file updated event_identity",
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
                BytesFileUpdated.__init_from_dict__(instance.to_dict()),
                BytesFileUpdated.__init_from_json__(instance.to_json()),
                BytesFileUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileUpdated, FileEvent)
        assert isinstance(self.bytesFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesFileUpdated, FileUpdated)
        assert isinstance(self.bytesFileUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileUpdated, BytesFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileUpdated.set_target_from_file, self.bytesFileUpdated.set_target_from_instance):
            self.bytesFileUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileUpdated.targetBytesIsAnalyzed == True
            assert self.bytesFileUpdated.targetBytesFormat == "png"
            assert self.bytesFileUpdated.targetBytesIsBinary == True

            checksum = self.bytesFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileUpdated, attrName, newValue)
            assert getattr(self.bytesFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileUpdated, attrName, badValue)

            assert getattr(self.bytesFileUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileUpdated, attrName)
            assert getattr(self.bytesFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileUpdated.check_attributes_conformity() == False
            assert self.bytesFileUpdated.to_dict() == {}
            assert str(self.bytesFileUpdated) == "class not conform"

            setattr(self.bytesFileUpdated, f"_{attrName}", goodValue)
            assert self.bytesFileUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileUpdated.to_dict()
        checksum = self.bytesFileUpdated.checksum

        assert self.bytesFileUpdated.update("not_a_dict") == False
        assert self.bytesFileUpdated.update({"unknownKey": 1}) == False
        assert self.bytesFileUpdated.from_dict("not_a_dict") == False
        assert self.bytesFileUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileUpdated.checksum == checksum

        with mock.patch.object(FileUpdated, "to_dict", return_value=False):
            assert self.bytesFileUpdated.to_dict() == {}
        with mock.patch.object(FileUpdated, "from_dict", return_value=False):
            assert self.bytesFileUpdated.from_dict(data) == False
        with mock.patch.object(FileUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileUpdated.check_attributes_conformity() == False

        self.bytesFileUpdated.lock()
        assert self.bytesFileUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileUpdated.from_dict(data) == False
