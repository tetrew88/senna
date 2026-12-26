"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.toolComparisonError import *

class Test_toolComparisonError_u(unittest.TestCase):
    """
        testing class of the ToolComparisonError

            attribute:
                toolComparisonError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolComparisonError = ToolComparisonError(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetTool",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="toolComparisonError",
            event="tool comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolComparisonError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolComparisonError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolComparisonErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolComparisonError, ToolComparisonError)
        assert isinstance(self.toolComparisonError, ClassComparisonError)
        assert isinstance(self.toolComparisonError, ClassComparisonEvent)
        assert isinstance(self.toolComparisonError, ClassError)
        assert isinstance(self.toolComparisonError, ToolError)
        assert isinstance(self.toolComparisonError, ToolEvent)
        assert isinstance(self.toolComparisonError, ClassEvent)
        assert isinstance(self.toolComparisonError, Error)
        assert isinstance(self.toolComparisonError, Event)
        assert isinstance(self.toolComparisonError, MainClass)
        assert isinstance(self.toolComparisonError, Exception)

        assert self.toolComparisonError.id == 1
        assert self.toolComparisonError.comparedId == 99
        assert self.toolComparisonError.comparedClassUuid == "compared-target-uuid-5678"
        assert self.toolComparisonError.targetId == 42
        assert self.toolComparisonError.eventType == "toolComparisonError"
        assert self.toolComparisonError.event == "tool comparison error"
        assert self.toolComparisonError.eventCode == 500
        assert self.toolComparisonError.classType == "ToolComparisonError"
        assert self.toolComparisonError.className == "ToolComparisonError"
        assert self.toolComparisonError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolComparisonError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolComparisonError"
        assert defaultErr.event == "tool comparison error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolComparisonError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(ToolEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ToolComparisonError(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ToolComparisonError(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            ToolComparisonError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolComparisonError.to_dict()
        createdError = ToolComparisonError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolComparisonError)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassComparisonEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolComparisonError.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolComparisonError.to_json()
        createdError = ToolComparisonError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolComparisonError)
        assert isinstance(createdError, ToolError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolComparisonError.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolComparisonError.to_bytes()
        createdError = ToolComparisonError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolComparisonError)
        assert isinstance(createdError, ToolError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolComparisonError.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolComparisonError.set_target_from_tool, self.toolComparisonError.set_target_from_instance):
            self.toolComparisonError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolComparisonError.targetId == 55
            assert self.toolComparisonError.targetClassUuid == sourceTool.uuid
            assert self.toolComparisonError.targetClassName == "CustomTool"
            assert self.toolComparisonError.targetClassId == 12
            assert self.toolComparisonError.targetClassCode == 0x120
            assert self.toolComparisonError.targetToolId == 77
            assert self.toolComparisonError.targetToolType == "customTool"
            assert self.toolComparisonError.targetToolName == "custom scanner"
            assert self.toolComparisonError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolComparisonError.targetId == 55
            assert self.toolComparisonError.targetToolId == 77

        self.toolComparisonError.lock()
        assert self.toolComparisonError.set_target_from_tool(sourceTool) == False
        assert self.toolComparisonError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolComparisonError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolComparisonError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolComparisonError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolComparisonError.targetToolId == 88
        assert self.toolComparisonError.targetToolType == "updatedTool"
        assert self.toolComparisonError.targetToolName == "updated name"
        assert self.toolComparisonError.targetToolVersion == "2.0.4"
        assert self.toolComparisonError.targetId == 43
        assert self.toolComparisonError.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolComparisonError(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolComparisonError(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolComparisonError(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolComparisonError(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolComparisonError, attrName, new=badValue):
                assert self.toolComparisonError.check_attributes_conformity() == False
                assert self.toolComparisonError.to_dict() == {}
                assert str(self.toolComparisonError) == "class not conform"

        with patch.object(ClassComparisonError, 'check_attributes_conformity', return_value=False):
            assert self.toolComparisonError.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolComparisonError)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolComparisonError.to_dict()
        checksum = self.toolComparisonError.checksum

        assert self.toolComparisonError.update(False) == False
        assert self.toolComparisonError.update({"unknownOnly": 123}) == False
        assert self.toolComparisonError.from_dict(False) == False
        assert self.toolComparisonError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassComparisonError, 'from_dict', return_value=False):
            assert self.toolComparisonError.from_dict(data) == False

        with patch.object(ClassComparisonError, 'to_dict', return_value=False):
            assert self.toolComparisonError.to_dict() == {}

        assert self.toolComparisonError.checksum == checksum

        self.toolComparisonError.lock()
        checksum = self.toolComparisonError.checksum
        assert self.toolComparisonError.update({"targetToolId": 999}) == False
        assert self.toolComparisonError.from_dict(data) == False
        assert self.toolComparisonError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolComparisonError(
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
            eventType="toolComparisonError_identity",
            event="tool comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolComparisonError_identity",
            description="instance of tool comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool comparison error of the core_identity",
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
                ToolComparisonError.__init_from_dict__(instance.to_dict()),
                ToolComparisonError.__init_from_json__(instance.to_json()),
                ToolComparisonError.__init_from_bytes__(instance.to_bytes())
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
