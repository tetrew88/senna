"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAccessEvent import *

class Test_folderAccessEvent_u(unittest.TestCase):
    """
        testing class of the FolderAccessEvent

            attribute:
                folderAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderAccessEvent = FolderAccessEvent(
            id=1,
            accessorName="audit_service",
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
            event="folder access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderAccessEvent, FolderAccessEvent)
        assert isinstance(self.folderAccessEvent, ClassAccessEvent)
        assert isinstance(self.folderAccessEvent, FolderEvent)
        assert isinstance(self.folderAccessEvent, ClassEvent)
        assert isinstance(self.folderAccessEvent, Event)
        assert isinstance(self.folderAccessEvent, MainClass)
        assert isinstance(self.folderAccessEvent, Exception)

        assert self.folderAccessEvent.id == 1
        assert self.folderAccessEvent.accessorName == "audit_service"
        assert self.folderAccessEvent.accessType == "inspect"
        assert self.folderAccessEvent.targetFolderPath == "data/reports"
        assert self.folderAccessEvent.targetFolderName == "reports"
        assert self.folderAccessEvent.targetFolderSize == 100
        assert self.folderAccessEvent.targetFolderFileCount == 12
        assert self.folderAccessEvent.targetId == 42
        assert self.folderAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderAccessEvent.eventType == "folderAccessEvent"
        assert self.folderAccessEvent.classType == "FolderAccessEvent"
        assert self.folderAccessEvent.className == "FolderAccessEvent"
        assert self.folderAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "list"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "folderAccessEvent"
        assert defaultEvent.event == "folder access event"
        assert defaultEvent.classType == "FolderAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            FolderAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            FolderAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderAccessEvent.to_dict()
        createdEvent = FolderAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderAccessEvent.to_json()
        createdEvent = FolderAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderAccessEvent)
        assert createdEvent.accessorName == self.folderAccessEvent.accessorName
        assert createdEvent.accessType == self.folderAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderAccessEvent.to_bytes()
        createdEvent = FolderAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderAccessEvent)
        assert createdEvent.accessorName == self.folderAccessEvent.accessorName
        assert createdEvent.accessType == self.folderAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.folderAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.folderAccessEvent.accessorName = "monitor_node"
        assert self.folderAccessEvent.accessorName == "monitor_node"

        self.folderAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderAccessEvent.accessorName = "blocked"
        self.folderAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.folderAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.folderAccessEvent.accessType = "verify"
        assert self.folderAccessEvent.accessType == "verify"

        self.folderAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderAccessEvent.accessType = "blocked"
        self.folderAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.folderAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.folderAccessEvent, "_accessorName", new=123):
            assert self.folderAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.folderAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.folderAccessEvent, "_accessType", new=123):
            assert self.folderAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderAccessEvent.check_attributes_conformity() == False

        with patch.object(self.folderAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.folderAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderAccessEvent.update(updateData) == True
        assert self.folderAccessEvent.id == 99
        assert self.folderAccessEvent.accessorName == "security_daemon"
        assert self.folderAccessEvent.accessType == "verify"
        assert self.folderAccessEvent.targetId == 88

        assert self.folderAccessEvent.update(False) == False
        assert self.folderAccessEvent.update({"unknownOnly": 123}) == False

        self.folderAccessEvent._readOnly = True
        assert self.folderAccessEvent.update(updateData) == False
        self.folderAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderAccessEvent, 'check_conformity', return_value=False):
            assert self.folderAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "list"
        assert self.folderAccessEvent.from_dict(data) == True
        assert self.folderAccessEvent.accessorName == "cli_inspector"
        assert self.folderAccessEvent.accessType == "list"

        assert self.folderAccessEvent.from_dict(False) == False
        assert self.folderAccessEvent.from_dict({"bad": "dict"}) == False

        self.folderAccessEvent._readOnly = True
        assert self.folderAccessEvent.from_dict(data) == False
        self.folderAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderAccessEvent, 'check_conformity', return_value=False):
            assert str(self.folderAccessEvent) == "class not conform"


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

        for setTarget in (self.folderAccessEvent.set_target_from_folder, self.folderAccessEvent.set_target_from_instance):
            self.folderAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderAccessEvent.targetId == 55
            assert self.folderAccessEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderAccessEvent.targetClassName == "CustomFolder"
            assert self.folderAccessEvent.targetClassId == 12
            assert self.folderAccessEvent.targetClassCode == 0x120
            assert self.folderAccessEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderAccessEvent.targetFolderName == sourceFolder.folderName
            assert self.folderAccessEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderAccessEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderAccessEvent.targetId == 55
            assert self.folderAccessEvent.targetFolderSize == sourceFolder.folderSize

        self.folderAccessEvent.lock()
        assert self.folderAccessEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderAccessEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderAccessEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderAccessEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderAccessEvent.targetFolderPath == "data/updated"
        assert self.folderAccessEvent.targetFolderName == "updated"
        assert self.folderAccessEvent.targetFolderSize == 88
        assert self.folderAccessEvent.targetFolderFileCount == 8
        assert self.folderAccessEvent.targetId == 43
        assert self.folderAccessEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderAccessEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderAccessEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderAccessEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderAccessEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderAccessEvent, attrName, new=badValue):
                assert self.folderAccessEvent.check_attributes_conformity() == False
                assert self.folderAccessEvent.to_dict() == {}
                assert str(self.folderAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderAccessEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderAccessEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            event="folder access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderAccessEvent_identity",
            description="instance of folder access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder access event_identity",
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
                FolderAccessEvent.__init_from_dict__(instance.to_dict()),
                FolderAccessEvent.__init_from_json__(instance.to_json()),
                FolderAccessEvent.__init_from_bytes__(instance.to_bytes())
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
