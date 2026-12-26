"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.toolMetadataError import *

class Test_toolMetadataError_u(unittest.TestCase):
    """
        testing class of the ToolMetadataError

            attribute:
                toolMetadataError: class to test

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
        self.toolMetadataError = ToolMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="toolMetadataError",
            event="tool metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolMetadataError, ToolMetadataError)
        assert isinstance(self.toolMetadataError, ClassMetadataError)
        assert isinstance(self.toolMetadataError, ClassMetadataEvent)
        assert isinstance(self.toolMetadataError, ClassError)
        assert isinstance(self.toolMetadataError, ToolError)
        assert isinstance(self.toolMetadataError, ToolEvent)
        assert isinstance(self.toolMetadataError, ClassEvent)
        assert isinstance(self.toolMetadataError, Error)
        assert isinstance(self.toolMetadataError, Event)
        assert isinstance(self.toolMetadataError, MainClass)
        assert isinstance(self.toolMetadataError, Exception)

        assert self.toolMetadataError.id == 1
        assert self.toolMetadataError.metadataField == "description"
        assert self.toolMetadataError.modifiedKeys == ["description"]
        assert self.toolMetadataError.targetId == 42
        assert self.toolMetadataError.eventType == "toolMetadataError"
        assert self.toolMetadataError.event == "tool metadata error"
        assert self.toolMetadataError.eventCode == 500
        assert self.toolMetadataError.classType == "ToolMetadataError"
        assert self.toolMetadataError.className == "ToolMetadataError"
        assert self.toolMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolMetadataError"
        assert defaultErr.event == "tool metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            ToolMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            ToolMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ToolMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolMetadataError.to_dict()
        createdError = ToolMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "toolMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolMetadataError.to_json()
        createdError = ToolMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolMetadataError)
        assert isinstance(createdError, ToolError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "toolMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolMetadataError.to_bytes()
        createdError = ToolMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolMetadataError)
        assert isinstance(createdError, ToolError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "toolMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolMetadataError.set_target_from_tool, self.toolMetadataError.set_target_from_instance):
            self.toolMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolMetadataError.targetId == 55
            assert self.toolMetadataError.targetClassUuid == sourceTool.uuid
            assert self.toolMetadataError.targetClassName == "CustomTool"
            assert self.toolMetadataError.targetClassId == 12
            assert self.toolMetadataError.targetClassCode == 0x120
            assert self.toolMetadataError.targetToolId == 77
            assert self.toolMetadataError.targetToolType == "customTool"
            assert self.toolMetadataError.targetToolName == "custom scanner"
            assert self.toolMetadataError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolMetadataError.targetId == 55
            assert self.toolMetadataError.targetToolId == 77

        self.toolMetadataError.lock()
        assert self.toolMetadataError.set_target_from_tool(sourceTool) == False
        assert self.toolMetadataError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolMetadataError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolMetadataError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolMetadataError.targetToolId == 88
        assert self.toolMetadataError.targetToolType == "updatedTool"
        assert self.toolMetadataError.targetToolName == "updated name"
        assert self.toolMetadataError.targetToolVersion == "2.0.4"
        assert self.toolMetadataError.targetId == 43
        assert self.toolMetadataError.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolMetadataError(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolMetadataError(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolMetadataError(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolMetadataError(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolMetadataError, attrName, new=badValue):
                assert self.toolMetadataError.check_attributes_conformity() == False
                assert self.toolMetadataError.to_dict() == {}
                assert str(self.toolMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.toolMetadataError.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolMetadataError)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolMetadataError.to_dict()
        checksum = self.toolMetadataError.checksum

        assert self.toolMetadataError.update(False) == False
        assert self.toolMetadataError.update({"unknownOnly": 123}) == False
        assert self.toolMetadataError.from_dict(False) == False
        assert self.toolMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassMetadataError, 'from_dict', return_value=False):
            assert self.toolMetadataError.from_dict(data) == False

        with patch.object(ClassMetadataError, 'to_dict', return_value=False):
            assert self.toolMetadataError.to_dict() == {}

        assert self.toolMetadataError.checksum == checksum

        self.toolMetadataError.lock()
        checksum = self.toolMetadataError.checksum
        assert self.toolMetadataError.update({"targetToolId": 999}) == False
        assert self.toolMetadataError.from_dict(data) == False
        assert self.toolMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolMetadataError(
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
            eventType="toolMetadataError_identity",
            event="tool metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolMetadataError_identity",
            description="instance of tool metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool metadata error of the core_identity",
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
                ToolMetadataError.__init_from_dict__(instance.to_dict()),
                ToolMetadataError.__init_from_json__(instance.to_json()),
                ToolMetadataError.__init_from_bytes__(instance.to_bytes())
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
