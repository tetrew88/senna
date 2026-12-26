"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveUpdated import *

class Test_bytesLogFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the BytesLogFileTimeToLiveUpdated

            attribute:
                bytesLogFileTimeToLiveUpdated: class to test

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
        self.bytesLogFileTimeToLiveUpdated = BytesLogFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileLifeCycleEvent",
            event="bytes log file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileTimeToLiveUpdated",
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
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesLogFileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, Event)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, Exception)

        assert self.bytesLogFileTimeToLiveUpdated.id == 1
        assert self.bytesLogFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.bytesLogFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.bytesLogFileTimeToLiveUpdated.targetFilePath == "data/report.log"
        assert self.bytesLogFileTimeToLiveUpdated.targetFileName == "report.log"
        assert self.bytesLogFileTimeToLiveUpdated.targetFileSize == 100
        assert self.bytesLogFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileTimeToLiveUpdated.targetId == 42
        assert self.bytesLogFileTimeToLiveUpdated.eventType == "bytesLogFileLifeCycleEvent"
        assert self.bytesLogFileTimeToLiveUpdated.classType == "BytesLogFileTimeToLiveUpdated"
        assert self.bytesLogFileTimeToLiveUpdated.className == "BytesLogFileTimeToLiveUpdated"
        assert self.bytesLogFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultEvt.event == "bytes log file time to live updated"
        assert defaultEvt.classType == "BytesLogFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileTimeToLiveUpdated.to_dict()
        createdEvent = BytesLogFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileTimeToLiveUpdated.to_json()
        createdEvent = BytesLogFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileTimeToLiveUpdated.to_bytes()
        createdEvent = BytesLogFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.bytesLogFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.bytesLogFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.bytesLogFileTimeToLiveUpdated.oldTimeToLive == 120

        self.bytesLogFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileTimeToLiveUpdated.oldTimeToLive = 240
        self.bytesLogFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.bytesLogFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.bytesLogFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.bytesLogFileTimeToLiveUpdated.newTimeToLive == 600

        self.bytesLogFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileTimeToLiveUpdated.newTimeToLive = 900
        self.bytesLogFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.bytesLogFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.bytesLogFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.bytesLogFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.bytesLogFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.bytesLogFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.bytesLogFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileTimeToLiveUpdated.update(updateData) == True
        assert self.bytesLogFileTimeToLiveUpdated.id == 99
        assert self.bytesLogFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.bytesLogFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.bytesLogFileTimeToLiveUpdated.targetId == 88

        assert self.bytesLogFileTimeToLiveUpdated.update(False) == False
        assert self.bytesLogFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.bytesLogFileTimeToLiveUpdated._readOnly = True
        assert self.bytesLogFileTimeToLiveUpdated.update(updateData) == False
        self.bytesLogFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.bytesLogFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.bytesLogFileTimeToLiveUpdated.from_dict(data) == True
        assert self.bytesLogFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.bytesLogFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.bytesLogFileTimeToLiveUpdated.from_dict(False) == False
        assert self.bytesLogFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.bytesLogFileTimeToLiveUpdated._readOnly = True
        assert self.bytesLogFileTimeToLiveUpdated.from_dict(data) == False
        self.bytesLogFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.bytesLogFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileTimeToLiveUpdated) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileTimeToLiveUpdated.set_target_from_file, self.bytesLogFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesLogFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTimeToLiveUpdated.targetId == 55
            assert self.bytesLogFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.bytesLogFileTimeToLiveUpdated.targetClassId == 12
            assert self.bytesLogFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.bytesLogFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.bytesLogFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileTimeToLiveUpdated.targetId == 55
            assert self.bytesLogFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.bytesLogFileTimeToLiveUpdated.lock()
        assert self.bytesLogFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileTimeToLiveUpdated.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileTimeToLiveUpdated.targetFilePath == "data/updated.log"
        assert self.bytesLogFileTimeToLiveUpdated.targetFileName == "updated.log"
        assert self.bytesLogFileTimeToLiveUpdated.targetFileSize == 88
        assert self.bytesLogFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileTimeToLiveUpdated.targetId == 43
        assert self.bytesLogFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="bytes log file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of bytes log file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file time to live updated event_identity",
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
                BytesLogFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                BytesLogFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                BytesLogFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesFileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, LogFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, LogFileTimeToLiveUpdated)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileTimeToLiveUpdated, BytesLogFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTimeToLiveUpdated.set_target_from_file, self.bytesLogFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesLogFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTimeToLiveUpdated.targetBytesIsAnalyzed == True
            assert self.bytesLogFileTimeToLiveUpdated.targetBytesFormat == "png"
            assert self.bytesLogFileTimeToLiveUpdated.targetBytesIsBinary == True

            checksum = self.bytesLogFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTimeToLiveUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileTimeToLiveUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.bytesLogFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.bytesLogFileTimeToLiveUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileTimeToLiveUpdated, attrName)
            assert getattr(self.bytesLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.bytesLogFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.bytesLogFileTimeToLiveUpdated) == "class not conform"

            setattr(self.bytesLogFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileTimeToLiveUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileTimeToLiveUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTimeToLiveUpdated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileTimeToLiveUpdated.set_target_from_file, self.bytesLogFileTimeToLiveUpdated.set_target_from_instance):
            self.bytesLogFileTimeToLiveUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileTimeToLiveUpdated.targetLogIsValid == True
            assert self.bytesLogFileTimeToLiveUpdated.targetLogEntryCount == 2
            assert self.bytesLogFileTimeToLiveUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileTimeToLiveUpdated.targetLogIsValid == False
            assert self.bytesLogFileTimeToLiveUpdated.targetLogEntryCount == 2
            assert self.bytesLogFileTimeToLiveUpdated.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileTimeToLiveUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileTimeToLiveUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileTimeToLiveUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.bytesLogFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.bytesLogFileTimeToLiveUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileTimeToLiveUpdated, attrName)
            assert getattr(self.bytesLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.bytesLogFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.bytesLogFileTimeToLiveUpdated) == "class not conform"

            setattr(self.bytesLogFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileTimeToLiveUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileTimeToLiveUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileTimeToLiveUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileTimeToLiveUpdated.to_dict()
        checksum = self.bytesLogFileTimeToLiveUpdated.checksum

        assert self.bytesLogFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.bytesLogFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.bytesLogFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.bytesLogFileTimeToLiveUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(BytesFileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.bytesLogFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(BytesFileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.bytesLogFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(BytesFileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.bytesLogFileTimeToLiveUpdated.lock()
        assert self.bytesLogFileTimeToLiveUpdated.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileTimeToLiveUpdated.from_dict(data) == False