"""extra import"""
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolNotConform import *

class Test_toolNotConform_u(unittest.TestCase):
    """
        testing class of the ToolNotConform

            attribute:
                toolNotConform: class to test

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
        self.toolNotConform = ToolNotConform(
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
            eventType="toolError",
            event="tool not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ToolNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolNotConform, ToolNotConform)
        assert isinstance(self.toolNotConform, ClassNotConform)
        assert isinstance(self.toolNotConform, ToolError)
        assert isinstance(self.toolNotConform, ToolEvent)
        assert isinstance(self.toolNotConform, ClassError)
        assert isinstance(self.toolNotConform, ClassEvent)
        assert isinstance(self.toolNotConform, Error)
        assert isinstance(self.toolNotConform, Event)
        assert isinstance(self.toolNotConform, MainClass)
        assert isinstance(self.toolNotConform, Exception)

        assert self.toolNotConform.id == 1
        assert self.toolNotConform.targetId == 42
        assert self.toolNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.toolNotConform.eventType == "toolError"
        assert self.toolNotConform.event == "tool not conform"
        assert self.toolNotConform.eventCode == 422
        assert self.toolNotConform.classType == "ToolNotConform"
        assert self.toolNotConform.className == "ToolNotConform"
        assert self.toolNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolError"
        assert defaultErr.event == "tool not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "ToolNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(ToolEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ToolNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ToolNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolNotConform.to_dict()
        createdError = ToolNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "toolError"
        assert createdError.event == "tool not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolNotConform.to_json()
        createdError = ToolNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, ToolNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ToolError)
        assert createdError.eventType == "toolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolNotConform.to_bytes()
        createdError = ToolNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ToolError)
        assert createdError.eventType == "toolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolNotConform.set_target_from_tool, self.toolNotConform.set_target_from_instance):
            self.toolNotConform.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolNotConform.targetId == 55
            assert self.toolNotConform.targetClassUuid == sourceTool.uuid
            assert self.toolNotConform.targetClassName == "CustomTool"
            assert self.toolNotConform.targetClassId == 12
            assert self.toolNotConform.targetClassCode == 0x120
            assert self.toolNotConform.targetToolId == 77
            assert self.toolNotConform.targetToolType == "customTool"
            assert self.toolNotConform.targetToolName == "custom scanner"
            assert self.toolNotConform.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolNotConform.targetId == 55
            assert self.toolNotConform.targetToolId == 77

        self.toolNotConform.lock()
        assert self.toolNotConform.set_target_from_tool(sourceTool) == False
        assert self.toolNotConform.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolNotConform.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolNotConform.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolNotConform.targetToolId == 88
        assert self.toolNotConform.targetToolType == "updatedTool"
        assert self.toolNotConform.targetToolName == "updated name"
        assert self.toolNotConform.targetToolVersion == "2.0.4"
        assert self.toolNotConform.targetId == 43
        assert self.toolNotConform.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolNotConform(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolNotConform(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolNotConform(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolNotConform(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolNotConform, attrName, new=badValue):
                assert self.toolNotConform.check_attributes_conformity() == False
                assert self.toolNotConform.to_dict() == {}
                assert str(self.toolNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.toolNotConform.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolNotConform)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    def test_target_tool_refusals(self):
        data = self.toolNotConform.to_dict()
        checksum = self.toolNotConform.checksum

        assert self.toolNotConform.update(False) == False
        assert self.toolNotConform.update({"unknownOnly": 123}) == False
        assert self.toolNotConform.from_dict(False) == False
        assert self.toolNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(ClassNotConform, 'from_dict', return_value=False):
            assert self.toolNotConform.from_dict(data) == False

        with patch.object(ClassNotConform, 'to_dict', return_value=False):
            assert self.toolNotConform.to_dict() == {}

        assert self.toolNotConform.checksum == checksum

        self.toolNotConform.lock()
        checksum = self.toolNotConform.checksum
        assert self.toolNotConform.update({"targetToolId": 999}) == False
        assert self.toolNotConform.from_dict(data) == False
        assert self.toolNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolNotConform(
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
            event="tool not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="ToolNotConform_identity",
            description="instance of tool not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool not conform error_identity",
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
                ToolNotConform.__init_from_dict__(instance.to_dict()),
                ToolNotConform.__init_from_json__(instance.to_json()),
                ToolNotConform.__init_from_bytes__(instance.to_bytes())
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
