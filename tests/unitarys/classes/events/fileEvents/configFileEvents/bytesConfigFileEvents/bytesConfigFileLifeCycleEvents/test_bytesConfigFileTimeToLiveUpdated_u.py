"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveUpdated import *

class Test_bytesConfigFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileTimeToLiveUpdated

            attribute:
                bytesConfigFileTimeToLiveUpdated: class to test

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
        self.bytesConfigFileTimeToLiveUpdated = BytesConfigFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileLifeCycleEvent",
            event="bytes config file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileTimeToLiveUpdated",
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
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesConfigFileTimeToLiveUpdated)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, Event)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, Exception)

        assert self.bytesConfigFileTimeToLiveUpdated.id == 1
        assert self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.bytesConfigFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.bytesConfigFileTimeToLiveUpdated.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileTimeToLiveUpdated.targetFileName == "report.bin"
        assert self.bytesConfigFileTimeToLiveUpdated.targetFileSize == 100
        assert self.bytesConfigFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileTimeToLiveUpdated.targetId == 42
        assert self.bytesConfigFileTimeToLiveUpdated.eventType == "bytesConfigFileLifeCycleEvent"
        assert self.bytesConfigFileTimeToLiveUpdated.classType == "BytesConfigFileTimeToLiveUpdated"
        assert self.bytesConfigFileTimeToLiveUpdated.className == "BytesConfigFileTimeToLiveUpdated"
        assert self.bytesConfigFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileLifeCycleEvent"
        assert defaultEvt.event == "bytes config file time to live updated"
        assert defaultEvt.classType == "BytesConfigFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        createdEvent = BytesConfigFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileTimeToLiveUpdated.to_json()
        createdEvent = BytesConfigFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileTimeToLiveUpdated.to_bytes()
        createdEvent = BytesConfigFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive == 120

        self.bytesConfigFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive = 240
        self.bytesConfigFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.bytesConfigFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.bytesConfigFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.bytesConfigFileTimeToLiveUpdated.newTimeToLive == 600

        self.bytesConfigFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileTimeToLiveUpdated.newTimeToLive = 900
        self.bytesConfigFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.bytesConfigFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.bytesConfigFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.bytesConfigFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.bytesConfigFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.bytesConfigFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.bytesConfigFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileTimeToLiveUpdated.update(updateData) == True
        assert self.bytesConfigFileTimeToLiveUpdated.id == 99
        assert self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.bytesConfigFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.bytesConfigFileTimeToLiveUpdated.targetId == 88

        assert self.bytesConfigFileTimeToLiveUpdated.update(False) == False
        assert self.bytesConfigFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.bytesConfigFileTimeToLiveUpdated._readOnly = True
        assert self.bytesConfigFileTimeToLiveUpdated.update(updateData) == False
        self.bytesConfigFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.bytesConfigFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.bytesConfigFileTimeToLiveUpdated.from_dict(data) == True
        assert self.bytesConfigFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.bytesConfigFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.bytesConfigFileTimeToLiveUpdated.from_dict(False) == False
        assert self.bytesConfigFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileTimeToLiveUpdated._readOnly = True
        assert self.bytesConfigFileTimeToLiveUpdated.from_dict(data) == False
        self.bytesConfigFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.bytesConfigFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileTimeToLiveUpdated) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileTimeToLiveUpdated.set_target_from_file, self.bytesConfigFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesConfigFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTimeToLiveUpdated.targetId == 55
            assert self.bytesConfigFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.bytesConfigFileTimeToLiveUpdated.targetClassId == 12
            assert self.bytesConfigFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.bytesConfigFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileTimeToLiveUpdated.targetId == 55
            assert self.bytesConfigFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileTimeToLiveUpdated.lock()
        assert self.bytesConfigFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileTimeToLiveUpdated.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileTimeToLiveUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileTimeToLiveUpdated.targetFileName == "updated.bin"
        assert self.bytesConfigFileTimeToLiveUpdated.targetFileSize == 88
        assert self.bytesConfigFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileTimeToLiveUpdated.targetId == 43
        assert self.bytesConfigFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of bytes config file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file time to live updated event_identity",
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
                BytesConfigFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                BytesConfigFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                BytesConfigFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesFileEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesFileTimeToLiveUpdated)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, ConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, ConfigFileTimeToLiveUpdated)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTimeToLiveUpdated, BytesConfigFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileTimeToLiveUpdated.set_target_from_file, self.bytesConfigFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesConfigFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTimeToLiveUpdated.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileTimeToLiveUpdated.targetBytesFormat == "png"
            assert self.bytesConfigFileTimeToLiveUpdated.targetBytesIsBinary == True

            checksum = self.bytesConfigFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTimeToLiveUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileTimeToLiveUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileTimeToLiveUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTimeToLiveUpdated, attrName)
            assert getattr(self.bytesConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.bytesConfigFileTimeToLiveUpdated) == "class not conform"

            setattr(self.bytesConfigFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTimeToLiveUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileTimeToLiveUpdated.set_target_from_file, self.bytesConfigFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesConfigFileTimeToLiveUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTimeToLiveUpdated.targetConfigIsValid == True
            assert self.bytesConfigFileTimeToLiveUpdated.targetConfigFormat == "bytes"
            assert self.bytesConfigFileTimeToLiveUpdated.targetConfigIsComplete == True

            checksum = self.bytesConfigFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTimeToLiveUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileTimeToLiveUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTimeToLiveUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileTimeToLiveUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTimeToLiveUpdated, attrName)
            assert getattr(self.bytesConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.bytesConfigFileTimeToLiveUpdated) == "class not conform"

            setattr(self.bytesConfigFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileTimeToLiveUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTimeToLiveUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileTimeToLiveUpdated.to_dict()
        checksum = self.bytesConfigFileTimeToLiveUpdated.checksum

        assert self.bytesConfigFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.bytesConfigFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.bytesConfigFileTimeToLiveUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(BytesFileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.bytesConfigFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(BytesFileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.bytesConfigFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(BytesFileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.bytesConfigFileTimeToLiveUpdated.lock()
        assert self.bytesConfigFileTimeToLiveUpdated.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTimeToLiveUpdated.from_dict(data) == False