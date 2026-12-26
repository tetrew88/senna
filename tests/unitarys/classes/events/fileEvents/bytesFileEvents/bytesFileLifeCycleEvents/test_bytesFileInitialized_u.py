"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileInitialized import *

class Test_bytesFileInitialized_u(unittest.TestCase):
    """
        testing class of the BytesFileInitialized

            attribute:
                bytesFileInitialized: class to test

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
        self.bytesFileInitialized = BytesFileInitialized(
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
            event="bytes file initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileInitialized, BytesFileInitialized)
        assert isinstance(self.bytesFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.bytesFileInitialized, ClassLifeCycleEvent)
        assert isinstance(self.bytesFileInitialized, BytesFileEvent)
        assert isinstance(self.bytesFileInitialized, ClassEvent)
        assert isinstance(self.bytesFileInitialized, Event)
        assert isinstance(self.bytesFileInitialized, MainClass)
        assert isinstance(self.bytesFileInitialized, Exception)

        assert self.bytesFileInitialized.id == 1
        assert self.bytesFileInitialized.targetFilePath == "data/report.bin"
        assert self.bytesFileInitialized.targetFileName == "report.bin"
        assert self.bytesFileInitialized.targetFileSize == 100
        assert self.bytesFileInitialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileInitialized.targetId == 42
        assert self.bytesFileInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileInitialized.targetClassName == "TestTargetFile"
        assert self.bytesFileInitialized.targetClassId == 10
        assert self.bytesFileInitialized.targetClassCode == 0x100
        assert self.bytesFileInitialized.eventType == "bytesFileLifeCycleEvent"
        assert self.bytesFileInitialized.event == "bytes file initialized"
        assert self.bytesFileInitialized.classType == "BytesFileInitialized"
        assert self.bytesFileInitialized.className == "BytesFileInitialized"
        assert self.bytesFileInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileInitialized = BytesFileInitialized(readOnly=False)
        assert defaultFileInitialized.id == 0
        assert defaultFileInitialized.targetId == 0
        assert defaultFileInitialized.targetClassUuid == ""
        assert defaultFileInitialized.eventType == "bytesFileLifeCycleEvent"
        assert defaultFileInitialized.event == "bytes file initialized"
        assert defaultFileInitialized.classType == "BytesFileInitialized"
        assert defaultFileInitialized.className == "BytesFileInitialized"
        assert defaultFileInitialized.isConform == True

        with self.assertRaises(BytesFileInitialized):
            raise defaultFileInitialized
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(BytesFileEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFileInitialized
        with self.assertRaises(Event):
            raise defaultFileInitialized

        with self.assertRaises(TypeError):
            BytesFileInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            BytesFileInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesFileInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileInitialized.to_dict()
        createdEvent = BytesFileInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileInitialized)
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
            BytesFileInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileInitialized.to_json()
        createdEvent = BytesFileInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesFileInitialized.id
        assert createdEvent.targetId == self.bytesFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileInitialized.to_bytes()
        createdEvent = BytesFileInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesFileInitialized.id
        assert createdEvent.targetId == self.bytesFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileInitialized.set_target_from_file, self.bytesFileInitialized.set_target_from_instance):
            self.bytesFileInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileInitialized.targetId == 55
            assert self.bytesFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesFileInitialized.targetClassName == "CustomFile"
            assert self.bytesFileInitialized.targetClassId == 12
            assert self.bytesFileInitialized.targetClassCode == 0x120
            assert self.bytesFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesFileInitialized.targetFileName == sourceFile.fileName
            assert self.bytesFileInitialized.targetFileSize == sourceFile.fileSize
            assert self.bytesFileInitialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileInitialized.targetId == 55
            assert self.bytesFileInitialized.targetFileSize == sourceFile.fileSize

        self.bytesFileInitialized.lock()
        assert self.bytesFileInitialized.set_target_from_file(sourceFile) == False
        assert self.bytesFileInitialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileInitialized.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileInitialized.update({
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
        assert self.bytesFileInitialized.targetFilePath == "data/updated.bin"
        assert self.bytesFileInitialized.targetFileName == "updated.bin"
        assert self.bytesFileInitialized.targetFileSize == 88
        assert self.bytesFileInitialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileInitialized.targetId == 43
        assert self.bytesFileInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileInitialized(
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
            event="bytes file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of bytes file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file initialized event_identity",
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
                BytesFileInitialized.__init_from_dict__(instance.to_dict()),
                BytesFileInitialized.__init_from_json__(instance.to_json()),
                BytesFileInitialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileInitialized, FileEvent)
        assert isinstance(self.bytesFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.bytesFileInitialized, FileInitialized)
        assert isinstance(self.bytesFileInitialized, BytesFileEvent)
        assert isinstance(self.bytesFileInitialized, BytesFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileInitialized.set_target_from_file, self.bytesFileInitialized.set_target_from_instance):
            self.bytesFileInitialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesFileInitialized.targetBytesIsAnalyzed == True
            assert self.bytesFileInitialized.targetBytesFormat == "png"
            assert self.bytesFileInitialized.targetBytesIsBinary == True

            checksum = self.bytesFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileInitialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileInitialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileInitialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileInitialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileInitialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileInitialized, attrName, newValue)
            assert getattr(self.bytesFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileInitialized, attrName, badValue)

            assert getattr(self.bytesFileInitialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileInitialized, attrName)
            assert getattr(self.bytesFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.bytesFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.bytesFileInitialized.check_attributes_conformity() == False
            assert self.bytesFileInitialized.to_dict() == {}
            assert str(self.bytesFileInitialized) == "class not conform"

            setattr(self.bytesFileInitialized, f"_{attrName}", goodValue)
            assert self.bytesFileInitialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileInitialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileInitialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileInitialized
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileInitialized.to_dict()
        checksum = self.bytesFileInitialized.checksum

        assert self.bytesFileInitialized.update("not_a_dict") == False
        assert self.bytesFileInitialized.update({"unknownKey": 1}) == False
        assert self.bytesFileInitialized.from_dict("not_a_dict") == False
        assert self.bytesFileInitialized.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileInitialized.checksum == checksum

        with mock.patch.object(FileInitialized, "to_dict", return_value=False):
            assert self.bytesFileInitialized.to_dict() == {}
        with mock.patch.object(FileInitialized, "from_dict", return_value=False):
            assert self.bytesFileInitialized.from_dict(data) == False
        with mock.patch.object(FileInitialized, "check_attributes_conformity", return_value=False):
            assert self.bytesFileInitialized.check_attributes_conformity() == False

        self.bytesFileInitialized.lock()
        assert self.bytesFileInitialized.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileInitialized.from_dict(data) == False
