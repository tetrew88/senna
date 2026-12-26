"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.folderToolErrors.folderToolError import *

class Test_folderToolError_u(unittest.TestCase):
    """
        testing class of the FolderToolError

            attribute:
                folderToolError: class to test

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
        self.folderToolError = FolderToolError(
            id=1,
            folderPath="data/reports",
            folderAction="list",
            targetToolId=100,
            targetToolType="folderTool",
            targetToolName="folder manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderToolError",
            event="folder tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderToolError, FolderToolError)
        assert isinstance(self.folderToolError, FolderToolEvent)
        assert isinstance(self.folderToolError, ToolError)
        assert isinstance(self.folderToolError, ToolEvent)
        assert isinstance(self.folderToolError, ClassError)
        assert isinstance(self.folderToolError, ClassEvent)
        assert isinstance(self.folderToolError, Error)
        assert isinstance(self.folderToolError, Event)
        assert isinstance(self.folderToolError, MainClass)
        assert isinstance(self.folderToolError, Exception)

        assert self.folderToolError.id == 1
        assert self.folderToolError.folderPath == "data/reports"
        assert self.folderToolError.folderAction == "list"
        assert self.folderToolError.targetId == 42
        assert self.folderToolError.eventType == "folderToolError"
        assert self.folderToolError.event == "folder tool error"
        assert self.folderToolError.eventCode == 500
        assert self.folderToolError.classType == "FolderToolError"
        assert self.folderToolError.className == "FolderToolError"
        assert self.folderToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.folderPath == ""
        assert defaultErr.folderAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderToolError"
        assert defaultErr.event == "folder tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "FolderToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderToolError):
            raise defaultErr
        with self.assertRaises(FolderToolEvent):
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
            FolderToolError(folderPath=123)
        with self.assertRaises(TypeError):
            FolderToolError(folderAction=123)
        with self.assertRaises(TypeError):
            FolderToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderToolError.to_dict()
        createdError = FolderToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderToolError)
        assert isinstance(createdError, FolderToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.folderPath == "data/reports"
        assert createdError.folderAction == "list"
        assert createdError.eventType == "folderToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderToolError.__init_from_dict__({"folderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderToolError.to_json()
        createdError = FolderToolError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderToolError)
        assert isinstance(createdError, FolderToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.folderPath == "data/reports"
        assert createdError.eventType == "folderToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderToolError.__init_from_json__(json.dumps({"folderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderToolError.to_bytes()
        createdError = FolderToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderToolError)
        assert isinstance(createdError, FolderToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.folderPath == "data/reports"
        assert createdError.eventType == "folderToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderToolError.__init_from_bytes__(json.dumps({"folderPath": "data/reports"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = FolderTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.folderToolError.set_target_from_tool, self.folderToolError.set_target_from_instance):
            self.folderToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.folderToolError.targetId == 55
            assert self.folderToolError.targetClassUuid == sourceTool.uuid
            assert self.folderToolError.targetClassName == "CustomTool"
            assert self.folderToolError.targetClassId == 12
            assert self.folderToolError.targetClassCode == 0x120
            assert self.folderToolError.targetToolId == 77
            assert self.folderToolError.targetToolType == "customTool"
            assert self.folderToolError.targetToolName == "custom scanner"
            assert self.folderToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.folderToolError.targetId == 55
            assert self.folderToolError.targetToolId == 77

        self.folderToolError.lock()
        assert self.folderToolError.set_target_from_tool(sourceTool) == False
        assert self.folderToolError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.folderToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "folderTool"
        assert data["targetToolName"] == "folder manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FolderToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "folderTool"
        assert rebuilt.targetToolName == "folder manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.folderToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderToolError.targetToolId == 88
        assert self.folderToolError.targetToolType == "updatedTool"
        assert self.folderToolError.targetToolName == "updated name"
        assert self.folderToolError.targetToolVersion == "2.0.4"
        assert self.folderToolError.targetId == 43
        assert self.folderToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderToolError(
            folderPath="_identity",
            folderAction="_identity",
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
            eventType="folderToolError_identity",
            event="folder tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderToolError_identity",
            description="instance of folder tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tool error_identity",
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
                FolderToolError.__init_from_dict__(instance.to_dict()),
                FolderToolError.__init_from_json__(instance.to_json()),
                FolderToolError.__init_from_bytes__(instance.to_bytes())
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
