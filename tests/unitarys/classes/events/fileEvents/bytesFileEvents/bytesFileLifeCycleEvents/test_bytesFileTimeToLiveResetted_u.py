"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveResetted import *

class Test_bytesFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the BytesFileTimeToLiveResetted

            attribute:
                bytesFileTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesFileTimeToLiveResetted = BytesFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="bytes file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileTimeToLiveResetted, BytesFileTimeToLiveResetted)
        assert isinstance(self.bytesFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.bytesFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, BytesFileEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, Event)
        assert isinstance(self.bytesFileTimeToLiveResetted, MainClass)
        assert isinstance(self.bytesFileTimeToLiveResetted, Exception)

        assert self.bytesFileTimeToLiveResetted.id == 1
        assert self.bytesFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.bytesFileTimeToLiveResetted.newTimeToLive == 120
        assert self.bytesFileTimeToLiveResetted.targetFilePath == "data/report.bin"
        assert self.bytesFileTimeToLiveResetted.targetFileName == "report.bin"
        assert self.bytesFileTimeToLiveResetted.targetFileSize == 100
        assert self.bytesFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileTimeToLiveResetted.targetId == 42
        assert self.bytesFileTimeToLiveResetted.eventType == "bytesFileLifeCycleEvent"
        assert self.bytesFileTimeToLiveResetted.event == "bytes file time to live resetted"
        assert self.bytesFileTimeToLiveResetted.classType == "BytesFileTimeToLiveResetted"
        assert self.bytesFileTimeToLiveResetted.className == "BytesFileTimeToLiveResetted"
        assert self.bytesFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileLifeCycleEvent"
        assert defaultEvt.event == "bytes file time to live resetted"
        assert defaultEvt.classType == "BytesFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileTimeToLiveResetted.to_dict()
        createdEvent = BytesFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileTimeToLiveResetted.to_json()
        createdEvent = BytesFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileTimeToLiveResetted.to_bytes()
        createdEvent = BytesFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = BytesFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.bytesFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.bytesFileTimeToLiveResetted.targetId == 77
        assert self.bytesFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.bytesFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.bytesFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.bytesFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.bytesFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.bytesFileTimeToLiveResetted._readOnly = True
        assert self.bytesFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.bytesFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileTimeToLiveResetted.set_target_from_file, self.bytesFileTimeToLiveResetted.set_target_from_instance):
            self.bytesFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTimeToLiveResetted.targetId == 55
            assert self.bytesFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.bytesFileTimeToLiveResetted.targetClassId == 12
            assert self.bytesFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.bytesFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.bytesFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.bytesFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.bytesFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileTimeToLiveResetted.targetId == 55
            assert self.bytesFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.bytesFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.bytesFileTimeToLiveResetted.newTimeToLive == 3600

        self.bytesFileTimeToLiveResetted.lock()
        assert self.bytesFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.bytesFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileTimeToLiveResetted.update({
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
        assert self.bytesFileTimeToLiveResetted.targetFilePath == "data/updated.bin"
        assert self.bytesFileTimeToLiveResetted.targetFileName == "updated.bin"
        assert self.bytesFileTimeToLiveResetted.targetFileSize == 88
        assert self.bytesFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileTimeToLiveResetted.targetId == 43
        assert self.bytesFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="bytes file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of bytes file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file time to live resetted event_identity",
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
                BytesFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                BytesFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                BytesFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.bytesFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.bytesFileTimeToLiveResetted, BytesFileEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveResetted, BytesFileTimeToLiveUpdated)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileTimeToLiveResetted.set_target_from_file, self.bytesFileTimeToLiveResetted.set_target_from_instance):
            self.bytesFileTimeToLiveResetted.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.bytesFileTimeToLiveResetted.targetBytesIsAnalyzed == True
            assert self.bytesFileTimeToLiveResetted.targetBytesFormat == "png"
            assert self.bytesFileTimeToLiveResetted.targetBytesIsBinary == True

            checksum = self.bytesFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileTimeToLiveResetted.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileTimeToLiveResetted()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveResetted(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.bytesFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.bytesFileTimeToLiveResetted, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileTimeToLiveResetted, attrName)
            assert getattr(self.bytesFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.bytesFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.bytesFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.bytesFileTimeToLiveResetted.to_dict() == {}
            assert str(self.bytesFileTimeToLiveResetted) == "class not conform"

            setattr(self.bytesFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.bytesFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileTimeToLiveResetted.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileTimeToLiveResetted.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileTimeToLiveResetted
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileTimeToLiveResetted.to_dict()
        checksum = self.bytesFileTimeToLiveResetted.checksum

        assert self.bytesFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.bytesFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.bytesFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.bytesFileTimeToLiveResetted.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(FileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.bytesFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(FileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.bytesFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.bytesFileTimeToLiveResetted.check_attributes_conformity() == False

        self.bytesFileTimeToLiveResetted.lock()
        assert self.bytesFileTimeToLiveResetted.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_bytes_file_with_timeToLive(self):
        assert self.bytesFileTimeToLiveResetted.set_target_from_file(BytesFile(id=2, timeToLive=120)) == True
        assert self.bytesFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.bytesFileTimeToLiveResetted.newTimeToLive == 120
