"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolDiffChecked import *

class Test_toolDiffChecked_u(unittest.TestCase):
    """
        testing class of the ToolDiffChecked

            attribute:
                toolDiffChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    differences
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_differences_conformity
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        compare_instances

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
        self.toolDiffChecked = ToolDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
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
            event="tool diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolDiffChecked, ToolDiffChecked)
        assert isinstance(self.toolDiffChecked, ToolComparisonEvent)
        assert isinstance(self.toolDiffChecked, ClassComparisonEvent)
        assert isinstance(self.toolDiffChecked, ToolEvent)
        assert isinstance(self.toolDiffChecked, ClassEvent)
        assert isinstance(self.toolDiffChecked, Event)
        assert isinstance(self.toolDiffChecked, MainClass)
        assert isinstance(self.toolDiffChecked, Exception)

        assert self.toolDiffChecked.id == 1
        assert self.toolDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.toolDiffChecked.isEqual == False
        assert self.toolDiffChecked.comparedId == 99
        assert self.toolDiffChecked.targetToolId == 100
        assert self.toolDiffChecked.targetToolType == "systemTool"
        assert self.toolDiffChecked.targetToolName == "system scanner"
        assert self.toolDiffChecked.targetToolVersion == "2.0.1"
        assert self.toolDiffChecked.targetId == 42
        assert self.toolDiffChecked.eventType == "toolComparisonEvent"
        assert self.toolDiffChecked.classType == "ToolDiffChecked"
        assert self.toolDiffChecked.className == "ToolDiffChecked"
        assert self.toolDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolComparisonEvent"
        assert defaultEvt.event == "tool diff checked"
        assert defaultEvt.classType == "ToolDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolDiffChecked):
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
            ToolDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            ToolDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            ToolDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolDiffChecked.to_dict()
        createdEvent = ToolDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolDiffChecked)
        assert isinstance(createdEvent, ToolComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolDiffChecked.to_json()
        createdEvent = ToolDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolDiffChecked)
        assert createdEvent.differences == self.toolDiffChecked.differences
        assert createdEvent.isEqual == self.toolDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolDiffChecked.to_bytes()
        createdEvent = ToolDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolDiffChecked)
        assert createdEvent.differences == self.toolDiffChecked.differences
        assert createdEvent.isEqual == self.toolDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.toolDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.toolDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.toolDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.toolDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolDiffChecked.differences = {}
        self.toolDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.toolDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.toolDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.toolDiffChecked.isEqual = True
        assert self.toolDiffChecked.isEqual == True

        self.toolDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolDiffChecked.isEqual = False
        self.toolDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.toolDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.toolDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.toolDiffChecked, "_differences", new="bad"):
            assert self.toolDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.toolDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.toolDiffChecked, "_isEqual", new="bad"):
            assert self.toolDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolDiffChecked.check_attributes_conformity() == True

        with patch.object(ToolComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolDiffChecked.check_attributes_conformity() == False

        with patch.object(self.toolDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.toolDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = Tool(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = Tool(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.toolDiffChecked.compare_instances(inst1, inst2) == True
        assert self.toolDiffChecked.targetId == 10
        assert self.toolDiffChecked.comparedId == 20
        assert self.toolDiffChecked.isEqual == False
        assert self.toolDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.toolDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.toolDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.toolDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.toolDiffChecked._readOnly = True
        assert self.toolDiffChecked.compare_instances(inst1, inst2) == False
        self.toolDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolDiffChecked.update(updateData) == True
        assert self.toolDiffChecked.id == 99
        assert self.toolDiffChecked.differences == {}
        assert self.toolDiffChecked.isEqual == True
        assert self.toolDiffChecked.comparedId == 88

        assert self.toolDiffChecked.update(False) == False
        assert self.toolDiffChecked.update({"unknownOnly": 123}) == False

        self.toolDiffChecked._readOnly = True
        assert self.toolDiffChecked.update(updateData) == False
        self.toolDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.toolDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolDiffChecked, 'check_conformity', return_value=False):
            assert self.toolDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.toolDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.toolDiffChecked.from_dict(data) == True
        assert self.toolDiffChecked.differences == {}
        assert self.toolDiffChecked.isEqual == True

        assert self.toolDiffChecked.from_dict(False) == False
        assert self.toolDiffChecked.from_dict({"bad": "dict"}) == False

        self.toolDiffChecked._readOnly = True
        assert self.toolDiffChecked.from_dict(data) == False
        self.toolDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.toolDiffChecked, 'check_conformity', return_value=False):
            assert str(self.toolDiffChecked) == "class not conform"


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

        for setTarget in (self.toolDiffChecked.set_target_from_tool, self.toolDiffChecked.set_target_from_instance):
            self.toolDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolDiffChecked.targetId == 55
            assert self.toolDiffChecked.targetClassUuid == sourceTool.uuid
            assert self.toolDiffChecked.targetClassName == "CustomTool"
            assert self.toolDiffChecked.targetClassId == 12
            assert self.toolDiffChecked.targetClassCode == 0x120
            assert self.toolDiffChecked.targetToolId == 77
            assert self.toolDiffChecked.targetToolType == "customTool"
            assert self.toolDiffChecked.targetToolName == "custom scanner"
            assert self.toolDiffChecked.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolDiffChecked.targetId == 55
            assert self.toolDiffChecked.targetToolId == 77

        self.toolDiffChecked.lock()
        assert self.toolDiffChecked.set_target_from_tool(sourceTool) == False
        assert self.toolDiffChecked.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolDiffChecked.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolDiffChecked.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolDiffChecked.targetToolId == 88
        assert self.toolDiffChecked.targetToolType == "updatedTool"
        assert self.toolDiffChecked.targetToolName == "updated name"
        assert self.toolDiffChecked.targetToolVersion == "2.0.4"
        assert self.toolDiffChecked.targetId == 43
        assert self.toolDiffChecked.readOnly == True


    def test_not_tool_instance_is_refused(self):
        checksum = self.toolDiffChecked.checksum

        assert self.toolDiffChecked.compare_instances(Tool(id=9), MainClass(id=9)) == False
        assert self.toolDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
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
            event="tool diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolDiffChecked_identity",
            description="instance of tool diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool diff checked event_identity",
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
                ToolDiffChecked.__init_from_dict__(instance.to_dict()),
                ToolDiffChecked.__init_from_json__(instance.to_json()),
                ToolDiffChecked.__init_from_bytes__(instance.to_bytes())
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

        assert instance.differences is instance.differences
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_differences(self):
        data = {"audit": {"history": [1]}}
        instance = ToolDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]
