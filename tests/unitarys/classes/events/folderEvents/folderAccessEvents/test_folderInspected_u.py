"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderInspected import *

class Test_folderInspected_u(unittest.TestCase):
    """
        testing class of the FolderInspected

            attribute:
                folderInspected: class to test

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
        self.folderInspected = FolderInspected(
            id=1,
            accessorName="debug_console",
            accessType="inspect",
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
            event="folder inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderInspected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderInspected, FolderInspected)
        assert isinstance(self.folderInspected, FolderAccessEvent)
        assert isinstance(self.folderInspected, ClassAccessEvent)
        assert isinstance(self.folderInspected, FolderEvent)
        assert isinstance(self.folderInspected, ClassEvent)
        assert isinstance(self.folderInspected, Event)
        assert isinstance(self.folderInspected, MainClass)
        assert isinstance(self.folderInspected, Exception)

        assert self.folderInspected.id == 1
        assert self.folderInspected.accessorName == "debug_console"
        assert self.folderInspected.accessType == "inspect"
        assert self.folderInspected.targetFolderPath == "data/reports"
        assert self.folderInspected.targetFolderName == "reports"
        assert self.folderInspected.targetFolderSize == 100
        assert self.folderInspected.targetFolderFileCount == 12
        assert self.folderInspected.targetId == 42
        assert self.folderInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.folderInspected.eventType == "folderAccessEvent"
        assert self.folderInspected.event == "folder inspected"
        assert self.folderInspected.classType == "FolderInspected"
        assert self.folderInspected.className == "FolderInspected"
        assert self.folderInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderAccessEvent"
        assert defaultEvt.event == "folder inspected"
        assert defaultEvt.classType == "FolderInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderInspected):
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
            FolderInspected(accessorName=123)
        with self.assertRaises(TypeError):
            FolderInspected(accessType=123)
        with self.assertRaises(TypeError):
            FolderInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderInspected.to_dict()
        createdEvent = FolderInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderInspected)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderInspected.to_json()
        createdEvent = FolderInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderInspected)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderInspected.to_bytes()
        createdEvent = FolderInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderInspected)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderInspected.set_target_from_folder, self.folderInspected.set_target_from_instance):
            self.folderInspected.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderInspected.targetId == 55
            assert self.folderInspected.targetClassUuid == sourceFolder.uuid
            assert self.folderInspected.targetClassName == "CustomFolder"
            assert self.folderInspected.targetClassId == 12
            assert self.folderInspected.targetClassCode == 0x120
            assert self.folderInspected.targetFolderPath == sourceFolder.folderPath
            assert self.folderInspected.targetFolderName == sourceFolder.folderName
            assert self.folderInspected.targetFolderSize == sourceFolder.folderSize
            assert self.folderInspected.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderInspected.targetId == 55
            assert self.folderInspected.targetFolderSize == sourceFolder.folderSize

        self.folderInspected.lock()
        assert self.folderInspected.set_target_from_folder(sourceFolder) == False
        assert self.folderInspected.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderInspected.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderInspected.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderInspected.targetFolderPath == "data/updated"
        assert self.folderInspected.targetFolderName == "updated"
        assert self.folderInspected.targetFolderSize == 88
        assert self.folderInspected.targetFolderFileCount == 8
        assert self.folderInspected.targetId == 43
        assert self.folderInspected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderInspected(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="folder inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderInspected_identity",
            description="instance of folder inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder inspected event_identity",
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
                FolderInspected.__init_from_dict__(instance.to_dict()),
                FolderInspected.__init_from_json__(instance.to_json()),
                FolderInspected.__init_from_bytes__(instance.to_bytes())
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
