"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderOperationEvent import *

class Test_folderOperationEvent_u(unittest.TestCase):
    """
        testing class of the FolderOperationEvent

            attribute:
                folderOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFolderPath
                    folderAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFolderPath_conformity
                        check_folderAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderOperationEvent = FolderOperationEvent(
            id=1,
            targetFolderPath="data/reports",
            folderAction="copy",
            targetFolderSize=100,
            targetFolderName="reports",
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderOperationEvent",
            event="folder operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderOperationEvent, FolderOperationEvent)
        assert isinstance(self.folderOperationEvent, FolderEvent)
        assert isinstance(self.folderOperationEvent, ClassEvent)
        assert isinstance(self.folderOperationEvent, Event)
        assert isinstance(self.folderOperationEvent, MainClass)
        assert isinstance(self.folderOperationEvent, Exception)

        assert self.folderOperationEvent.id == 1
        assert self.folderOperationEvent.targetFolderPath == "data/reports"
        assert self.folderOperationEvent.folderAction == "copy"
        assert self.folderOperationEvent.targetFolderSize == 100
        assert self.folderOperationEvent.targetFolderName == "reports"
        assert self.folderOperationEvent.targetFolderFileCount == 12
        assert self.folderOperationEvent.targetId == 42
        assert self.folderOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderOperationEvent.eventType == "folderOperationEvent"
        assert self.folderOperationEvent.event == "folder operation event"
        assert self.folderOperationEvent.classType == "FolderOperationEvent"
        assert self.folderOperationEvent.className == "FolderOperationEvent"
        assert self.folderOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFolderPath == ""
        assert defaultEvt.folderAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderOperationEvent"
        assert defaultEvt.event == "folder operation event"
        assert defaultEvt.classType == "FolderOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderOperationEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderOperationEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderOperationEvent(folderAction=123)
        with self.assertRaises(TypeError):
            FolderOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderOperationEvent.to_dict()
        createdEvent = FolderOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "copy"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderOperationEvent.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderOperationEvent.to_json()
        createdEvent = FolderOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "copy"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderOperationEvent.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderOperationEvent.to_bytes()
        createdEvent = FolderOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "copy"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderOperationEvent.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFolderPath(self):
        assert self.folderOperationEvent.targetFolderPath == "data/reports"

    def test_targetFolderPath_setter(self):
        self.folderOperationEvent.targetFolderPath = "updated"
        assert self.folderOperationEvent.targetFolderPath == "updated"

        self.folderOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderOperationEvent.targetFolderPath = "blocked"
        self.folderOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderOperationEvent.targetFolderPath = 123

    def test_folderAction(self):
        assert self.folderOperationEvent.folderAction == "copy"

    def test_folderAction_setter(self):
        self.folderOperationEvent.folderAction = "updated"
        assert self.folderOperationEvent.folderAction == "updated"

        self.folderOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderOperationEvent.folderAction = "blocked"
        self.folderOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderOperationEvent.folderAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFolderPath_conformity(self):
        assert self.folderOperationEvent.check_targetFolderPath_conformity() == True
        with mock.patch.object(self.folderOperationEvent, "_targetFolderPath", new=123):
            assert self.folderOperationEvent.check_targetFolderPath_conformity() == False
            assert self.folderOperationEvent.check_attributes_conformity() == False
            assert self.folderOperationEvent.to_dict() == {}
            assert str(self.folderOperationEvent) == "class not conform"

    def test_check_folderAction_conformity(self):
        assert self.folderOperationEvent.check_folderAction_conformity() == True
        with mock.patch.object(self.folderOperationEvent, "_folderAction", new=123):
            assert self.folderOperationEvent.check_folderAction_conformity() == False
            assert self.folderOperationEvent.check_attributes_conformity() == False
            assert self.folderOperationEvent.to_dict() == {}
            assert str(self.folderOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.folderOperationEvent.check_attributes_conformity() == True

        with patch.object(FolderEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetFolderPath": "updated_path",
            "folderAction": "updated_folderAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderOperationEvent.update(updateData) == True
        assert self.folderOperationEvent.id == 99
        assert self.folderOperationEvent.targetFolderPath == "updated_path"
        assert self.folderOperationEvent.folderAction == "updated_folderAction"
        assert self.folderOperationEvent.targetId == 88

        assert self.folderOperationEvent.update(False) == False
        assert self.folderOperationEvent.update({"unknownOnly": 123}) == False

        self.folderOperationEvent._readOnly = True
        assert self.folderOperationEvent.update(updateData) == False
        self.folderOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderOperationEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["folderAction"] == "copy"
        assert "checksum" in data
        assert "checksum" not in self.folderOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.folderOperationEvent.to_dict()
        data["targetFolderPath"] = "loaded_path"
        data["folderAction"] = "loaded_folderAction"
        assert self.folderOperationEvent.from_dict(data) == True
        assert self.folderOperationEvent.targetFolderPath == "loaded_path"
        assert self.folderOperationEvent.folderAction == "loaded_folderAction"

        assert self.folderOperationEvent.from_dict(False) == False
        assert self.folderOperationEvent.from_dict({"bad": "dict"}) == False

        self.folderOperationEvent._readOnly = True
        assert self.folderOperationEvent.from_dict(data) == False
        self.folderOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFolderPath: data/reports" in strOutput
        assert "folderAction: copy" in strOutput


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

        for setTarget in (self.folderOperationEvent.set_target_from_folder, self.folderOperationEvent.set_target_from_instance):
            self.folderOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderOperationEvent.targetId == 55
            assert self.folderOperationEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderOperationEvent.targetClassName == "CustomFolder"
            assert self.folderOperationEvent.targetClassId == 12
            assert self.folderOperationEvent.targetClassCode == 0x120
            assert self.folderOperationEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderOperationEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderOperationEvent.targetFolderName == sourceFolder.folderName
            assert self.folderOperationEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderOperationEvent.lock()
        assert self.folderOperationEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderOperationEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderOperationEvent.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderOperationEvent.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderOperationEvent.targetFolderSize == 88
        assert self.folderOperationEvent.targetFolderPath == "data/updated"
        assert self.folderOperationEvent.targetFolderName == "updated"
        assert self.folderOperationEvent.targetFolderFileCount == 8
        assert self.folderOperationEvent.targetId == 43
        assert self.folderOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderOperationEvent(
            targetFolderPath="_identity",
            folderAction="_identity",
            targetFolderSize=1,
            targetFolderName="_identity",
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderOperationEvent_identity",
            event="folder operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderOperationEvent_identity",
            description="instance of folder operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder operation event_identity",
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
                FolderOperationEvent.__init_from_dict__(instance.to_dict()),
                FolderOperationEvent.__init_from_json__(instance.to_json()),
                FolderOperationEvent.__init_from_bytes__(instance.to_bytes())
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
