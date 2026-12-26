"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorModificationDenied import *

class Test_processorModificationDenied_u(unittest.TestCase):
    """
        testing class of the ProcessorModificationDenied

            attribute:
                processorModificationDenied: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorModificationDenied(self, readOnly: bool = False):
        return ProcessorModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorModificationDenied",
            event="processor modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.processorModificationDenied = self.build_processorModificationDenied()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorModificationDenied, ProcessorModificationDenied)
        assert isinstance(self.processorModificationDenied, ProcessorStateEvent)
        assert isinstance(self.processorModificationDenied, ProcessorEvent)
        assert isinstance(self.processorModificationDenied, SystemComponentModificationDenied)
        assert isinstance(self.processorModificationDenied, SystemComponentStateEvent)
        assert isinstance(self.processorModificationDenied, SystemComponentEvent)
        assert isinstance(self.processorModificationDenied, ClassStateEvent)
        assert isinstance(self.processorModificationDenied, ClassEvent)
        assert isinstance(self.processorModificationDenied, Event)
        assert isinstance(self.processorModificationDenied, MainClass)
        assert isinstance(self.processorModificationDenied, Exception)

        assert self.processorModificationDenied.id == 1
        assert self.processorModificationDenied.stateName == "readOnly"
        assert self.processorModificationDenied.oldState == "False"
        assert self.processorModificationDenied.newState == "True"
        assert self.processorModificationDenied.targetProcessorCurrentFrequency == 3600.0
        assert self.processorModificationDenied.targetProcessorUsagePercentage == 12.5
        assert self.processorModificationDenied.targetComponentName == "test component"
        assert self.processorModificationDenied.targetComponentType == "graphicCard"
        assert self.processorModificationDenied.targetSystemId == 7
        assert self.processorModificationDenied.targetId == 42
        assert self.processorModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.processorModificationDenied.targetClassName == "TestTarget"
        assert self.processorModificationDenied.targetClassId == 10
        assert self.processorModificationDenied.targetClassCode == 256
        assert self.processorModificationDenied.eventType == "processorModificationDenied"
        assert self.processorModificationDenied.event == "processor modification denied"
        assert self.processorModificationDenied.classType == "ProcessorModificationDenied"
        assert self.processorModificationDenied.className == "ProcessorModificationDenied"
        assert self.processorModificationDenied.isConform == True

    def test_creation(self):
        defaultProcessorModificationDenied = ProcessorModificationDenied()
        assert defaultProcessorModificationDenied.id == 0
        assert defaultProcessorModificationDenied.readOnly == True
        assert defaultProcessorModificationDenied.stateName == "readOnly"
        assert defaultProcessorModificationDenied.oldState == "True"
        assert defaultProcessorModificationDenied.newState == "True"
        assert defaultProcessorModificationDenied.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorModificationDenied.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorModificationDenied.targetComponentName == ""
        assert defaultProcessorModificationDenied.targetComponentType == ""
        assert defaultProcessorModificationDenied.targetSystemId == 0
        assert defaultProcessorModificationDenied.targetId == 0
        assert defaultProcessorModificationDenied.targetClassUuid == ""
        assert defaultProcessorModificationDenied.targetClassName == ""
        assert defaultProcessorModificationDenied.targetClassId == 0
        assert defaultProcessorModificationDenied.targetClassCode == 0
        assert defaultProcessorModificationDenied.eventType == "processorStateEvent"
        assert defaultProcessorModificationDenied.event == "processor modification denied"
        assert defaultProcessorModificationDenied.eventCode == 0
        assert defaultProcessorModificationDenied.eventLevel == 2
        assert defaultProcessorModificationDenied.classType == "ProcessorModificationDenied"
        assert defaultProcessorModificationDenied.className == "ProcessorModificationDenied"
        assert defaultProcessorModificationDenied.isConform == True

        with self.assertRaises(ProcessorModificationDenied):
            raise defaultProcessorModificationDenied
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorModificationDenied
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorModificationDenied
        with self.assertRaises(SystemComponentModificationDenied):
            raise defaultProcessorModificationDenied
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorModificationDenied
        with self.assertRaises(ClassEvent):
            raise defaultProcessorModificationDenied
        with self.assertRaises(Event):
            raise defaultProcessorModificationDenied

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                ProcessorModificationDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorModificationDenied.to_dict()
        createdProcessorModificationDenied = ProcessorModificationDenied.__init_from_dict__(validDict)
        assert isinstance(createdProcessorModificationDenied, ProcessorModificationDenied)
        assert createdProcessorModificationDenied == self.processorModificationDenied
        assert createdProcessorModificationDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorModificationDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorModificationDenied = ProcessorModificationDenied.__init_from_json__(self.processorModificationDenied.to_json())
        assert isinstance(createdProcessorModificationDenied, ProcessorModificationDenied)
        assert createdProcessorModificationDenied == self.processorModificationDenied

        with self.assertRaises(TypeError):
            ProcessorModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorModificationDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorModificationDenied = ProcessorModificationDenied.__init_from_bytes__(self.processorModificationDenied.to_bytes())
        assert isinstance(createdProcessorModificationDenied, ProcessorModificationDenied)
        assert createdProcessorModificationDenied == self.processorModificationDenied

        with self.assertRaises(TypeError):
            ProcessorModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorModificationDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetProcessorCurrentFrequency", 4200.5, "bad_float"),
            ("targetProcessorUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.processorModificationDenied, attributeName, newValue)
            assert getattr(self.processorModificationDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorModificationDenied, attributeName, badValue)
            assert getattr(self.processorModificationDenied, attributeName) == newValue

            self.processorModificationDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorModificationDenied, attributeName, newValue)
            self.processorModificationDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorModificationDenied.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.processorModificationDenied, attributeName)
            setattr(self.processorModificationDenied, f"_{attributeName}", badValue)
            assert getattr(self.processorModificationDenied, f"check_{attributeName}_conformity")() == False
            assert self.processorModificationDenied.check_attributes_conformity() == False
            assert self.processorModificationDenied.isConform == False
            assert str(self.processorModificationDenied) == NOT_CONFORM_TEXT

            setattr(self.processorModificationDenied, f"_{attributeName}", value)
            assert getattr(self.processorModificationDenied, f"check_{attributeName}_conformity")() == True
            assert self.processorModificationDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorModificationDenied.set_target_from_instance(source) == True
        assert self.processorModificationDenied.targetId == 55
        assert self.processorModificationDenied.targetClassUuid == source.uuid
        assert self.processorModificationDenied.targetClassName == source.className
        assert self.processorModificationDenied.targetClassId == 12
        assert self.processorModificationDenied.targetClassCode == 0x120
        assert self.processorModificationDenied.targetComponentName == source.componentName
        assert self.processorModificationDenied.targetComponentType == source.componentType
        assert self.processorModificationDenied.targetSystemId == source.systemId
        assert self.processorModificationDenied.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorModificationDenied.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorModificationDenied.set_target_from_instance(badSource) == False
        assert self.processorModificationDenied.targetId == 55

        source._componentName = 123
        assert self.processorModificationDenied.set_target_from_instance(source) == False

        self.processorModificationDenied.lock()
        assert self.processorModificationDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorModificationDenied.set_target_from_component(source) == True
        assert self.processorModificationDenied.targetId == 55
        assert self.processorModificationDenied.targetClassUuid == source.uuid
        assert self.processorModificationDenied.targetClassName == source.className
        assert self.processorModificationDenied.targetClassId == 12
        assert self.processorModificationDenied.targetClassCode == 0x120
        assert self.processorModificationDenied.targetComponentName == source.componentName
        assert self.processorModificationDenied.targetComponentType == source.componentType
        assert self.processorModificationDenied.targetSystemId == source.systemId
        assert self.processorModificationDenied.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorModificationDenied.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorModificationDenied.set_target_from_component(badSource) == False
        assert self.processorModificationDenied.targetId == 55

        source._componentName = 123
        assert self.processorModificationDenied.set_target_from_component(source) == False

        self.processorModificationDenied.lock()
        assert self.processorModificationDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorModificationDenied.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetProcessorCurrentFrequency": 4200.5,
            "targetProcessorUsagePercentage": 95.5,
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.processorModificationDenied.stateName == "isActive"
        assert self.processorModificationDenied.oldState == "old"
        assert self.processorModificationDenied.newState == "new"
        assert self.processorModificationDenied.targetProcessorCurrentFrequency == 4200.5
        assert self.processorModificationDenied.targetProcessorUsagePercentage == 95.5
        assert self.processorModificationDenied.targetComponentName == "new component"
        assert self.processorModificationDenied.targetComponentType == "soundCard"
        assert self.processorModificationDenied.targetSystemId == 8
        assert self.processorModificationDenied.targetId == 43
        assert self.processorModificationDenied.targetClassUuid == "new-target-uuid"
        assert self.processorModificationDenied.targetClassName == "NewTarget"
        assert self.processorModificationDenied.targetClassId == 11
        assert self.processorModificationDenied.targetClassCode == 257
        assert self.processorModificationDenied.description == "updated"

        assert self.processorModificationDenied.update({"unknownKey": 1}) == False
        assert self.processorModificationDenied.update("not_a_dict") == False
        assert self.processorModificationDenied.update({"readOnly": True}) == True
        assert self.processorModificationDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorModificationDenied.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetProcessorCurrentFrequency"] == 3600.0
        assert data["targetProcessorUsagePercentage"] == 12.5
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.processorModificationDenied.checksum
        assert "checksum" not in self.processorModificationDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorModificationDenied(readOnly=False)
        assert target.from_dict(self.processorModificationDenied.to_dict()) == True
        assert target == self.processorModificationDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorModificationDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorModificationDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorModificationDenied)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetProcessorCurrentFrequency: 3600.0" in text
        assert "targetProcessorUsagePercentage: 12.5" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.processorModificationDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorModificationDenied.uuid == "restored-uuid"
        assert self.processorModificationDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorModificationDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorModificationDenied.checksum
        assert self.processorModificationDenied.restore_identity({}) == False
        assert self.processorModificationDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorModificationDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorModificationDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorModificationDenied.clone()
            assert clone.uuid != self.processorModificationDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorModificationDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorModificationDenied = self.build_processorModificationDenied(readOnly=True)
        assert lockedProcessorModificationDenied.unlock() == True
        assert lockedProcessorModificationDenied.instanceVersion == 2
        assert lockedProcessorModificationDenied.unlock() == False
        assert lockedProcessorModificationDenied.instanceVersion == 2
