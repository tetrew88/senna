"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveUpdated import *

class Test_toolTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the ToolTimeToLiveUpdated

            attribute:
                toolTimeToLiveUpdated: class to test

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

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolTimeToLiveUpdated = ToolTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="toolLifeCycleEvent",
            event="tool time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolTimeToLiveUpdated, ToolTimeToLiveUpdated)
        assert isinstance(self.toolTimeToLiveUpdated, ToolLifeCycleEvent)
        assert isinstance(self.toolTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.toolTimeToLiveUpdated, ToolEvent)
        assert isinstance(self.toolTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.toolTimeToLiveUpdated, Event)
        assert isinstance(self.toolTimeToLiveUpdated, MainClass)
        assert isinstance(self.toolTimeToLiveUpdated, Exception)

        assert self.toolTimeToLiveUpdated.id == 1
        assert self.toolTimeToLiveUpdated.oldTimeToLive == 60
        assert self.toolTimeToLiveUpdated.newTimeToLive == 300
        assert self.toolTimeToLiveUpdated.targetToolId == 100
        assert self.toolTimeToLiveUpdated.targetToolType == "systemTool"
        assert self.toolTimeToLiveUpdated.targetToolName == "system scanner"
        assert self.toolTimeToLiveUpdated.targetToolVersion == "2.0.1"
        assert self.toolTimeToLiveUpdated.targetId == 42
        assert self.toolTimeToLiveUpdated.eventType == "toolLifeCycleEvent"
        assert self.toolTimeToLiveUpdated.classType == "ToolTimeToLiveUpdated"
        assert self.toolTimeToLiveUpdated.className == "ToolTimeToLiveUpdated"
        assert self.toolTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolLifeCycleEvent"
        assert defaultEvt.event == "tool time to live updated"
        assert defaultEvt.classType == "ToolTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ToolTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ToolTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolTimeToLiveUpdated.to_dict()
        createdEvent = ToolTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolTimeToLiveUpdated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolTimeToLiveUpdated.to_json()
        createdEvent = ToolTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolTimeToLiveUpdated.to_bytes()
        createdEvent = ToolTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.toolTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.toolTimeToLiveUpdated.oldTimeToLive = 120
        assert self.toolTimeToLiveUpdated.oldTimeToLive == 120

        self.toolTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolTimeToLiveUpdated.oldTimeToLive = 240
        self.toolTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.toolTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.toolTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.toolTimeToLiveUpdated.newTimeToLive = 600
        assert self.toolTimeToLiveUpdated.newTimeToLive == 600

        self.toolTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolTimeToLiveUpdated.newTimeToLive = 900
        self.toolTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.toolTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.toolTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.toolTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.toolTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.toolTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.toolTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.toolTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(ToolLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.toolTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.toolTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolTimeToLiveUpdated.update(updateData) == True
        assert self.toolTimeToLiveUpdated.id == 99
        assert self.toolTimeToLiveUpdated.oldTimeToLive == 100
        assert self.toolTimeToLiveUpdated.newTimeToLive == 500
        assert self.toolTimeToLiveUpdated.targetId == 88

        assert self.toolTimeToLiveUpdated.update(False) == False
        assert self.toolTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.toolTimeToLiveUpdated._readOnly = True
        assert self.toolTimeToLiveUpdated.update(updateData) == False
        self.toolTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.toolTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.toolTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.toolTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.toolTimeToLiveUpdated.from_dict(data) == True
        assert self.toolTimeToLiveUpdated.oldTimeToLive == 180
        assert self.toolTimeToLiveUpdated.newTimeToLive == 720

        assert self.toolTimeToLiveUpdated.from_dict(False) == False
        assert self.toolTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.toolTimeToLiveUpdated._readOnly = True
        assert self.toolTimeToLiveUpdated.from_dict(data) == False
        self.toolTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.toolTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.toolTimeToLiveUpdated) == "class not conform"


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = Tool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.toolTimeToLiveUpdated.set_target_from_tool, self.toolTimeToLiveUpdated.set_target_from_instance):
            self.toolTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolTimeToLiveUpdated.targetId == 55
            assert self.toolTimeToLiveUpdated.targetClassUuid == sourceTool.uuid
            assert self.toolTimeToLiveUpdated.targetClassName == "CustomTool"
            assert self.toolTimeToLiveUpdated.targetClassId == 12
            assert self.toolTimeToLiveUpdated.targetClassCode == 0x120
            assert self.toolTimeToLiveUpdated.targetToolId == 77
            assert self.toolTimeToLiveUpdated.targetToolType == "customTool"
            assert self.toolTimeToLiveUpdated.targetToolName == "custom scanner"
            assert self.toolTimeToLiveUpdated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolTimeToLiveUpdated.targetId == 55
            assert self.toolTimeToLiveUpdated.targetToolId == 77

        self.toolTimeToLiveUpdated.lock()
        assert self.toolTimeToLiveUpdated.set_target_from_tool(sourceTool) == False
        assert self.toolTimeToLiveUpdated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolTimeToLiveUpdated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolTimeToLiveUpdated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolTimeToLiveUpdated.targetToolId == 88
        assert self.toolTimeToLiveUpdated.targetToolType == "updatedTool"
        assert self.toolTimeToLiveUpdated.targetToolName == "updated name"
        assert self.toolTimeToLiveUpdated.targetToolVersion == "2.0.4"
        assert self.toolTimeToLiveUpdated.targetId == 43
        assert self.toolTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            eventType="toolLifeCycleEvent_identity",
            event="tool time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTimeToLiveUpdated_identity",
            description="instance of tool time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool time to live updated event_identity",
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
                ToolTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                ToolTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                ToolTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
