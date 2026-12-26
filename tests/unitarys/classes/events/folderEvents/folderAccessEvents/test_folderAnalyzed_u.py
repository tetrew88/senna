"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAnalyzed import *

class Test_folderAnalyzed_u(unittest.TestCase):
    """
        testing class of the FolderAnalyzed

            attribute:
                folderAnalyzed: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderAnalyzed = FolderAnalyzed(
            id=1,
            accessorName="debug_console",
            accessType="analyze",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderAccessEvent",
            event="folder analyzed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderAnalyzed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderAnalyzed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderAnalyzedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderAnalyzed, FolderAnalyzed)
        assert isinstance(self.folderAnalyzed, FolderAccessEvent)
        assert isinstance(self.folderAnalyzed, ClassAccessEvent)
        assert isinstance(self.folderAnalyzed, FolderEvent)
        assert isinstance(self.folderAnalyzed, ClassEvent)
        assert isinstance(self.folderAnalyzed, Event)
        assert isinstance(self.folderAnalyzed, MainClass)
        assert isinstance(self.folderAnalyzed, Exception)

        assert self.folderAnalyzed.id == 1
        assert self.folderAnalyzed.accessorName == "debug_console"
        assert self.folderAnalyzed.accessType == "analyze"
        assert self.folderAnalyzed.targetFolderPath == "data/reports"
        assert self.folderAnalyzed.targetFolderName == "reports"
        assert self.folderAnalyzed.targetFolderSize == 100
        assert self.folderAnalyzed.targetFolderFileCount == 12
        assert self.folderAnalyzed.targetId == 42
        assert self.folderAnalyzed.targetClassUuid == "test-target-uuid-1234"
        assert self.folderAnalyzed.eventType == "folderAccessEvent"
        assert self.folderAnalyzed.event == "folder analyzed"
        assert self.folderAnalyzed.classType == "FolderAnalyzed"
        assert self.folderAnalyzed.className == "FolderAnalyzed"
        assert self.folderAnalyzed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderAnalyzed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "analyze"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderAccessEvent"
        assert defaultEvt.event == "folder analyzed"
        assert defaultEvt.classType == "FolderAnalyzed"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderAnalyzed):
            raise defaultEvt
        with self.assertRaises(FolderAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderAnalyzed(accessorName=123)
        with self.assertRaises(TypeError):
            FolderAnalyzed(accessType=123)
        with self.assertRaises(TypeError):
            FolderAnalyzed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderAnalyzed.to_dict()
        createdEvent = FolderAnalyzed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderAnalyzed)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderAnalyzed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderAnalyzed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderAnalyzed.to_json()
        createdEvent = FolderAnalyzed.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderAnalyzed)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderAnalyzed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderAnalyzed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderAnalyzed.to_bytes()
        createdEvent = FolderAnalyzed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderAnalyzed)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderAnalyzed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderAnalyzed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.folderAnalyzed.set_target_from_folder, self.folderAnalyzed.set_target_from_instance):
            self.folderAnalyzed.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderAnalyzed.targetId == 55
            assert self.folderAnalyzed.targetClassUuid == sourceFolder.uuid
            assert self.folderAnalyzed.targetClassName == "CustomFolder"
            assert self.folderAnalyzed.targetClassId == 12
            assert self.folderAnalyzed.targetClassCode == 0x120
            assert self.folderAnalyzed.targetFolderPath == sourceFolder.folderPath
            assert self.folderAnalyzed.targetFolderName == sourceFolder.folderName
            assert self.folderAnalyzed.targetFolderSize == sourceFolder.folderSize
            assert self.folderAnalyzed.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderAnalyzed.targetId == 55
            assert self.folderAnalyzed.targetFolderSize == sourceFolder.folderSize

        self.folderAnalyzed.lock()
        assert self.folderAnalyzed.set_target_from_folder(sourceFolder) == False
        assert self.folderAnalyzed.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderAnalyzed.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderAnalyzed.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderAnalyzed.targetFolderPath == "data/updated"
        assert self.folderAnalyzed.targetFolderName == "updated"
        assert self.folderAnalyzed.targetFolderSize == 88
        assert self.folderAnalyzed.targetFolderFileCount == 8
        assert self.folderAnalyzed.targetId == 43
        assert self.folderAnalyzed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderAnalyzed(
            accessorName="_identity",
            accessType="analyze_identity",
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderAccessEvent_identity",
            event="folder analyzed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderAnalyzed_identity",
            description="instance of folder analyzed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderAnalyzed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder analyzed event_identity",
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
                FolderAnalyzed.__init_from_dict__(instance.to_dict()),
                FolderAnalyzed.__init_from_json__(instance.to_json()),
                FolderAnalyzed.__init_from_bytes__(instance.to_bytes())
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
