"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.incompatibleToolComparison import *

class Test_incompatibleToolComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleToolComparison

            attribute:
                incompatibleToolComparison: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.incompatibleToolComparison = IncompatibleToolComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetTool",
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
            event="incompatible tool comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleToolComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleToolComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["incompatibleToolComparisonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.incompatibleToolComparison, IncompatibleToolComparison)
        assert isinstance(self.incompatibleToolComparison, ToolComparisonError)
        assert isinstance(self.incompatibleToolComparison, ClassComparisonError)
        assert isinstance(self.incompatibleToolComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleToolComparison, ClassError)
        assert isinstance(self.incompatibleToolComparison, ToolError)
        assert isinstance(self.incompatibleToolComparison, ToolEvent)
        assert isinstance(self.incompatibleToolComparison, ClassEvent)
        assert isinstance(self.incompatibleToolComparison, Error)
        assert isinstance(self.incompatibleToolComparison, Event)
        assert isinstance(self.incompatibleToolComparison, MainClass)
        assert isinstance(self.incompatibleToolComparison, Exception)

        assert self.incompatibleToolComparison.id == 1
        assert self.incompatibleToolComparison.comparedId == 99
        assert self.incompatibleToolComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleToolComparison.targetId == 42
        assert self.incompatibleToolComparison.eventType == "toolComparisonError"
        assert self.incompatibleToolComparison.event == "incompatible tool comparison"
        assert self.incompatibleToolComparison.eventCode == 422
        assert self.incompatibleToolComparison.classType == "IncompatibleToolComparison"
        assert self.incompatibleToolComparison.className == "IncompatibleToolComparison"
        assert self.incompatibleToolComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleToolComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolComparisonError"
        assert defaultErr.event == "incompatible tool comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleToolComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleToolComparison):
            raise defaultErr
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
            IncompatibleToolComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleToolComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleToolComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleToolComparison.to_dict()
        createdError = IncompatibleToolComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleToolComparison)
        assert isinstance(createdError, ToolComparisonError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleToolComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleToolComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleToolComparison.to_json()
        createdError = IncompatibleToolComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleToolComparison)
        assert isinstance(createdError, ToolComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleToolComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleToolComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleToolComparison.to_bytes()
        createdError = IncompatibleToolComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleToolComparison)
        assert isinstance(createdError, ToolComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleToolComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleToolComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.incompatibleToolComparison.set_target_from_tool, self.incompatibleToolComparison.set_target_from_instance):
            self.incompatibleToolComparison.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.incompatibleToolComparison.targetId == 55
            assert self.incompatibleToolComparison.targetClassUuid == sourceTool.uuid
            assert self.incompatibleToolComparison.targetClassName == "CustomTool"
            assert self.incompatibleToolComparison.targetClassId == 12
            assert self.incompatibleToolComparison.targetClassCode == 0x120
            assert self.incompatibleToolComparison.targetToolId == 77
            assert self.incompatibleToolComparison.targetToolType == "customTool"
            assert self.incompatibleToolComparison.targetToolName == "custom scanner"
            assert self.incompatibleToolComparison.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.incompatibleToolComparison.targetId == 55
            assert self.incompatibleToolComparison.targetToolId == 77

        self.incompatibleToolComparison.lock()
        assert self.incompatibleToolComparison.set_target_from_tool(sourceTool) == False
        assert self.incompatibleToolComparison.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.incompatibleToolComparison.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = IncompatibleToolComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.incompatibleToolComparison.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.incompatibleToolComparison.targetToolId == 88
        assert self.incompatibleToolComparison.targetToolType == "updatedTool"
        assert self.incompatibleToolComparison.targetToolName == "updated name"
        assert self.incompatibleToolComparison.targetToolVersion == "2.0.4"
        assert self.incompatibleToolComparison.targetId == 43
        assert self.incompatibleToolComparison.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleToolComparison(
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
            event="incompatible tool comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleToolComparison_identity",
            description="instance of incompatible tool comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleToolComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible tool comparison error_identity",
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
                IncompatibleToolComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleToolComparison.__init_from_json__(instance.to_json()),
                IncompatibleToolComparison.__init_from_bytes__(instance.to_bytes())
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
