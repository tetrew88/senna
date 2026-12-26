"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolMetadataEvent import *

class Test_toolMetadataEvent_u(unittest.TestCase):
    """
        testing class of the ToolMetadataEvent

            attribute:
                toolMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolMetadataEvent = ToolMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="toolMetadataEvent",
            event="tool metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolMetadataEvent, ToolMetadataEvent)
        assert isinstance(self.toolMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.toolMetadataEvent, ToolEvent)
        assert isinstance(self.toolMetadataEvent, ClassEvent)
        assert isinstance(self.toolMetadataEvent, Event)
        assert isinstance(self.toolMetadataEvent, MainClass)
        assert isinstance(self.toolMetadataEvent, Exception)

        assert self.toolMetadataEvent.id == 1
        assert self.toolMetadataEvent.metadataField == "extraData"
        assert self.toolMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.toolMetadataEvent.targetToolId == 100
        assert self.toolMetadataEvent.targetToolType == "systemTool"
        assert self.toolMetadataEvent.targetToolName == "system scanner"
        assert self.toolMetadataEvent.targetToolVersion == "2.0.1"
        assert self.toolMetadataEvent.targetId == 42
        assert self.toolMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolMetadataEvent.eventType == "toolMetadataEvent"
        assert self.toolMetadataEvent.classType == "ToolMetadataEvent"
        assert self.toolMetadataEvent.className == "ToolMetadataEvent"
        assert self.toolMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "toolMetadataEvent"
        assert defaultEvent.event == "tool metadata event"
        assert defaultEvent.classType == "ToolMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            ToolMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ToolMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolMetadataEvent.to_dict()
        createdEvent = ToolMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolMetadataEvent.to_json()
        createdEvent = ToolMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.metadataField == self.toolMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.toolMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolMetadataEvent.to_bytes()
        createdEvent = ToolMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.metadataField == self.toolMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.toolMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.toolMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.toolMetadataEvent.metadataField = "description"
        assert self.toolMetadataEvent.metadataField == "description"

        self.toolMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolMetadataEvent.metadataField = "blocked"
        self.toolMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.toolMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.toolMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.toolMetadataEvent.modifiedKeys == ["host", "port"]

        self.toolMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolMetadataEvent.modifiedKeys = ["blocked"]
        self.toolMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.toolMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.toolMetadataEvent, "_metadataField", new=123):
            assert self.toolMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.toolMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.toolMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.toolMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.toolMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.toolMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolMetadataEvent.update(updateData) == True
        assert self.toolMetadataEvent.id == 99
        assert self.toolMetadataEvent.metadataField == "sourceName"
        assert self.toolMetadataEvent.modifiedKeys == ["origin"]
        assert self.toolMetadataEvent.targetId == 88

        assert self.toolMetadataEvent.update(False) == False
        assert self.toolMetadataEvent.update({"unknownOnly": 123}) == False

        self.toolMetadataEvent._readOnly = True
        assert self.toolMetadataEvent.update(updateData) == False
        self.toolMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.toolMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolMetadataEvent, 'check_conformity', return_value=False):
            assert self.toolMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.toolMetadataEvent.from_dict(data) == True
        assert self.toolMetadataEvent.metadataField == "description"
        assert self.toolMetadataEvent.modifiedKeys == ["summary"]

        assert self.toolMetadataEvent.from_dict(False) == False
        assert self.toolMetadataEvent.from_dict({"bad": "dict"}) == False

        self.toolMetadataEvent._readOnly = True
        assert self.toolMetadataEvent.from_dict(data) == False
        self.toolMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.toolMetadataEvent) == "class not conform"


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

        for setTarget in (self.toolMetadataEvent.set_target_from_tool, self.toolMetadataEvent.set_target_from_instance):
            self.toolMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolMetadataEvent.targetId == 55
            assert self.toolMetadataEvent.targetClassUuid == sourceTool.uuid
            assert self.toolMetadataEvent.targetClassName == "CustomTool"
            assert self.toolMetadataEvent.targetClassId == 12
            assert self.toolMetadataEvent.targetClassCode == 0x120
            assert self.toolMetadataEvent.targetToolId == 77
            assert self.toolMetadataEvent.targetToolType == "customTool"
            assert self.toolMetadataEvent.targetToolName == "custom scanner"
            assert self.toolMetadataEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolMetadataEvent.targetId == 55
            assert self.toolMetadataEvent.targetToolId == 77

        self.toolMetadataEvent.lock()
        assert self.toolMetadataEvent.set_target_from_tool(sourceTool) == False
        assert self.toolMetadataEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolMetadataEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolMetadataEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolMetadataEvent.targetToolId == 88
        assert self.toolMetadataEvent.targetToolType == "updatedTool"
        assert self.toolMetadataEvent.targetToolName == "updated name"
        assert self.toolMetadataEvent.targetToolVersion == "2.0.4"
        assert self.toolMetadataEvent.targetId == 43
        assert self.toolMetadataEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolMetadataEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolMetadataEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolMetadataEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolMetadataEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolMetadataEvent, attrName, new=badValue):
                assert self.toolMetadataEvent.check_attributes_conformity() == False
                assert self.toolMetadataEvent.to_dict() == {}
                assert str(self.toolMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolMetadataEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolMetadataEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="toolMetadataEvent_identity",
            event="tool metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolMetadataEvent_identity",
            description="instance of tool metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool metadata event_identity",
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
                ToolMetadataEvent.__init_from_dict__(instance.to_dict()),
                ToolMetadataEvent.__init_from_json__(instance.to_json()),
                ToolMetadataEvent.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = ToolMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys
