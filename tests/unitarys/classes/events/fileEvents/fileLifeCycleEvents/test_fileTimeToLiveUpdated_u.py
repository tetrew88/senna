"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveUpdated import *

class Test_fileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the FileTimeToLiveUpdated

            attribute:
                fileTimeToLiveUpdated: class to test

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
        self.fileTimeToLiveUpdated = FileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileLifeCycleEvent",
            event="file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTimeToLiveUpdated",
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
        assert isinstance(self.fileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.fileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.fileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.fileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.fileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.fileTimeToLiveUpdated, Event)
        assert isinstance(self.fileTimeToLiveUpdated, MainClass)
        assert isinstance(self.fileTimeToLiveUpdated, Exception)

        assert self.fileTimeToLiveUpdated.id == 1
        assert self.fileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.fileTimeToLiveUpdated.newTimeToLive == 300
        assert self.fileTimeToLiveUpdated.targetFilePath == "data/report.txt"
        assert self.fileTimeToLiveUpdated.targetFileName == "report.txt"
        assert self.fileTimeToLiveUpdated.targetFileSize == 100
        assert self.fileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileTimeToLiveUpdated.targetId == 42
        assert self.fileTimeToLiveUpdated.eventType == "fileLifeCycleEvent"
        assert self.fileTimeToLiveUpdated.classType == "FileTimeToLiveUpdated"
        assert self.fileTimeToLiveUpdated.className == "FileTimeToLiveUpdated"
        assert self.fileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileLifeCycleEvent"
        assert defaultEvt.event == "file time to live updated"
        assert defaultEvt.classType == "FileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTimeToLiveUpdated.to_dict()
        createdEvent = FileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileTimeToLiveUpdated.to_json()
        createdEvent = FileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileTimeToLiveUpdated.to_bytes()
        createdEvent = FileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.fileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.fileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.fileTimeToLiveUpdated.oldTimeToLive == 120

        self.fileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileTimeToLiveUpdated.oldTimeToLive = 240
        self.fileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.fileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.fileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.fileTimeToLiveUpdated.newTimeToLive = 600
        assert self.fileTimeToLiveUpdated.newTimeToLive == 600

        self.fileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileTimeToLiveUpdated.newTimeToLive = 900
        self.fileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.fileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.fileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.fileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.fileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.fileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.fileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.fileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.fileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.fileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileTimeToLiveUpdated.update(updateData) == True
        assert self.fileTimeToLiveUpdated.id == 99
        assert self.fileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.fileTimeToLiveUpdated.newTimeToLive == 500
        assert self.fileTimeToLiveUpdated.targetId == 88

        assert self.fileTimeToLiveUpdated.update(False) == False
        assert self.fileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.fileTimeToLiveUpdated._readOnly = True
        assert self.fileTimeToLiveUpdated.update(updateData) == False
        self.fileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.fileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.fileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.fileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.fileTimeToLiveUpdated.from_dict(data) == True
        assert self.fileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.fileTimeToLiveUpdated.newTimeToLive == 720

        assert self.fileTimeToLiveUpdated.from_dict(False) == False
        assert self.fileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.fileTimeToLiveUpdated._readOnly = True
        assert self.fileTimeToLiveUpdated.from_dict(data) == False
        self.fileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.fileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.fileTimeToLiveUpdated) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileTimeToLiveUpdated.set_target_from_file, self.fileTimeToLiveUpdated.set_target_from_instance):
            self.fileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileTimeToLiveUpdated.targetId == 55
            assert self.fileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.fileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.fileTimeToLiveUpdated.targetClassId == 12
            assert self.fileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.fileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.fileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.fileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.fileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileTimeToLiveUpdated.targetId == 55
            assert self.fileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.fileTimeToLiveUpdated.lock()
        assert self.fileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.fileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileTimeToLiveUpdated.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileTimeToLiveUpdated.targetFilePath == "data/updated.txt"
        assert self.fileTimeToLiveUpdated.targetFileName == "updated.txt"
        assert self.fileTimeToLiveUpdated.targetFileSize == 88
        assert self.fileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileTimeToLiveUpdated.targetId == 43
        assert self.fileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file time to live updated event_identity",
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
                FileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                FileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                FileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
