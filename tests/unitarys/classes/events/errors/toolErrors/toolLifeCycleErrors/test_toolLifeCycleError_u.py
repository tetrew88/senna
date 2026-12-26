"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolLifeCycleError import *

class Test_toolLifeCycleError_u(unittest.TestCase):
    """
        testing class of the ToolLifeCycleError

            attribute:
                toolLifeCycleError: class to test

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
        self.toolLifeCycleError = ToolLifeCycleError(
            id=1,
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
            eventType="toolLifeCycleError",
            event="tool life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolLifeCycleError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolLifeCycleError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolLifeCycleErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolLifeCycleError, ToolLifeCycleError)
        assert isinstance(self.toolLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.toolLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.toolLifeCycleError, ClassError)
        assert isinstance(self.toolLifeCycleError, ToolError)
        assert isinstance(self.toolLifeCycleError, ToolEvent)
        assert isinstance(self.toolLifeCycleError, ClassEvent)
        assert isinstance(self.toolLifeCycleError, Error)
        assert isinstance(self.toolLifeCycleError, Event)
        assert isinstance(self.toolLifeCycleError, MainClass)
        assert isinstance(self.toolLifeCycleError, Exception)

        assert self.toolLifeCycleError.id == 1
        assert self.toolLifeCycleError.targetId == 42
        assert self.toolLifeCycleError.eventType == "toolLifeCycleError"
        assert self.toolLifeCycleError.event == "tool life cycle error"
        assert self.toolLifeCycleError.eventCode == 500
        assert self.toolLifeCycleError.classType == "ToolLifeCycleError"
        assert self.toolLifeCycleError.className == "ToolLifeCycleError"
        assert self.toolLifeCycleError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolLifeCycleError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolLifeCycleError"
        assert defaultErr.event == "tool life cycle error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolLifeCycleError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            ToolLifeCycleError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolLifeCycleError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolLifeCycleError.to_dict()
        createdError = ToolLifeCycleError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "toolLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolLifeCycleError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolLifeCycleError.to_json()
        createdError = ToolLifeCycleError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolLifeCycleError)
        assert isinstance(createdError, ToolError)
        assert createdError.targetId == 42
        assert createdError.eventType == "toolLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolLifeCycleError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolLifeCycleError.to_bytes()
        createdError = ToolLifeCycleError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolLifeCycleError)
        assert isinstance(createdError, ToolError)
        assert createdError.targetId == 42
        assert createdError.eventType == "toolLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolLifeCycleError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolLifeCycleError.set_target_from_tool, self.toolLifeCycleError.set_target_from_instance):
            self.toolLifeCycleError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolLifeCycleError.targetId == 55
            assert self.toolLifeCycleError.targetClassUuid == sourceTool.uuid
            assert self.toolLifeCycleError.targetClassName == "CustomTool"
            assert self.toolLifeCycleError.targetClassId == 12
            assert self.toolLifeCycleError.targetClassCode == 0x120
            assert self.toolLifeCycleError.targetToolId == 77
            assert self.toolLifeCycleError.targetToolType == "customTool"
            assert self.toolLifeCycleError.targetToolName == "custom scanner"
            assert self.toolLifeCycleError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolLifeCycleError.targetId == 55
            assert self.toolLifeCycleError.targetToolId == 77

        self.toolLifeCycleError.lock()
        assert self.toolLifeCycleError.set_target_from_tool(sourceTool) == False
        assert self.toolLifeCycleError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolLifeCycleError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolLifeCycleError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolLifeCycleError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolLifeCycleError.targetToolId == 88
        assert self.toolLifeCycleError.targetToolType == "updatedTool"
        assert self.toolLifeCycleError.targetToolName == "updated name"
        assert self.toolLifeCycleError.targetToolVersion == "2.0.4"
        assert self.toolLifeCycleError.targetId == 43
        assert self.toolLifeCycleError.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolLifeCycleError(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolLifeCycleError(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolLifeCycleError(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolLifeCycleError(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolLifeCycleError, attrName, new=badValue):
                assert self.toolLifeCycleError.check_attributes_conformity() == False
                assert self.toolLifeCycleError.to_dict() == {}
                assert str(self.toolLifeCycleError) == "class not conform"

        with patch.object(ClassLifeCycleError, 'check_attributes_conformity', return_value=False):
            assert self.toolLifeCycleError.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolLifeCycleError)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolLifeCycleError.to_dict()
        checksum = self.toolLifeCycleError.checksum

        assert self.toolLifeCycleError.update(False) == False
        assert self.toolLifeCycleError.update({"unknownOnly": 123}) == False
        assert self.toolLifeCycleError.from_dict(False) == False
        assert self.toolLifeCycleError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassLifeCycleError, 'from_dict', return_value=False):
            assert self.toolLifeCycleError.from_dict(data) == False

        with patch.object(ClassLifeCycleError, 'to_dict', return_value=False):
            assert self.toolLifeCycleError.to_dict() == {}

        assert self.toolLifeCycleError.checksum == checksum

        self.toolLifeCycleError.lock()
        checksum = self.toolLifeCycleError.checksum
        assert self.toolLifeCycleError.update({"targetToolId": 999}) == False
        assert self.toolLifeCycleError.from_dict(data) == False
        assert self.toolLifeCycleError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolLifeCycleError(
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
            eventType="toolLifeCycleError_identity",
            event="tool life cycle error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolLifeCycleError_identity",
            description="instance of tool life cycle error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolLifeCycleError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool life cycle error of the core_identity",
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
                ToolLifeCycleError.__init_from_dict__(instance.to_dict()),
                ToolLifeCycleError.__init_from_json__(instance.to_json()),
                ToolLifeCycleError.__init_from_bytes__(instance.to_bytes())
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
