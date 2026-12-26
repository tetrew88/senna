"""extra import"""
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolStateError import *

class Test_toolStateError_u(unittest.TestCase):
    """
        testing class of the ToolStateError

            attribute:
                toolStateError: class to test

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
        self.toolStateError = ToolStateError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="toolStateError",
            event="tool state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ToolStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolStateError, ToolStateError)
        assert isinstance(self.toolStateError, ClassStateError)
        assert isinstance(self.toolStateError, ClassStateEvent)
        assert isinstance(self.toolStateError, ClassError)
        assert isinstance(self.toolStateError, ToolError)
        assert isinstance(self.toolStateError, ToolEvent)
        assert isinstance(self.toolStateError, ClassEvent)
        assert isinstance(self.toolStateError, Error)
        assert isinstance(self.toolStateError, Event)
        assert isinstance(self.toolStateError, MainClass)
        assert isinstance(self.toolStateError, Exception)

        assert self.toolStateError.id == 1
        assert self.toolStateError.stateName == "readOnly"
        assert self.toolStateError.oldState == "True"
        assert self.toolStateError.newState == "False"
        assert self.toolStateError.targetId == 42
        assert self.toolStateError.eventType == "toolStateError"
        assert self.toolStateError.event == "tool state error"
        assert self.toolStateError.classType == "ToolStateError"
        assert self.toolStateError.className == "ToolStateError"
        assert self.toolStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStateError"
        assert defaultErr.event == "tool state error"
        assert defaultErr.classType == "ToolStateError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            ToolStateError(stateName=123)
        with self.assertRaises(TypeError):
            ToolStateError(oldState=123)
        with self.assertRaises(TypeError):
            ToolStateError(newState=123)
        with self.assertRaises(TypeError):
            ToolStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolStateError.to_dict()
        createdError = ToolStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolStateError.to_json()
        createdError = ToolStateError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolStateError)
        assert isinstance(createdError, ToolError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolStateError.to_bytes()
        createdError = ToolStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolStateError)
        assert isinstance(createdError, ToolError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolStateError.set_target_from_tool, self.toolStateError.set_target_from_instance):
            self.toolStateError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolStateError.targetId == 55
            assert self.toolStateError.targetClassUuid == sourceTool.uuid
            assert self.toolStateError.targetClassName == "CustomTool"
            assert self.toolStateError.targetClassId == 12
            assert self.toolStateError.targetClassCode == 0x120
            assert self.toolStateError.targetToolId == 77
            assert self.toolStateError.targetToolType == "customTool"
            assert self.toolStateError.targetToolName == "custom scanner"
            assert self.toolStateError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolStateError.targetId == 55
            assert self.toolStateError.targetToolId == 77

        self.toolStateError.lock()
        assert self.toolStateError.set_target_from_tool(sourceTool) == False
        assert self.toolStateError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolStateError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolStateError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolStateError.targetToolId == 88
        assert self.toolStateError.targetToolType == "updatedTool"
        assert self.toolStateError.targetToolName == "updated name"
        assert self.toolStateError.targetToolVersion == "2.0.4"
        assert self.toolStateError.targetId == 43
        assert self.toolStateError.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolStateError(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolStateError(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolStateError(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolStateError(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolStateError, attrName, new=badValue):
                assert self.toolStateError.check_attributes_conformity() == False
                assert self.toolStateError.to_dict() == {}
                assert str(self.toolStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.toolStateError.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolStateError)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolStateError.to_dict()
        checksum = self.toolStateError.checksum

        assert self.toolStateError.update(False) == False
        assert self.toolStateError.update({"unknownOnly": 123}) == False
        assert self.toolStateError.from_dict(False) == False
        assert self.toolStateError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassStateError, 'from_dict', return_value=False):
            assert self.toolStateError.from_dict(data) == False

        with patch.object(ClassStateError, 'to_dict', return_value=False):
            assert self.toolStateError.to_dict() == {}

        assert self.toolStateError.checksum == checksum

        self.toolStateError.lock()
        checksum = self.toolStateError.checksum
        assert self.toolStateError.update({"targetToolId": 999}) == False
        assert self.toolStateError.from_dict(data) == False
        assert self.toolStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="toolStateError_identity",
            event="tool state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolStateError_identity",
            description="instance of tool state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool state error of the core_identity",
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
                ToolStateError.__init_from_dict__(instance.to_dict()),
                ToolStateError.__init_from_json__(instance.to_json()),
                ToolStateError.__init_from_bytes__(instance.to_bytes())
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
