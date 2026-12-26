"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolAttributeNotConform import *

class Test_toolAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the ToolAttributeNotConform

            attribute:
                toolAttributeNotConform: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_attributeName_conformity
                        check_expectedType_conformity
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
        self.toolAttributeNotConform = ToolAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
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
            eventType="toolError",
            event="tool attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolAttributeNotConform, ToolAttributeNotConform)
        assert isinstance(self.toolAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.toolAttributeNotConform, ToolError)
        assert isinstance(self.toolAttributeNotConform, ToolEvent)
        assert isinstance(self.toolAttributeNotConform, ClassError)
        assert isinstance(self.toolAttributeNotConform, ClassEvent)
        assert isinstance(self.toolAttributeNotConform, Error)
        assert isinstance(self.toolAttributeNotConform, Event)
        assert isinstance(self.toolAttributeNotConform, MainClass)
        assert isinstance(self.toolAttributeNotConform, Exception)

        assert self.toolAttributeNotConform.attributeName == "priority"
        assert self.toolAttributeNotConform.expectedType == "int"
        assert self.toolAttributeNotConform.eventType == "toolError"
        assert self.toolAttributeNotConform.eventCode == 422
        assert self.toolAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "toolError"
        assert defaultErr.event == "tool attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(ToolAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            ToolAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            ToolAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.toolAttributeNotConform.attributeName = "timeToLive"
        assert self.toolAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.toolAttributeNotConform.attributeName = 123

        self.toolAttributeNotConform.expectedType = "str"
        assert self.toolAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.toolAttributeNotConform.expectedType = 123

        self.toolAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.toolAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.toolAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolAttributeNotConform.to_dict()
        createdError = ToolAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, ToolError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = ToolAttributeNotConform.__init_from_json__(self.toolAttributeNotConform.to_json())
        assert isinstance(createdError, ToolAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            ToolAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = ToolAttributeNotConform.__init_from_bytes__(self.toolAttributeNotConform.to_bytes())
        assert isinstance(createdError, ToolAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            ToolAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.toolAttributeNotConform.check_attributeName_conformity() == True
        assert self.toolAttributeNotConform.check_expectedType_conformity() == True
        assert self.toolAttributeNotConform.check_attributes_conformity() == True

        assert self.toolAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.toolAttributeNotConform.attributeName == "tags"
        assert self.toolAttributeNotConform.expectedType == "list"

        assert self.toolAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.toolAttributeNotConform.subEvent == "parentUpdated"

        exported = self.toolAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = ToolAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.toolAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.toolAttributeNotConform)
        self.toolAttributeNotConform._attributeName = 123
        assert self.toolAttributeNotConform.check_attributeName_conformity() == False
        assert self.toolAttributeNotConform.check_attributes_conformity() == False
        assert str(self.toolAttributeNotConform) == "class not conform"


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

        for setTarget in (self.toolAttributeNotConform.set_target_from_tool, self.toolAttributeNotConform.set_target_from_instance):
            self.toolAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolAttributeNotConform.targetId == 55
            assert self.toolAttributeNotConform.targetClassUuid == sourceTool.uuid
            assert self.toolAttributeNotConform.targetClassName == "CustomTool"
            assert self.toolAttributeNotConform.targetClassId == 12
            assert self.toolAttributeNotConform.targetClassCode == 0x120
            assert self.toolAttributeNotConform.targetToolId == 77
            assert self.toolAttributeNotConform.targetToolType == "customTool"
            assert self.toolAttributeNotConform.targetToolName == "custom scanner"
            assert self.toolAttributeNotConform.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolAttributeNotConform.targetId == 55
            assert self.toolAttributeNotConform.targetToolId == 77

        self.toolAttributeNotConform.lock()
        assert self.toolAttributeNotConform.set_target_from_tool(sourceTool) == False
        assert self.toolAttributeNotConform.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolAttributeNotConform.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolAttributeNotConform.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolAttributeNotConform.targetToolId == 88
        assert self.toolAttributeNotConform.targetToolType == "updatedTool"
        assert self.toolAttributeNotConform.targetToolName == "updated name"
        assert self.toolAttributeNotConform.targetToolVersion == "2.0.4"
        assert self.toolAttributeNotConform.targetId == 43
        assert self.toolAttributeNotConform.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolAttributeNotConform(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolAttributeNotConform(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolAttributeNotConform(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolAttributeNotConform(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolAttributeNotConform, attrName, new=badValue):
                assert self.toolAttributeNotConform.check_attributes_conformity() == False
                assert self.toolAttributeNotConform.to_dict() == {}
                assert str(self.toolAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.toolAttributeNotConform.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolAttributeNotConform)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.toolAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.toolAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.toolAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.toolAttributeNotConform.check_attributes_conformity() == False
                assert self.toolAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.toolAttributeNotConform.to_dict()
        checksum = self.toolAttributeNotConform.checksum

        assert self.toolAttributeNotConform.update(False) == False
        assert self.toolAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.toolAttributeNotConform.from_dict(False) == False

        with patch.object(ClassAttributeNotConform, 'from_dict', return_value=False):
            assert self.toolAttributeNotConform.from_dict(data) == False

        with patch.object(ClassAttributeNotConform, 'to_dict', return_value=False):
            assert self.toolAttributeNotConform.to_dict() == {}

        assert self.toolAttributeNotConform.checksum == checksum

        self.toolAttributeNotConform.lock()
        checksum = self.toolAttributeNotConform.checksum
        assert self.toolAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.toolAttributeNotConform.from_dict(data) == False
        assert self.toolAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            eventType="toolError_identity",
            event="tool attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolAttributeNotConform_identity",
            description="instance of tool attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool attribute not conform error_identity",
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
                ToolAttributeNotConform.__init_from_dict__(instance.to_dict()),
                ToolAttributeNotConform.__init_from_json__(instance.to_json()),
                ToolAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
