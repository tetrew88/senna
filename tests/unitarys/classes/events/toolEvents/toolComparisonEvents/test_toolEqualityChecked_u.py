"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolEqualityChecked import *

class Test_toolEqualityChecked_u(unittest.TestCase):
    """
        testing class of the ToolEqualityChecked

            attribute:
                toolEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.toolEqualityChecked = ToolEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedTool",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="toolComparisonEvent",
            event="tool equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolEqualityChecked, ToolEqualityChecked)
        assert isinstance(self.toolEqualityChecked, ToolComparisonEvent)
        assert isinstance(self.toolEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.toolEqualityChecked, ToolEvent)
        assert isinstance(self.toolEqualityChecked, ClassEvent)
        assert isinstance(self.toolEqualityChecked, Event)
        assert isinstance(self.toolEqualityChecked, MainClass)
        assert isinstance(self.toolEqualityChecked, Exception)

        assert self.toolEqualityChecked.id == 1
        assert self.toolEqualityChecked.isEqual == False
        assert self.toolEqualityChecked.comparedId == 99
        assert self.toolEqualityChecked.targetToolId == 100
        assert self.toolEqualityChecked.targetToolType == "systemTool"
        assert self.toolEqualityChecked.targetToolName == "system scanner"
        assert self.toolEqualityChecked.targetToolVersion == "2.0.1"
        assert self.toolEqualityChecked.targetId == 42
        assert self.toolEqualityChecked.eventType == "toolComparisonEvent"
        assert self.toolEqualityChecked.classType == "ToolEqualityChecked"
        assert self.toolEqualityChecked.className == "ToolEqualityChecked"
        assert self.toolEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolComparisonEvent"
        assert defaultEvt.event == "tool equality checked"
        assert defaultEvt.classType == "ToolEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolEqualityChecked):
            raise defaultEvt
        with self.assertRaises(ToolComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            ToolEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ToolEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolEqualityChecked.to_dict()
        createdEvent = ToolEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolEqualityChecked)
        assert isinstance(createdEvent, ToolComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolEqualityChecked.to_json()
        createdEvent = ToolEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolEqualityChecked)
        assert createdEvent.isEqual == self.toolEqualityChecked.isEqual
        assert createdEvent.comparedId == self.toolEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolEqualityChecked.to_bytes()
        createdEvent = ToolEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolEqualityChecked)
        assert createdEvent.isEqual == self.toolEqualityChecked.isEqual
        assert createdEvent.comparedId == self.toolEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.toolEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.toolEqualityChecked.isEqual = True
        assert self.toolEqualityChecked.isEqual == True

        self.toolEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolEqualityChecked.isEqual = False
        self.toolEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.toolEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.toolEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.toolEqualityChecked, "_isEqual", new="bad"):
            assert self.toolEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolEqualityChecked.check_attributes_conformity() == True

        with patch.object(ToolComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.toolEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.toolEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = Tool(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = Tool(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.toolEqualityChecked.check_equality(inst1, inst2) == True
        assert self.toolEqualityChecked.targetId == 10
        assert self.toolEqualityChecked.comparedId == 20
        assert self.toolEqualityChecked.isEqual == False

        assert self.toolEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.toolEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.toolEqualityChecked._readOnly = True
        assert self.toolEqualityChecked.check_equality(inst1, inst2) == False
        self.toolEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolEqualityChecked.update(updateData) == True
        assert self.toolEqualityChecked.id == 99
        assert self.toolEqualityChecked.isEqual == True
        assert self.toolEqualityChecked.comparedId == 88

        assert self.toolEqualityChecked.update(False) == False
        assert self.toolEqualityChecked.update({"unknownOnly": 123}) == False

        self.toolEqualityChecked._readOnly = True
        assert self.toolEqualityChecked.update(updateData) == False
        self.toolEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.toolEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolEqualityChecked, 'check_conformity', return_value=False):
            assert self.toolEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.toolEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.toolEqualityChecked.from_dict(data) == True
        assert self.toolEqualityChecked.isEqual == True

        assert self.toolEqualityChecked.from_dict(False) == False
        assert self.toolEqualityChecked.from_dict({"bad": "dict"}) == False

        self.toolEqualityChecked._readOnly = True
        assert self.toolEqualityChecked.from_dict(data) == False
        self.toolEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.toolEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.toolEqualityChecked) == "class not conform"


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

        for setTarget in (self.toolEqualityChecked.set_target_from_tool, self.toolEqualityChecked.set_target_from_instance):
            self.toolEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolEqualityChecked.targetId == 55
            assert self.toolEqualityChecked.targetClassUuid == sourceTool.uuid
            assert self.toolEqualityChecked.targetClassName == "CustomTool"
            assert self.toolEqualityChecked.targetClassId == 12
            assert self.toolEqualityChecked.targetClassCode == 0x120
            assert self.toolEqualityChecked.targetToolId == 77
            assert self.toolEqualityChecked.targetToolType == "customTool"
            assert self.toolEqualityChecked.targetToolName == "custom scanner"
            assert self.toolEqualityChecked.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolEqualityChecked.targetId == 55
            assert self.toolEqualityChecked.targetToolId == 77

        self.toolEqualityChecked.lock()
        assert self.toolEqualityChecked.set_target_from_tool(sourceTool) == False
        assert self.toolEqualityChecked.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolEqualityChecked.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolEqualityChecked.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolEqualityChecked.targetToolId == 88
        assert self.toolEqualityChecked.targetToolType == "updatedTool"
        assert self.toolEqualityChecked.targetToolName == "updated name"
        assert self.toolEqualityChecked.targetToolVersion == "2.0.4"
        assert self.toolEqualityChecked.targetId == 43
        assert self.toolEqualityChecked.readOnly == True


    def test_not_tool_instance_is_refused(self):
        checksum = self.toolEqualityChecked.checksum

        assert self.toolEqualityChecked.check_equality(Tool(id=9), MainClass(id=9)) == False
        assert self.toolEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="toolComparisonEvent_identity",
            event="tool equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolEqualityChecked_identity",
            description="instance of tool equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool equality checked event_identity",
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
                ToolEqualityChecked.__init_from_dict__(instance.to_dict()),
                ToolEqualityChecked.__init_from_json__(instance.to_json()),
                ToolEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
