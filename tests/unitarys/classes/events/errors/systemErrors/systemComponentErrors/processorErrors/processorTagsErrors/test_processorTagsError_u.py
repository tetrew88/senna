"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.processorTagsError import *

class Test_processorTagsError_u(unittest.TestCase):
    """
        testing class of the ProcessorTagsError

            attribute:
                processorTagsError: class to test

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

    def build_processorTagsError(self, readOnly: bool = False):
        return ProcessorTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="processorTagsError",
            event="processor tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagsError",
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
            self.processorTagsError = self.build_processorTagsError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTagsError, ProcessorTagsError)
        assert isinstance(self.processorTagsError, ProcessorError)
        assert isinstance(self.processorTagsError, ProcessorEvent)
        assert isinstance(self.processorTagsError, SystemComponentTagsError)
        assert isinstance(self.processorTagsError, SystemComponentError)
        assert isinstance(self.processorTagsError, SystemComponentEvent)
        assert isinstance(self.processorTagsError, ClassTagsError)
        assert isinstance(self.processorTagsError, ClassTagsEvent)
        assert isinstance(self.processorTagsError, ClassError)
        assert isinstance(self.processorTagsError, ClassEvent)
        assert isinstance(self.processorTagsError, Error)
        assert isinstance(self.processorTagsError, Event)
        assert isinstance(self.processorTagsError, MainClass)
        assert isinstance(self.processorTagsError, Exception)

        assert self.processorTagsError.id == 1
        assert self.processorTagsError.tagAction == "added"
        assert self.processorTagsError.targetTag == "office"
        assert self.processorTagsError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTagsError.targetProcessorUsagePercentage == 12.5
        assert self.processorTagsError.targetComponentName == "test component"
        assert self.processorTagsError.targetComponentType == "graphicCard"
        assert self.processorTagsError.targetSystemId == 7
        assert self.processorTagsError.targetId == 42
        assert self.processorTagsError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTagsError.targetClassName == "TestTarget"
        assert self.processorTagsError.targetClassId == 10
        assert self.processorTagsError.targetClassCode == 256
        assert self.processorTagsError.eventType == "processorTagsError"
        assert self.processorTagsError.event == "processor tags error"
        assert self.processorTagsError.classType == "ProcessorTagsError"
        assert self.processorTagsError.className == "ProcessorTagsError"
        assert self.processorTagsError.isConform == True

    def test_creation(self):
        defaultProcessorTagsError = ProcessorTagsError()
        assert defaultProcessorTagsError.id == 0
        assert defaultProcessorTagsError.readOnly == True
        assert defaultProcessorTagsError.tagAction == ""
        assert defaultProcessorTagsError.targetTag == ""
        assert defaultProcessorTagsError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTagsError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTagsError.targetComponentName == ""
        assert defaultProcessorTagsError.targetComponentType == ""
        assert defaultProcessorTagsError.targetSystemId == 0
        assert defaultProcessorTagsError.targetId == 0
        assert defaultProcessorTagsError.targetClassUuid == ""
        assert defaultProcessorTagsError.targetClassName == ""
        assert defaultProcessorTagsError.targetClassId == 0
        assert defaultProcessorTagsError.targetClassCode == 0
        assert defaultProcessorTagsError.eventType == "processorTagsError"
        assert defaultProcessorTagsError.event == "processor tags error"
        assert defaultProcessorTagsError.eventCode == 500
        assert defaultProcessorTagsError.eventLevel == 2
        assert defaultProcessorTagsError.classType == "ProcessorTagsError"
        assert defaultProcessorTagsError.className == "ProcessorTagsError"
        assert defaultProcessorTagsError.isConform == True

        with self.assertRaises(ProcessorTagsError):
            raise defaultProcessorTagsError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorTagsError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise defaultProcessorTagsError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorTagsError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTagsError
        with self.assertRaises(ClassTagsError):
            raise defaultProcessorTagsError
        with self.assertRaises(ClassTagsEvent):
            raise defaultProcessorTagsError
        with self.assertRaises(ClassError):
            raise defaultProcessorTagsError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTagsError
        with self.assertRaises(Error):
            raise defaultProcessorTagsError
        with self.assertRaises(Event):
            raise defaultProcessorTagsError

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                ProcessorTagsError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTagsError.to_dict()
        createdProcessorTagsError = ProcessorTagsError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTagsError, ProcessorTagsError)
        assert createdProcessorTagsError == self.processorTagsError
        assert createdProcessorTagsError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTagsError = ProcessorTagsError.__init_from_json__(self.processorTagsError.to_json())
        assert isinstance(createdProcessorTagsError, ProcessorTagsError)
        assert createdProcessorTagsError == self.processorTagsError

        with self.assertRaises(TypeError):
            ProcessorTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTagsError = ProcessorTagsError.__init_from_bytes__(self.processorTagsError.to_bytes())
        assert isinstance(createdProcessorTagsError, ProcessorTagsError)
        assert createdProcessorTagsError == self.processorTagsError

        with self.assertRaises(TypeError):
            ProcessorTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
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
            setattr(self.processorTagsError, attributeName, newValue)
            assert getattr(self.processorTagsError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTagsError, attributeName, badValue)
            assert getattr(self.processorTagsError, attributeName) == newValue

            self.processorTagsError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTagsError, attributeName, newValue)
            self.processorTagsError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTagsError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
            value = getattr(self.processorTagsError, attributeName)
            setattr(self.processorTagsError, f"_{attributeName}", badValue)
            assert getattr(self.processorTagsError, f"check_{attributeName}_conformity")() == False
            assert self.processorTagsError.check_attributes_conformity() == False
            assert self.processorTagsError.isConform == False
            assert str(self.processorTagsError) == NOT_CONFORM_TEXT

            setattr(self.processorTagsError, f"_{attributeName}", value)
            assert getattr(self.processorTagsError, f"check_{attributeName}_conformity")() == True
            assert self.processorTagsError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorTagsError.set_target_from_instance(source) == True
        assert self.processorTagsError.targetId == 55
        assert self.processorTagsError.targetClassUuid == source.uuid
        assert self.processorTagsError.targetClassName == source.className
        assert self.processorTagsError.targetClassId == 12
        assert self.processorTagsError.targetClassCode == 0x120
        assert self.processorTagsError.targetComponentName == source.componentName
        assert self.processorTagsError.targetComponentType == source.componentType
        assert self.processorTagsError.targetSystemId == source.systemId
        assert self.processorTagsError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagsError.set_target_from_instance(badSource) == False
        assert self.processorTagsError.targetId == 55

        source._componentName = 123
        assert self.processorTagsError.set_target_from_instance(source) == False

        self.processorTagsError.lock()
        assert self.processorTagsError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorTagsError.set_target_from_component(source) == True
        assert self.processorTagsError.targetId == 55
        assert self.processorTagsError.targetClassUuid == source.uuid
        assert self.processorTagsError.targetClassName == source.className
        assert self.processorTagsError.targetClassId == 12
        assert self.processorTagsError.targetClassCode == 0x120
        assert self.processorTagsError.targetComponentName == source.componentName
        assert self.processorTagsError.targetComponentType == source.componentType
        assert self.processorTagsError.targetSystemId == source.systemId
        assert self.processorTagsError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagsError.set_target_from_component(badSource) == False
        assert self.processorTagsError.targetId == 55

        source._componentName = 123
        assert self.processorTagsError.set_target_from_component(source) == False

        self.processorTagsError.lock()
        assert self.processorTagsError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTagsError.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.processorTagsError.tagAction == "removed"
        assert self.processorTagsError.targetTag == "home"
        assert self.processorTagsError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTagsError.targetProcessorUsagePercentage == 95.5
        assert self.processorTagsError.targetComponentName == "new component"
        assert self.processorTagsError.targetComponentType == "soundCard"
        assert self.processorTagsError.targetSystemId == 8
        assert self.processorTagsError.targetId == 43
        assert self.processorTagsError.targetClassUuid == "new-target-uuid"
        assert self.processorTagsError.targetClassName == "NewTarget"
        assert self.processorTagsError.targetClassId == 11
        assert self.processorTagsError.targetClassCode == 257
        assert self.processorTagsError.description == "updated"

        assert self.processorTagsError.update({"unknownKey": 1}) == False
        assert self.processorTagsError.update("not_a_dict") == False
        assert self.processorTagsError.update({"readOnly": True}) == True
        assert self.processorTagsError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTagsError.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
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
        assert data["checksum"] == self.processorTagsError.checksum
        assert "checksum" not in self.processorTagsError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTagsError(readOnly=False)
        assert target.from_dict(self.processorTagsError.to_dict()) == True
        assert target == self.processorTagsError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTagsError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTagsError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTagsError)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.processorTagsError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTagsError.uuid == "restored-uuid"
        assert self.processorTagsError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTagsError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTagsError.checksum
        assert self.processorTagsError.restore_identity({}) == False
        assert self.processorTagsError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTagsError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTagsError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTagsError.clone()
            assert clone.uuid != self.processorTagsError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTagsError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTagsError = self.build_processorTagsError(readOnly=True)
        assert lockedProcessorTagsError.unlock() == True
        assert lockedProcessorTagsError.instanceVersion == 2
        assert lockedProcessorTagsError.unlock() == False
        assert lockedProcessorTagsError.instanceVersion == 2
