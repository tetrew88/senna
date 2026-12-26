"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveUpdated import *

class Test_bytesFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the BytesFileTimeToLiveUpdated

            attribute:
                bytesFileTimeToLiveUpdated: class to test

            test list:
                class conformity
                creation

                properties:
                    oldTimeToLive
                    newTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_oldTimeToLive_conformity
                        check_newTimeToLive_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesFileTimeToLiveUpdated = BytesFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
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
            event="bytes file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileTimeToLiveUpdated, BytesFileTimeToLiveUpdated)
        assert isinstance(self.bytesFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, Event)
        assert isinstance(self.bytesFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.bytesFileTimeToLiveUpdated, Exception)

        assert self.bytesFileTimeToLiveUpdated.id == 1
        assert self.bytesFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.bytesFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.bytesFileTimeToLiveUpdated.targetFilePath == "data/report.bin"
        assert self.bytesFileTimeToLiveUpdated.targetFileName == "report.bin"
        assert self.bytesFileTimeToLiveUpdated.targetFileSize == 100
        assert self.bytesFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileTimeToLiveUpdated.targetId == 42
        assert self.bytesFileTimeToLiveUpdated.eventType == "bytesFileLifeCycleEvent"
        assert self.bytesFileTimeToLiveUpdated.classType == "BytesFileTimeToLiveUpdated"
        assert self.bytesFileTimeToLiveUpdated.className == "BytesFileTimeToLiveUpdated"
        assert self.bytesFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileLifeCycleEvent"
        assert defaultEvt.event == "bytes file time to live updated"
        assert defaultEvt.classType == "BytesFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileTimeToLiveUpdated):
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
            BytesFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileTimeToLiveUpdated.to_dict()
        createdEvent = BytesFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileTimeToLiveUpdated.to_json()
        createdEvent = BytesFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileTimeToLiveUpdated.to_bytes()
        createdEvent = BytesFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.bytesFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.bytesFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.bytesFileTimeToLiveUpdated.oldTimeToLive == 120

        self.bytesFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileTimeToLiveUpdated.oldTimeToLive = 240
        self.bytesFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.bytesFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.bytesFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.bytesFileTimeToLiveUpdated.newTimeToLive == 600

        self.bytesFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileTimeToLiveUpdated.newTimeToLive = 900
        self.bytesFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.bytesFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.bytesFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.bytesFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.bytesFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.bytesFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.bytesFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.bytesFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.bytesFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileTimeToLiveUpdated.update(updateData) == True
        assert self.bytesFileTimeToLiveUpdated.id == 99
        assert self.bytesFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.bytesFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.bytesFileTimeToLiveUpdated.targetId == 88

        assert self.bytesFileTimeToLiveUpdated.update(False) == False
        assert self.bytesFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.bytesFileTimeToLiveUpdated._readOnly = True
        assert self.bytesFileTimeToLiveUpdated.update(updateData) == False
        self.bytesFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.bytesFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.bytesFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.bytesFileTimeToLiveUpdated.from_dict(data) == True
        assert self.bytesFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.bytesFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.bytesFileTimeToLiveUpdated.from_dict(False) == False
        assert self.bytesFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.bytesFileTimeToLiveUpdated._readOnly = True
        assert self.bytesFileTimeToLiveUpdated.from_dict(data) == False
        self.bytesFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.bytesFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.bytesFileTimeToLiveUpdated) == "class not conform"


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

        for setTarget in (self.bytesFileTimeToLiveUpdated.set_target_from_file, self.bytesFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTimeToLiveUpdated.targetId == 55
            assert self.bytesFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.bytesFileTimeToLiveUpdated.targetClassId == 12
            assert self.bytesFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.bytesFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.bytesFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileTimeToLiveUpdated.targetId == 55
            assert self.bytesFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.bytesFileTimeToLiveUpdated.lock()
        assert self.bytesFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileTimeToLiveUpdated.update({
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
        assert self.bytesFileTimeToLiveUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesFileTimeToLiveUpdated.targetFileName == "updated.bin"
        assert self.bytesFileTimeToLiveUpdated.targetFileSize == 88
        assert self.bytesFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileTimeToLiveUpdated.targetId == 43
        assert self.bytesFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileTimeToLiveUpdated(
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
            event="bytes file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of bytes file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file time to live updated event_identity",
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
                BytesFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                BytesFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                BytesFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.bytesFileTimeToLiveUpdated, BytesFileEvent)
        assert isinstance(self.bytesFileTimeToLiveUpdated, BytesFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileTimeToLiveUpdated.set_target_from_file, self.bytesFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesFileTimeToLiveUpdated.targetBytesIsAnalyzed == True
            assert self.bytesFileTimeToLiveUpdated.targetBytesFormat == "png"
            assert self.bytesFileTimeToLiveUpdated.targetBytesIsBinary == True

            checksum = self.bytesFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileTimeToLiveUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileTimeToLiveUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileTimeToLiveUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.bytesFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.bytesFileTimeToLiveUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileTimeToLiveUpdated, attrName)
            assert getattr(self.bytesFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.bytesFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.bytesFileTimeToLiveUpdated) == "class not conform"

            setattr(self.bytesFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.bytesFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileTimeToLiveUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileTimeToLiveUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileTimeToLiveUpdated.to_dict()
        checksum = self.bytesFileTimeToLiveUpdated.checksum

        assert self.bytesFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.bytesFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.bytesFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.bytesFileTimeToLiveUpdated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(FileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.bytesFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(FileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.bytesFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.bytesFileTimeToLiveUpdated.lock()
        assert self.bytesFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTimeToLiveUpdated.from_dict(data) == False
