"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessDenied import *

class Test_processorAccessDenied_u(unittest.TestCase):
    """
        testing class of the ProcessorAccessDenied

            attribute:
                processorAccessDenied: class to test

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

    def build_processorAccessDenied(self, readOnly: bool = False):
        return ProcessorAccessDenied(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="processorAccessDenied",
            event="processor access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAccessDenied",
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
            self.processorAccessDenied = self.build_processorAccessDenied()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorAccessDenied, ProcessorAccessDenied)
        assert isinstance(self.processorAccessDenied, ProcessorAccessError)
        assert isinstance(self.processorAccessDenied, ProcessorError)
        assert isinstance(self.processorAccessDenied, ProcessorEvent)
        assert isinstance(self.processorAccessDenied, SystemComponentAccessDenied)
        assert isinstance(self.processorAccessDenied, SystemComponentAccessError)
        assert isinstance(self.processorAccessDenied, SystemComponentError)
        assert isinstance(self.processorAccessDenied, SystemComponentEvent)
        assert isinstance(self.processorAccessDenied, ClassAccessError)
        assert isinstance(self.processorAccessDenied, ClassAccessEvent)
        assert isinstance(self.processorAccessDenied, ClassError)
        assert isinstance(self.processorAccessDenied, ClassEvent)
        assert isinstance(self.processorAccessDenied, Error)
        assert isinstance(self.processorAccessDenied, Event)
        assert isinstance(self.processorAccessDenied, MainClass)
        assert isinstance(self.processorAccessDenied, Exception)

        assert self.processorAccessDenied.id == 1
        assert self.processorAccessDenied.accessorName == "test user"
        assert self.processorAccessDenied.accessType == "read"
        assert self.processorAccessDenied.targetProcessorCurrentFrequency == 3600.0
        assert self.processorAccessDenied.targetProcessorUsagePercentage == 12.5
        assert self.processorAccessDenied.targetComponentName == "test component"
        assert self.processorAccessDenied.targetComponentType == "graphicCard"
        assert self.processorAccessDenied.targetSystemId == 7
        assert self.processorAccessDenied.targetId == 42
        assert self.processorAccessDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.processorAccessDenied.targetClassName == "TestTarget"
        assert self.processorAccessDenied.targetClassId == 10
        assert self.processorAccessDenied.targetClassCode == 256
        assert self.processorAccessDenied.eventType == "processorAccessDenied"
        assert self.processorAccessDenied.event == "processor access denied"
        assert self.processorAccessDenied.classType == "ProcessorAccessDenied"
        assert self.processorAccessDenied.className == "ProcessorAccessDenied"
        assert self.processorAccessDenied.isConform == True

    def test_creation(self):
        defaultProcessorAccessDenied = ProcessorAccessDenied()
        assert defaultProcessorAccessDenied.id == 0
        assert defaultProcessorAccessDenied.readOnly == True
        assert defaultProcessorAccessDenied.accessorName == ""
        assert defaultProcessorAccessDenied.accessType == "read"
        assert defaultProcessorAccessDenied.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorAccessDenied.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorAccessDenied.targetComponentName == ""
        assert defaultProcessorAccessDenied.targetComponentType == ""
        assert defaultProcessorAccessDenied.targetSystemId == 0
        assert defaultProcessorAccessDenied.targetId == 0
        assert defaultProcessorAccessDenied.targetClassUuid == ""
        assert defaultProcessorAccessDenied.targetClassName == ""
        assert defaultProcessorAccessDenied.targetClassId == 0
        assert defaultProcessorAccessDenied.targetClassCode == 0
        assert defaultProcessorAccessDenied.eventType == "processorAccessError"
        assert defaultProcessorAccessDenied.event == "processor access denied"
        assert defaultProcessorAccessDenied.eventCode == 403
        assert defaultProcessorAccessDenied.eventLevel == 3
        assert defaultProcessorAccessDenied.classType == "ProcessorAccessDenied"
        assert defaultProcessorAccessDenied.className == "ProcessorAccessDenied"
        assert defaultProcessorAccessDenied.isConform == True

        with self.assertRaises(ProcessorAccessDenied):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ProcessorAccessError):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ProcessorError):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise defaultProcessorAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise defaultProcessorAccessDenied
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ClassAccessError):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ClassError):
            raise defaultProcessorAccessDenied
        with self.assertRaises(ClassEvent):
            raise defaultProcessorAccessDenied
        with self.assertRaises(Error):
            raise defaultProcessorAccessDenied
        with self.assertRaises(Event):
            raise defaultProcessorAccessDenied

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                ProcessorAccessDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorAccessDenied.to_dict()
        createdProcessorAccessDenied = ProcessorAccessDenied.__init_from_dict__(validDict)
        assert isinstance(createdProcessorAccessDenied, ProcessorAccessDenied)
        assert createdProcessorAccessDenied == self.processorAccessDenied
        assert createdProcessorAccessDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorAccessDenied = ProcessorAccessDenied.__init_from_json__(self.processorAccessDenied.to_json())
        assert isinstance(createdProcessorAccessDenied, ProcessorAccessDenied)
        assert createdProcessorAccessDenied == self.processorAccessDenied

        with self.assertRaises(TypeError):
            ProcessorAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorAccessDenied = ProcessorAccessDenied.__init_from_bytes__(self.processorAccessDenied.to_bytes())
        assert isinstance(createdProcessorAccessDenied, ProcessorAccessDenied)
        assert createdProcessorAccessDenied == self.processorAccessDenied

        with self.assertRaises(TypeError):
            ProcessorAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.processorAccessDenied, attributeName, newValue)
            assert getattr(self.processorAccessDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorAccessDenied, attributeName, badValue)
            assert getattr(self.processorAccessDenied, attributeName) == newValue

            self.processorAccessDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorAccessDenied, attributeName, newValue)
            self.processorAccessDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorAccessDenied.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.processorAccessDenied, attributeName)
            setattr(self.processorAccessDenied, f"_{attributeName}", badValue)
            assert getattr(self.processorAccessDenied, f"check_{attributeName}_conformity")() == False
            assert self.processorAccessDenied.check_attributes_conformity() == False
            assert self.processorAccessDenied.isConform == False
            assert str(self.processorAccessDenied) == NOT_CONFORM_TEXT

            setattr(self.processorAccessDenied, f"_{attributeName}", value)
            assert getattr(self.processorAccessDenied, f"check_{attributeName}_conformity")() == True
            assert self.processorAccessDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorAccessDenied.set_target_from_instance(source) == True
        assert self.processorAccessDenied.targetId == 55
        assert self.processorAccessDenied.targetClassUuid == source.uuid
        assert self.processorAccessDenied.targetClassName == source.className
        assert self.processorAccessDenied.targetClassId == 12
        assert self.processorAccessDenied.targetClassCode == 0x120
        assert self.processorAccessDenied.targetComponentName == source.componentName
        assert self.processorAccessDenied.targetComponentType == source.componentType
        assert self.processorAccessDenied.targetSystemId == source.systemId
        assert self.processorAccessDenied.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessDenied.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAccessDenied.set_target_from_instance(badSource) == False
        assert self.processorAccessDenied.targetId == 55

        source._componentName = 123
        assert self.processorAccessDenied.set_target_from_instance(source) == False

        self.processorAccessDenied.lock()
        assert self.processorAccessDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorAccessDenied.set_target_from_component(source) == True
        assert self.processorAccessDenied.targetId == 55
        assert self.processorAccessDenied.targetClassUuid == source.uuid
        assert self.processorAccessDenied.targetClassName == source.className
        assert self.processorAccessDenied.targetClassId == 12
        assert self.processorAccessDenied.targetClassCode == 0x120
        assert self.processorAccessDenied.targetComponentName == source.componentName
        assert self.processorAccessDenied.targetComponentType == source.componentType
        assert self.processorAccessDenied.targetSystemId == source.systemId
        assert self.processorAccessDenied.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessDenied.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAccessDenied.set_target_from_component(badSource) == False
        assert self.processorAccessDenied.targetId == 55

        source._componentName = 123
        assert self.processorAccessDenied.set_target_from_component(source) == False

        self.processorAccessDenied.lock()
        assert self.processorAccessDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorAccessDenied.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.processorAccessDenied.accessorName == "new user"
        assert self.processorAccessDenied.accessType == "write"
        assert self.processorAccessDenied.targetProcessorCurrentFrequency == 4200.5
        assert self.processorAccessDenied.targetProcessorUsagePercentage == 95.5
        assert self.processorAccessDenied.targetComponentName == "new component"
        assert self.processorAccessDenied.targetComponentType == "soundCard"
        assert self.processorAccessDenied.targetSystemId == 8
        assert self.processorAccessDenied.targetId == 43
        assert self.processorAccessDenied.targetClassUuid == "new-target-uuid"
        assert self.processorAccessDenied.targetClassName == "NewTarget"
        assert self.processorAccessDenied.targetClassId == 11
        assert self.processorAccessDenied.targetClassCode == 257
        assert self.processorAccessDenied.description == "updated"

        assert self.processorAccessDenied.update({"unknownKey": 1}) == False
        assert self.processorAccessDenied.update("not_a_dict") == False
        assert self.processorAccessDenied.update({"readOnly": True}) == True
        assert self.processorAccessDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorAccessDenied.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.processorAccessDenied.checksum
        assert "checksum" not in self.processorAccessDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorAccessDenied(readOnly=False)
        assert target.from_dict(self.processorAccessDenied.to_dict()) == True
        assert target == self.processorAccessDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorAccessDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorAccessDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorAccessDenied)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.processorAccessDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorAccessDenied.uuid == "restored-uuid"
        assert self.processorAccessDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorAccessDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorAccessDenied.checksum
        assert self.processorAccessDenied.restore_identity({}) == False
        assert self.processorAccessDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorAccessDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorAccessDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorAccessDenied.clone()
            assert clone.uuid != self.processorAccessDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorAccessDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorAccessDenied = self.build_processorAccessDenied(readOnly=True)
        assert lockedProcessorAccessDenied.unlock() == True
        assert lockedProcessorAccessDenied.instanceVersion == 2
        assert lockedProcessorAccessDenied.unlock() == False
        assert lockedProcessorAccessDenied.instanceVersion == 2
