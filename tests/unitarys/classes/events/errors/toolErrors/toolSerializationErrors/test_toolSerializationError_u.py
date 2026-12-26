"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.toolSerializationError import *

class Test_toolSerializationError_u(unittest.TestCase):
    """
        testing class of the ToolSerializationError

            attribute:
                toolSerializationError: class to test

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
        self.toolSerializationError = ToolSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="toolSerializationError",
            event="tool serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolSerializationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolSerializationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolSerializationError, ToolSerializationError)
        assert isinstance(self.toolSerializationError, ClassSerializationError)
        assert isinstance(self.toolSerializationError, ClassSerializationEvent)
        assert isinstance(self.toolSerializationError, ClassError)
        assert isinstance(self.toolSerializationError, ToolError)
        assert isinstance(self.toolSerializationError, ToolEvent)
        assert isinstance(self.toolSerializationError, ClassEvent)
        assert isinstance(self.toolSerializationError, Error)
        assert isinstance(self.toolSerializationError, Event)
        assert isinstance(self.toolSerializationError, MainClass)
        assert isinstance(self.toolSerializationError, Exception)

        assert self.toolSerializationError.id == 1
        assert self.toolSerializationError.serializationFormat == "json"
        assert self.toolSerializationError.targetId == 42
        assert self.toolSerializationError.eventType == "toolSerializationError"
        assert self.toolSerializationError.event == "tool serialization error"
        assert self.toolSerializationError.eventCode == 500
        assert self.toolSerializationError.classType == "ToolSerializationError"
        assert self.toolSerializationError.className == "ToolSerializationError"
        assert self.toolSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolSerializationError"
        assert defaultErr.event == "tool serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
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
            ToolSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            ToolSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolSerializationError.to_dict()
        createdError = ToolSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolSerializationError)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "toolSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolSerializationError.to_json()
        createdError = ToolSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolSerializationError)
        assert isinstance(createdError, ToolError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "toolSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolSerializationError.to_bytes()
        createdError = ToolSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolSerializationError)
        assert isinstance(createdError, ToolError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "toolSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolSerializationError.set_target_from_tool, self.toolSerializationError.set_target_from_instance):
            self.toolSerializationError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolSerializationError.targetId == 55
            assert self.toolSerializationError.targetClassUuid == sourceTool.uuid
            assert self.toolSerializationError.targetClassName == "CustomTool"
            assert self.toolSerializationError.targetClassId == 12
            assert self.toolSerializationError.targetClassCode == 0x120
            assert self.toolSerializationError.targetToolId == 77
            assert self.toolSerializationError.targetToolType == "customTool"
            assert self.toolSerializationError.targetToolName == "custom scanner"
            assert self.toolSerializationError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolSerializationError.targetId == 55
            assert self.toolSerializationError.targetToolId == 77

        self.toolSerializationError.lock()
        assert self.toolSerializationError.set_target_from_tool(sourceTool) == False
        assert self.toolSerializationError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolSerializationError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolSerializationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolSerializationError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolSerializationError.targetToolId == 88
        assert self.toolSerializationError.targetToolType == "updatedTool"
        assert self.toolSerializationError.targetToolName == "updated name"
        assert self.toolSerializationError.targetToolVersion == "2.0.4"
        assert self.toolSerializationError.targetId == 43
        assert self.toolSerializationError.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolSerializationError(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolSerializationError(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolSerializationError(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolSerializationError(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolSerializationError, attrName, new=badValue):
                assert self.toolSerializationError.check_attributes_conformity() == False
                assert self.toolSerializationError.to_dict() == {}
                assert str(self.toolSerializationError) == "class not conform"

        with patch.object(ClassSerializationError, 'check_attributes_conformity', return_value=False):
            assert self.toolSerializationError.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolSerializationError)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolSerializationError.to_dict()
        checksum = self.toolSerializationError.checksum

        assert self.toolSerializationError.update(False) == False
        assert self.toolSerializationError.update({"unknownOnly": 123}) == False
        assert self.toolSerializationError.from_dict(False) == False
        assert self.toolSerializationError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassSerializationError, 'from_dict', return_value=False):
            assert self.toolSerializationError.from_dict(data) == False

        with patch.object(ClassSerializationError, 'to_dict', return_value=False):
            assert self.toolSerializationError.to_dict() == {}

        assert self.toolSerializationError.checksum == checksum

        self.toolSerializationError.lock()
        checksum = self.toolSerializationError.checksum
        assert self.toolSerializationError.update({"targetToolId": 999}) == False
        assert self.toolSerializationError.from_dict(data) == False
        assert self.toolSerializationError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolSerializationError(
            serializationFormat="json_identity",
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
            eventType="toolSerializationError_identity",
            event="tool serialization error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolSerializationError_identity",
            description="instance of tool serialization error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolSerializationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool serialization error of the core_identity",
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
                ToolSerializationError.__init_from_dict__(instance.to_dict()),
                ToolSerializationError.__init_from_json__(instance.to_json()),
                ToolSerializationError.__init_from_bytes__(instance.to_bytes())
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
