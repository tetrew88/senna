"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedCheckToolConformity import *

class Test_failedCheckToolConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckToolConformity

            attribute:
                failedCheckToolConformity: class to test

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
        self.failedCheckToolConformity = FailedCheckToolConformity(
            id=1,
            stateName="isConform",
            oldState="False",
            newState="True",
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
            event="failed check tool conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckToolConformity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckToolConformity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckToolConformityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckToolConformity, FailedCheckToolConformity)
        assert isinstance(self.failedCheckToolConformity, ToolStateError)
        assert isinstance(self.failedCheckToolConformity, ClassStateError)
        assert isinstance(self.failedCheckToolConformity, ClassStateEvent)
        assert isinstance(self.failedCheckToolConformity, ClassError)
        assert isinstance(self.failedCheckToolConformity, ToolError)
        assert isinstance(self.failedCheckToolConformity, ToolEvent)
        assert isinstance(self.failedCheckToolConformity, ClassEvent)
        assert isinstance(self.failedCheckToolConformity, Error)
        assert isinstance(self.failedCheckToolConformity, Event)
        assert isinstance(self.failedCheckToolConformity, MainClass)
        assert isinstance(self.failedCheckToolConformity, Exception)

        assert self.failedCheckToolConformity.id == 1
        assert self.failedCheckToolConformity.stateName == "isConform"
        assert self.failedCheckToolConformity.oldState == "False"
        assert self.failedCheckToolConformity.newState == "True"
        assert self.failedCheckToolConformity.targetId == 42
        assert self.failedCheckToolConformity.eventType == "toolStateError"
        assert self.failedCheckToolConformity.event == "failed check tool conformity"
        assert self.failedCheckToolConformity.eventCode == 500
        assert self.failedCheckToolConformity.classType == "FailedCheckToolConformity"
        assert self.failedCheckToolConformity.className == "FailedCheckToolConformity"
        assert self.failedCheckToolConformity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckToolConformity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isConform"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStateError"
        assert defaultErr.event == "failed check tool conformity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckToolConformity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckToolConformity):
            raise defaultErr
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
            FailedCheckToolConformity(stateName=123)
        with self.assertRaises(TypeError):
            FailedCheckToolConformity(oldState=123)
        with self.assertRaises(TypeError):
            FailedCheckToolConformity(newState=123)
        with self.assertRaises(TypeError):
            FailedCheckToolConformity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckToolConformity.to_dict()
        createdError = FailedCheckToolConformity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckToolConformity)
        assert isinstance(createdError, ToolStateError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isConform"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckToolConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckToolConformity.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckToolConformity.to_json()
        createdError = FailedCheckToolConformity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckToolConformity)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckToolConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckToolConformity.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckToolConformity.to_bytes()
        createdError = FailedCheckToolConformity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckToolConformity)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckToolConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckToolConformity.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckToolConformity.set_target_from_tool, self.failedCheckToolConformity.set_target_from_instance):
            self.failedCheckToolConformity.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.failedCheckToolConformity.targetId == 55
            assert self.failedCheckToolConformity.targetClassUuid == sourceTool.uuid
            assert self.failedCheckToolConformity.targetClassName == "CustomTool"
            assert self.failedCheckToolConformity.targetClassId == 12
            assert self.failedCheckToolConformity.targetClassCode == 0x120
            assert self.failedCheckToolConformity.targetToolId == 77
            assert self.failedCheckToolConformity.targetToolType == "customTool"
            assert self.failedCheckToolConformity.targetToolName == "custom scanner"
            assert self.failedCheckToolConformity.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.failedCheckToolConformity.targetId == 55
            assert self.failedCheckToolConformity.targetToolId == 77

        self.failedCheckToolConformity.lock()
        assert self.failedCheckToolConformity.set_target_from_tool(sourceTool) == False
        assert self.failedCheckToolConformity.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.failedCheckToolConformity.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FailedCheckToolConformity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.failedCheckToolConformity.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCheckToolConformity.targetToolId == 88
        assert self.failedCheckToolConformity.targetToolType == "updatedTool"
        assert self.failedCheckToolConformity.targetToolName == "updated name"
        assert self.failedCheckToolConformity.targetToolVersion == "2.0.4"
        assert self.failedCheckToolConformity.targetId == 43
        assert self.failedCheckToolConformity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckToolConformity(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="failed check tool conformity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckToolConformity_identity",
            description="instance of failed check tool conformity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckToolConformity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check tool conformity error_identity",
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
                FailedCheckToolConformity.__init_from_dict__(instance.to_dict()),
                FailedCheckToolConformity.__init_from_json__(instance.to_json()),
                FailedCheckToolConformity.__init_from_bytes__(instance.to_bytes())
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
