"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveResetted import *

class Test_fileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the FileTimeToLiveResetted

            attribute:
                fileTimeToLiveResetted: class to test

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
        self.fileTimeToLiveResetted = FileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTimeToLiveResetted",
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
        assert isinstance(self.fileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.fileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.fileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.fileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.fileTimeToLiveResetted, FileEvent)
        assert isinstance(self.fileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.fileTimeToLiveResetted, Event)
        assert isinstance(self.fileTimeToLiveResetted, MainClass)
        assert isinstance(self.fileTimeToLiveResetted, Exception)

        assert self.fileTimeToLiveResetted.id == 1
        assert self.fileTimeToLiveResetted.oldTimeToLive == 120
        assert self.fileTimeToLiveResetted.newTimeToLive == 120
        assert self.fileTimeToLiveResetted.targetFilePath == "data/report.txt"
        assert self.fileTimeToLiveResetted.targetFileName == "report.txt"
        assert self.fileTimeToLiveResetted.targetFileSize == 100
        assert self.fileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileTimeToLiveResetted.targetId == 42
        assert self.fileTimeToLiveResetted.eventType == "fileLifeCycleEvent"
        assert self.fileTimeToLiveResetted.event == "file time to live resetted"
        assert self.fileTimeToLiveResetted.classType == "FileTimeToLiveResetted"
        assert self.fileTimeToLiveResetted.className == "FileTimeToLiveResetted"
        assert self.fileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileLifeCycleEvent"
        assert defaultEvt.event == "file time to live resetted"
        assert defaultEvt.classType == "FileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileTimeToLiveResetted):
            raise defaultEvt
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
            FileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTimeToLiveResetted.to_dict()
        createdEvent = FileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileTimeToLiveResetted.to_json()
        createdEvent = FileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileTimeToLiveResetted.to_bytes()
        createdEvent = FileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = File(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.fileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.fileTimeToLiveResetted.targetId == 77
        assert self.fileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.fileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.fileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.fileTimeToLiveResetted.newTimeToLive == 3600

        assert self.fileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.fileTimeToLiveResetted._readOnly = True
        assert self.fileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.fileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileTimeToLiveResetted.set_target_from_file, self.fileTimeToLiveResetted.set_target_from_instance):
            self.fileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileTimeToLiveResetted.targetId == 55
            assert self.fileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.fileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.fileTimeToLiveResetted.targetClassId == 12
            assert self.fileTimeToLiveResetted.targetClassCode == 0x120
            assert self.fileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.fileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.fileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.fileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileTimeToLiveResetted.targetId == 55
            assert self.fileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.fileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.fileTimeToLiveResetted.newTimeToLive == 3600

        self.fileTimeToLiveResetted.lock()
        assert self.fileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.fileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileTimeToLiveResetted.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileTimeToLiveResetted.targetFilePath == "data/updated.txt"
        assert self.fileTimeToLiveResetted.targetFileName == "updated.txt"
        assert self.fileTimeToLiveResetted.targetFileSize == 88
        assert self.fileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileTimeToLiveResetted.targetId == 43
        assert self.fileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTimeToLiveResetted(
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
            event="file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file time to live resetted event_identity",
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
                FileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                FileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                FileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
