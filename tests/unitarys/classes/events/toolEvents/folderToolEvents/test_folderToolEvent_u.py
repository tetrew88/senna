"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.folderToolEvents.folderToolEvent import *

class Test_folderToolEvent_u(unittest.TestCase):
    """
        testing class of the FolderToolEvent

            attribute:
                folderToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    folderPath
                    folderAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_folderPath_conformity
                        check_folderAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderToolEvent = FolderToolEvent(
            id=1,
            folderPath="data/reports",
            folderAction="list",
            targetToolId=100,
            targetToolType="folderTool",
            targetToolName="folder manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderToolEvent",
            event="folder tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderToolEvent, FolderToolEvent)
        assert isinstance(self.folderToolEvent, ToolEvent)
        assert isinstance(self.folderToolEvent, ClassEvent)
        assert isinstance(self.folderToolEvent, Event)
        assert isinstance(self.folderToolEvent, MainClass)
        assert isinstance(self.folderToolEvent, Exception)

        assert self.folderToolEvent.id == 1
        assert self.folderToolEvent.folderPath == "data/reports"
        assert self.folderToolEvent.folderAction == "list"
        assert self.folderToolEvent.targetToolId == 100
        assert self.folderToolEvent.targetToolType == "folderTool"
        assert self.folderToolEvent.targetToolName == "folder manager"
        assert self.folderToolEvent.targetToolVersion == "2.0.1"
        assert self.folderToolEvent.targetId == 42
        assert self.folderToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderToolEvent.eventType == "folderToolEvent"
        assert self.folderToolEvent.event == "folder tool event"
        assert self.folderToolEvent.classType == "FolderToolEvent"
        assert self.folderToolEvent.className == "FolderToolEvent"
        assert self.folderToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.folderPath == ""
        assert defaultEvt.folderAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderToolEvent"
        assert defaultEvt.event == "folder tool event"
        assert defaultEvt.classType == "FolderToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderToolEvent(folderPath=123)
        with self.assertRaises(TypeError):
            FolderToolEvent(folderAction=123)
        with self.assertRaises(TypeError):
            FolderToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderToolEvent.to_dict()
        createdEvent = FolderToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.folderPath == "data/reports"
        assert createdEvent.folderAction == "list"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderToolEvent.__init_from_dict__({"folderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderToolEvent.to_json()
        createdEvent = FolderToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.folderPath == "data/reports"
        assert createdEvent.folderAction == "list"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderToolEvent.__init_from_json__(json.dumps({"folderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderToolEvent.to_bytes()
        createdEvent = FolderToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.folderPath == "data/reports"
        assert createdEvent.folderAction == "list"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderToolEvent.__init_from_bytes__(json.dumps({"folderPath": "data/reports"}).encode(BYTES_ENCODING))


    ###properties###
    def test_folderPath(self):
        assert self.folderToolEvent.folderPath == "data/reports"

    def test_folderPath_setter(self):
        self.folderToolEvent.folderPath = "updated"
        assert self.folderToolEvent.folderPath == "updated"

        self.folderToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderToolEvent.folderPath = "blocked"
        self.folderToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderToolEvent.folderPath = 123

    def test_folderAction(self):
        assert self.folderToolEvent.folderAction == "list"

    def test_folderAction_setter(self):
        self.folderToolEvent.folderAction = "updated"
        assert self.folderToolEvent.folderAction == "updated"

        self.folderToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderToolEvent.folderAction = "blocked"
        self.folderToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderToolEvent.folderAction = 123

    ###methods###
    """check methods"""
    def test_check_folderPath_conformity(self):
        assert self.folderToolEvent.check_folderPath_conformity() == True
        with mock.patch.object(self.folderToolEvent, "_folderPath", new=123):
            assert self.folderToolEvent.check_folderPath_conformity() == False
            assert self.folderToolEvent.check_attributes_conformity() == False
            assert self.folderToolEvent.to_dict() == {}
            assert str(self.folderToolEvent) == "class not conform"

    def test_check_folderAction_conformity(self):
        assert self.folderToolEvent.check_folderAction_conformity() == True
        with mock.patch.object(self.folderToolEvent, "_folderAction", new=123):
            assert self.folderToolEvent.check_folderAction_conformity() == False
            assert self.folderToolEvent.check_attributes_conformity() == False
            assert self.folderToolEvent.to_dict() == {}
            assert str(self.folderToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.folderToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "folderPath": "updated_folderPath",
            "folderAction": "updated_folderAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderToolEvent.update(updateData) == True
        assert self.folderToolEvent.id == 99
        assert self.folderToolEvent.folderPath == "updated_folderPath"
        assert self.folderToolEvent.folderAction == "updated_folderAction"
        assert self.folderToolEvent.targetId == 88

        assert self.folderToolEvent.update(False) == False
        assert self.folderToolEvent.update({"unknownOnly": 123}) == False

        self.folderToolEvent._readOnly = True
        assert self.folderToolEvent.update(updateData) == False
        self.folderToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderToolEvent.to_dict()
        assert data["folderPath"] == "data/reports"
        assert data["folderAction"] == "list"
        assert "checksum" in data
        assert "checksum" not in self.folderToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.folderToolEvent.to_dict()
        data["folderPath"] = "loaded_folderPath"
        data["folderAction"] = "loaded_folderAction"
        assert self.folderToolEvent.from_dict(data) == True
        assert self.folderToolEvent.folderPath == "loaded_folderPath"
        assert self.folderToolEvent.folderAction == "loaded_folderAction"

        assert self.folderToolEvent.from_dict(False) == False
        assert self.folderToolEvent.from_dict({"bad": "dict"}) == False

        self.folderToolEvent._readOnly = True
        assert self.folderToolEvent.from_dict(data) == False
        self.folderToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderToolEvent)
        assert "id: 1" in strOutput
        assert "folderPath: data/reports" in strOutput
        assert "folderAction: list" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = FolderTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.folderToolEvent.set_target_from_tool, self.folderToolEvent.set_target_from_instance):
            self.folderToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.folderToolEvent.targetId == 55
            assert self.folderToolEvent.targetClassUuid == sourceTool.uuid
            assert self.folderToolEvent.targetClassName == "CustomTool"
            assert self.folderToolEvent.targetClassId == 12
            assert self.folderToolEvent.targetClassCode == 0x120
            assert self.folderToolEvent.targetToolId == 77
            assert self.folderToolEvent.targetToolType == "customTool"
            assert self.folderToolEvent.targetToolName == "custom scanner"
            assert self.folderToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.folderToolEvent.targetId == 55
            assert self.folderToolEvent.targetToolId == 77

        self.folderToolEvent.lock()
        assert self.folderToolEvent.set_target_from_tool(sourceTool) == False
        assert self.folderToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.folderToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "folderTool"
        assert data["targetToolName"] == "folder manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FolderToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "folderTool"
        assert rebuilt.targetToolName == "folder manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.folderToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderToolEvent.targetToolId == 88
        assert self.folderToolEvent.targetToolType == "updatedTool"
        assert self.folderToolEvent.targetToolName == "updated name"
        assert self.folderToolEvent.targetToolVersion == "2.0.4"
        assert self.folderToolEvent.targetId == 43
        assert self.folderToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderToolEvent(
            folderPath="_identity",
            folderAction="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderToolEvent_identity",
            event="folder tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderToolEvent_identity",
            description="instance of folder tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tool event_identity",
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
                FolderToolEvent.__init_from_dict__(instance.to_dict()),
                FolderToolEvent.__init_from_json__(instance.to_json()),
                FolderToolEvent.__init_from_bytes__(instance.to_bytes())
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
