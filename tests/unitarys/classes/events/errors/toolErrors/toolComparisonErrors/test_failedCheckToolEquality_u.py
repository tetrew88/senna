"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.failedCheckToolEquality import *

class Test_failedCheckToolEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckToolEquality

            attribute:
                failedCheckToolEquality: class to test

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
        self.failedCheckToolEquality = FailedCheckToolEquality(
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
            event="failed check tool equality",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckToolEquality",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckToolEquality",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckToolEqualityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckToolEquality, FailedCheckToolEquality)
        assert isinstance(self.failedCheckToolEquality, ToolComparisonError)
        assert isinstance(self.failedCheckToolEquality, ClassComparisonError)
        assert isinstance(self.failedCheckToolEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckToolEquality, ClassError)
        assert isinstance(self.failedCheckToolEquality, ToolError)
        assert isinstance(self.failedCheckToolEquality, ToolEvent)
        assert isinstance(self.failedCheckToolEquality, ClassEvent)
        assert isinstance(self.failedCheckToolEquality, Error)
        assert isinstance(self.failedCheckToolEquality, Event)
        assert isinstance(self.failedCheckToolEquality, MainClass)
        assert isinstance(self.failedCheckToolEquality, Exception)

        assert self.failedCheckToolEquality.id == 1
        assert self.failedCheckToolEquality.comparedId == 99
        assert self.failedCheckToolEquality.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckToolEquality.targetId == 42
        assert self.failedCheckToolEquality.eventType == "toolComparisonError"
        assert self.failedCheckToolEquality.event == "failed check tool equality"
        assert self.failedCheckToolEquality.eventCode == 500
        assert self.failedCheckToolEquality.classType == "FailedCheckToolEquality"
        assert self.failedCheckToolEquality.className == "FailedCheckToolEquality"
        assert self.failedCheckToolEquality.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckToolEquality(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolComparisonError"
        assert defaultErr.event == "failed check tool equality"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckToolEquality"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckToolEquality):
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
            FailedCheckToolEquality(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckToolEquality(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckToolEquality(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckToolEquality.to_dict()
        createdError = FailedCheckToolEquality.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckToolEquality)
        assert isinstance(createdError, ToolComparisonError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckToolEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckToolEquality.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckToolEquality.to_json()
        createdError = FailedCheckToolEquality.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckToolEquality)
        assert isinstance(createdError, ToolComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckToolEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckToolEquality.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckToolEquality.to_bytes()
        createdError = FailedCheckToolEquality.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckToolEquality)
        assert isinstance(createdError, ToolComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "toolComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckToolEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckToolEquality.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckToolEquality.set_target_from_tool, self.failedCheckToolEquality.set_target_from_instance):
            self.failedCheckToolEquality.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.failedCheckToolEquality.targetId == 55
            assert self.failedCheckToolEquality.targetClassUuid == sourceTool.uuid
            assert self.failedCheckToolEquality.targetClassName == "CustomTool"
            assert self.failedCheckToolEquality.targetClassId == 12
            assert self.failedCheckToolEquality.targetClassCode == 0x120
            assert self.failedCheckToolEquality.targetToolId == 77
            assert self.failedCheckToolEquality.targetToolType == "customTool"
            assert self.failedCheckToolEquality.targetToolName == "custom scanner"
            assert self.failedCheckToolEquality.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.failedCheckToolEquality.targetId == 55
            assert self.failedCheckToolEquality.targetToolId == 77

        self.failedCheckToolEquality.lock()
        assert self.failedCheckToolEquality.set_target_from_tool(sourceTool) == False
        assert self.failedCheckToolEquality.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.failedCheckToolEquality.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FailedCheckToolEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.failedCheckToolEquality.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCheckToolEquality.targetToolId == 88
        assert self.failedCheckToolEquality.targetToolType == "updatedTool"
        assert self.failedCheckToolEquality.targetToolName == "updated name"
        assert self.failedCheckToolEquality.targetToolVersion == "2.0.4"
        assert self.failedCheckToolEquality.targetId == 43
        assert self.failedCheckToolEquality.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckToolEquality(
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
            event="failed check tool equality_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckToolEquality_identity",
            description="instance of failed check tool equality error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckToolEquality_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check tool equality error_identity",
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
                FailedCheckToolEquality.__init_from_dict__(instance.to_dict()),
                FailedCheckToolEquality.__init_from_json__(instance.to_json()),
                FailedCheckToolEquality.__init_from_bytes__(instance.to_bytes())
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
