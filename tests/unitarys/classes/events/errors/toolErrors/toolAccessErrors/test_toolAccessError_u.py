"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.toolAccessError import *

class Test_toolAccessError_u(unittest.TestCase):
    """
        testing class of the ToolAccessError

            attribute:
                toolAccessError: class to test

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
        self.toolAccessError = ToolAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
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
            eventType="toolAccessError",
            event="tool access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolAccessError, ToolAccessError)
        assert isinstance(self.toolAccessError, ClassAccessError)
        assert isinstance(self.toolAccessError, ClassAccessEvent)
        assert isinstance(self.toolAccessError, ClassError)
        assert isinstance(self.toolAccessError, ToolError)
        assert isinstance(self.toolAccessError, ToolEvent)
        assert isinstance(self.toolAccessError, ClassEvent)
        assert isinstance(self.toolAccessError, Error)
        assert isinstance(self.toolAccessError, Event)
        assert isinstance(self.toolAccessError, MainClass)
        assert isinstance(self.toolAccessError, Exception)

        assert self.toolAccessError.id == 1
        assert self.toolAccessError.accessorName == "testAccessor"
        assert self.toolAccessError.accessType == "inspect"
        assert self.toolAccessError.targetId == 42
        assert self.toolAccessError.eventType == "toolAccessError"
        assert self.toolAccessError.event == "tool access error"
        assert self.toolAccessError.eventCode == 403
        assert self.toolAccessError.classType == "ToolAccessError"
        assert self.toolAccessError.className == "ToolAccessError"
        assert self.toolAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolAccessError"
        assert defaultErr.event == "tool access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolAccessError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            ToolAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            ToolAccessError(accessType=123)
        with self.assertRaises(TypeError):
            ToolAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolAccessError.to_dict()
        createdError = ToolAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolAccessError)
        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "toolAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolAccessError.to_json()
        createdError = ToolAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolAccessError)
        assert isinstance(createdError, ToolError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "toolAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolAccessError.to_bytes()
        createdError = ToolAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolAccessError)
        assert isinstance(createdError, ToolError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "toolAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolAccessError.set_target_from_tool, self.toolAccessError.set_target_from_instance):
            self.toolAccessError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolAccessError.targetId == 55
            assert self.toolAccessError.targetClassUuid == sourceTool.uuid
            assert self.toolAccessError.targetClassName == "CustomTool"
            assert self.toolAccessError.targetClassId == 12
            assert self.toolAccessError.targetClassCode == 0x120
            assert self.toolAccessError.targetToolId == 77
            assert self.toolAccessError.targetToolType == "customTool"
            assert self.toolAccessError.targetToolName == "custom scanner"
            assert self.toolAccessError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolAccessError.targetId == 55
            assert self.toolAccessError.targetToolId == 77

        self.toolAccessError.lock()
        assert self.toolAccessError.set_target_from_tool(sourceTool) == False
        assert self.toolAccessError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolAccessError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolAccessError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolAccessError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolAccessError.targetToolId == 88
        assert self.toolAccessError.targetToolType == "updatedTool"
        assert self.toolAccessError.targetToolName == "updated name"
        assert self.toolAccessError.targetToolVersion == "2.0.4"
        assert self.toolAccessError.targetId == 43
        assert self.toolAccessError.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolAccessError(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolAccessError(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolAccessError(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolAccessError(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolAccessError, attrName, new=badValue):
                assert self.toolAccessError.check_attributes_conformity() == False
                assert self.toolAccessError.to_dict() == {}
                assert str(self.toolAccessError) == "class not conform"

        with patch.object(ClassAccessError, 'check_attributes_conformity', return_value=False):
            assert self.toolAccessError.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolAccessError)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolAccessError.to_dict()
        checksum = self.toolAccessError.checksum

        assert self.toolAccessError.update(False) == False
        assert self.toolAccessError.update({"unknownOnly": 123}) == False
        assert self.toolAccessError.from_dict(False) == False
        assert self.toolAccessError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassAccessError, 'from_dict', return_value=False):
            assert self.toolAccessError.from_dict(data) == False

        with patch.object(ClassAccessError, 'to_dict', return_value=False):
            assert self.toolAccessError.to_dict() == {}

        assert self.toolAccessError.checksum == checksum

        self.toolAccessError.lock()
        checksum = self.toolAccessError.checksum
        assert self.toolAccessError.update({"targetToolId": 999}) == False
        assert self.toolAccessError.from_dict(data) == False
        assert self.toolAccessError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolAccessError(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="toolAccessError_identity",
            event="tool access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolAccessError_identity",
            description="instance of tool access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool access error of the core_identity",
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
                ToolAccessError.__init_from_dict__(instance.to_dict()),
                ToolAccessError.__init_from_json__(instance.to_json()),
                ToolAccessError.__init_from_bytes__(instance.to_bytes())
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
