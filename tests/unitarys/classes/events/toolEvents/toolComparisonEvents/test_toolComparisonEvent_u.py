"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolComparisonEvent import *

class Test_toolComparisonEvent_u(unittest.TestCase):
    """
        testing class of the ToolComparisonEvent

            attribute:
                toolComparisonEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    comparedId
                    comparedClassUuid
                    comparedClassName
                    comparedClassId
                    comparedClassCode

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_comparedId_conformity
                        check_comparedClassUuid_conformity
                        check_comparedClassName_conformity
                        check_comparedClassId_conformity
                        check_comparedClassCode_conformity
                        check_attributes_conformity

                    set methods:
                        set_compared_from_instance

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolComparisonEvent = ToolComparisonEvent(
            id=1,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedTool",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="toolComparisonEvent",
            event="tool comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolComparisonEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolComparisonEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolComparisonEvent, ToolComparisonEvent)
        assert isinstance(self.toolComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.toolComparisonEvent, ToolEvent)
        assert isinstance(self.toolComparisonEvent, ClassEvent)
        assert isinstance(self.toolComparisonEvent, Event)
        assert isinstance(self.toolComparisonEvent, MainClass)
        assert isinstance(self.toolComparisonEvent, Exception)

        assert self.toolComparisonEvent.id == 1
        assert self.toolComparisonEvent.comparedId == 99
        assert self.toolComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.toolComparisonEvent.comparedClassName == "TestComparedTool"
        assert self.toolComparisonEvent.comparedClassId == 11
        assert self.toolComparisonEvent.comparedClassCode == 0x101
        assert self.toolComparisonEvent.targetToolId == 100
        assert self.toolComparisonEvent.targetToolType == "systemTool"
        assert self.toolComparisonEvent.targetToolName == "system scanner"
        assert self.toolComparisonEvent.targetToolVersion == "2.0.1"
        assert self.toolComparisonEvent.targetId == 42
        assert self.toolComparisonEvent.eventType == "toolComparisonEvent"
        assert self.toolComparisonEvent.classType == "ToolComparisonEvent"
        assert self.toolComparisonEvent.className == "ToolComparisonEvent"
        assert self.toolComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "toolComparisonEvent"
        assert defaultEvent.event == "tool comparison event"
        assert defaultEvent.classType == "ToolComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ToolComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            ToolComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            ToolComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            ToolComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolComparisonEvent.to_dict()
        createdEvent = ToolComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolComparisonEvent.to_json()
        createdEvent = ToolComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolComparisonEvent)
        assert createdEvent.comparedId == self.toolComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.toolComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolComparisonEvent.to_bytes()
        createdEvent = ToolComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolComparisonEvent)
        assert createdEvent.comparedId == self.toolComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.toolComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.toolComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.toolComparisonEvent.comparedId = 150
        assert self.toolComparisonEvent.comparedId == 150

        self.toolComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolComparisonEvent.comparedId = 200
        self.toolComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.toolComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.toolComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.toolComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.toolComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolComparisonEvent.comparedClassUuid = "blocked"
        self.toolComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.toolComparisonEvent.comparedClassName == "TestComparedTool"

    def test_comparedClassName_setter(self):
        self.toolComparisonEvent.comparedClassName = "NewComparedTool"
        assert self.toolComparisonEvent.comparedClassName == "NewComparedTool"

        self.toolComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolComparisonEvent.comparedClassName = "blocked"
        self.toolComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.toolComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.toolComparisonEvent.comparedClassId = 22
        assert self.toolComparisonEvent.comparedClassId == 22

        self.toolComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolComparisonEvent.comparedClassId = 33
        self.toolComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.toolComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.toolComparisonEvent.comparedClassCode = 0x202
        assert self.toolComparisonEvent.comparedClassCode == 0x202

        self.toolComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolComparisonEvent.comparedClassCode = 0x303
        self.toolComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.toolComparisonEvent.check_comparedId_conformity() == True
        assert self.toolComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.toolComparisonEvent.check_comparedClassName_conformity() == True
        assert self.toolComparisonEvent.check_comparedClassId_conformity() == True
        assert self.toolComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.toolComparisonEvent, "_comparedId", new="bad"):
            assert self.toolComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.toolComparisonEvent, "_comparedClassUuid", new=123):
            assert self.toolComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.toolComparisonEvent, "_comparedClassName", new=123):
            assert self.toolComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.toolComparisonEvent, "_comparedClassId", new="bad"):
            assert self.toolComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.toolComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.toolComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.toolComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.toolComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = Tool(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.toolComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.toolComparisonEvent.comparedId == 202
        assert self.toolComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.toolComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.toolComparisonEvent.comparedClassId == 15
        assert self.toolComparisonEvent.comparedClassCode == 0x150

        assert self.toolComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.toolComparisonEvent._readOnly = True
        assert self.toolComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.toolComparisonEvent._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "comparedId": 303,
            "comparedClassUuid": "updated-compared-uuid",
            "comparedClassName": "UpdatedComparedTool",
            "comparedClassId": 25,
            "comparedClassCode": 0x250,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolComparisonEvent.update(updateData) == True
        assert self.toolComparisonEvent.id == 99
        assert self.toolComparisonEvent.comparedId == 303
        assert self.toolComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.toolComparisonEvent.comparedClassName == "UpdatedComparedTool"
        assert self.toolComparisonEvent.comparedClassId == 25
        assert self.toolComparisonEvent.comparedClassCode == 0x250
        assert self.toolComparisonEvent.targetId == 88

        assert self.toolComparisonEvent.update(False) == False
        assert self.toolComparisonEvent.update({"unknownOnly": 123}) == False

        self.toolComparisonEvent._readOnly = True
        assert self.toolComparisonEvent.update(updateData) == False
        self.toolComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedTool"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.toolComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolComparisonEvent, 'check_conformity', return_value=False):
            assert self.toolComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedTool"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.toolComparisonEvent.from_dict(data) == True
        assert self.toolComparisonEvent.comparedId == 404
        assert self.toolComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.toolComparisonEvent.comparedClassName == "FromDictComparedTool"
        assert self.toolComparisonEvent.comparedClassId == 44
        assert self.toolComparisonEvent.comparedClassCode == 0x440

        assert self.toolComparisonEvent.from_dict(False) == False
        assert self.toolComparisonEvent.from_dict({"bad": "dict"}) == False

        self.toolComparisonEvent._readOnly = True
        assert self.toolComparisonEvent.from_dict(data) == False
        self.toolComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedTool" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.toolComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.toolComparisonEvent) == "class not conform"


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

        for setTarget in (self.toolComparisonEvent.set_target_from_tool, self.toolComparisonEvent.set_target_from_instance):
            self.toolComparisonEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolComparisonEvent.targetId == 55
            assert self.toolComparisonEvent.targetClassUuid == sourceTool.uuid
            assert self.toolComparisonEvent.targetClassName == "CustomTool"
            assert self.toolComparisonEvent.targetClassId == 12
            assert self.toolComparisonEvent.targetClassCode == 0x120
            assert self.toolComparisonEvent.targetToolId == 77
            assert self.toolComparisonEvent.targetToolType == "customTool"
            assert self.toolComparisonEvent.targetToolName == "custom scanner"
            assert self.toolComparisonEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolComparisonEvent.targetId == 55
            assert self.toolComparisonEvent.targetToolId == 77

        self.toolComparisonEvent.lock()
        assert self.toolComparisonEvent.set_target_from_tool(sourceTool) == False
        assert self.toolComparisonEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolComparisonEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolComparisonEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolComparisonEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolComparisonEvent.targetToolId == 88
        assert self.toolComparisonEvent.targetToolType == "updatedTool"
        assert self.toolComparisonEvent.targetToolName == "updated name"
        assert self.toolComparisonEvent.targetToolVersion == "2.0.4"
        assert self.toolComparisonEvent.targetId == 43
        assert self.toolComparisonEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolComparisonEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolComparisonEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolComparisonEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolComparisonEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolComparisonEvent, attrName, new=badValue):
                assert self.toolComparisonEvent.check_attributes_conformity() == False
                assert self.toolComparisonEvent.to_dict() == {}
                assert str(self.toolComparisonEvent) == "class not conform"

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolComparisonEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolComparisonEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolComparisonEvent(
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
            eventType="toolComparisonEvent_identity",
            event="tool comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolComparisonEvent_identity",
            description="instance of tool comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool comparison event_identity",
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
                ToolComparisonEvent.__init_from_dict__(instance.to_dict()),
                ToolComparisonEvent.__init_from_json__(instance.to_json()),
                ToolComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
