"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorLoaded import *

class Test_processorLoaded_u(unittest.TestCase):
    """
        testing class of the ProcessorLoaded

            attribute:
                processorLoaded: class to test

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

    def build_processorLoaded(self, readOnly: bool = False):
        return ProcessorLoaded(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="processorLoaded",
            event="processor loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLoaded",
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
            self.processorLoaded = self.build_processorLoaded()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorLoaded, ProcessorLoaded)
        assert isinstance(self.processorLoaded, ProcessorStorageEvent)
        assert isinstance(self.processorLoaded, ProcessorEvent)
        assert isinstance(self.processorLoaded, SystemComponentLoaded)
        assert isinstance(self.processorLoaded, SystemComponentStorageEvent)
        assert isinstance(self.processorLoaded, SystemComponentEvent)
        assert isinstance(self.processorLoaded, ClassStorageEvent)
        assert isinstance(self.processorLoaded, ClassEvent)
        assert isinstance(self.processorLoaded, Event)
        assert isinstance(self.processorLoaded, MainClass)
        assert isinstance(self.processorLoaded, Exception)

        assert self.processorLoaded.id == 1
        assert self.processorLoaded.storageName == "test storage"
        assert self.processorLoaded.storageAction == "saved"
        assert self.processorLoaded.targetProcessorCurrentFrequency == 3600.0
        assert self.processorLoaded.targetProcessorUsagePercentage == 12.5
        assert self.processorLoaded.targetComponentName == "test component"
        assert self.processorLoaded.targetComponentType == "graphicCard"
        assert self.processorLoaded.targetSystemId == 7
        assert self.processorLoaded.targetId == 42
        assert self.processorLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.processorLoaded.targetClassName == "TestTarget"
        assert self.processorLoaded.targetClassId == 10
        assert self.processorLoaded.targetClassCode == 256
        assert self.processorLoaded.eventType == "processorLoaded"
        assert self.processorLoaded.event == "processor loaded"
        assert self.processorLoaded.classType == "ProcessorLoaded"
        assert self.processorLoaded.className == "ProcessorLoaded"
        assert self.processorLoaded.isConform == True

    def test_creation(self):
        defaultProcessorLoaded = ProcessorLoaded()
        assert defaultProcessorLoaded.id == 0
        assert defaultProcessorLoaded.readOnly == True
        assert defaultProcessorLoaded.storageName == ""
        assert defaultProcessorLoaded.storageAction == "load"
        assert defaultProcessorLoaded.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorLoaded.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorLoaded.targetComponentName == ""
        assert defaultProcessorLoaded.targetComponentType == ""
        assert defaultProcessorLoaded.targetSystemId == 0
        assert defaultProcessorLoaded.targetId == 0
        assert defaultProcessorLoaded.targetClassUuid == ""
        assert defaultProcessorLoaded.targetClassName == ""
        assert defaultProcessorLoaded.targetClassId == 0
        assert defaultProcessorLoaded.targetClassCode == 0
        assert defaultProcessorLoaded.eventType == "processorStorageEvent"
        assert defaultProcessorLoaded.event == "processor loaded"
        assert defaultProcessorLoaded.eventCode == 0
        assert defaultProcessorLoaded.eventLevel == 0
        assert defaultProcessorLoaded.classType == "ProcessorLoaded"
        assert defaultProcessorLoaded.className == "ProcessorLoaded"
        assert defaultProcessorLoaded.isConform == True

        with self.assertRaises(ProcessorLoaded):
            raise defaultProcessorLoaded
        with self.assertRaises(ProcessorStorageEvent):
            raise defaultProcessorLoaded
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise defaultProcessorLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultProcessorLoaded
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorLoaded
        with self.assertRaises(ClassStorageEvent):
            raise defaultProcessorLoaded
        with self.assertRaises(ClassEvent):
            raise defaultProcessorLoaded
        with self.assertRaises(Event):
            raise defaultProcessorLoaded

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                ProcessorLoaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorLoaded.to_dict()
        createdProcessorLoaded = ProcessorLoaded.__init_from_dict__(validDict)
        assert isinstance(createdProcessorLoaded, ProcessorLoaded)
        assert createdProcessorLoaded == self.processorLoaded
        assert createdProcessorLoaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorLoaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorLoaded = ProcessorLoaded.__init_from_json__(self.processorLoaded.to_json())
        assert isinstance(createdProcessorLoaded, ProcessorLoaded)
        assert createdProcessorLoaded == self.processorLoaded

        with self.assertRaises(TypeError):
            ProcessorLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorLoaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorLoaded = ProcessorLoaded.__init_from_bytes__(self.processorLoaded.to_bytes())
        assert isinstance(createdProcessorLoaded, ProcessorLoaded)
        assert createdProcessorLoaded == self.processorLoaded

        with self.assertRaises(TypeError):
            ProcessorLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorLoaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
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
            setattr(self.processorLoaded, attributeName, newValue)
            assert getattr(self.processorLoaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorLoaded, attributeName, badValue)
            assert getattr(self.processorLoaded, attributeName) == newValue

            self.processorLoaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorLoaded, attributeName, newValue)
            self.processorLoaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorLoaded.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
            value = getattr(self.processorLoaded, attributeName)
            setattr(self.processorLoaded, f"_{attributeName}", badValue)
            assert getattr(self.processorLoaded, f"check_{attributeName}_conformity")() == False
            assert self.processorLoaded.check_attributes_conformity() == False
            assert self.processorLoaded.isConform == False
            assert str(self.processorLoaded) == NOT_CONFORM_TEXT

            setattr(self.processorLoaded, f"_{attributeName}", value)
            assert getattr(self.processorLoaded, f"check_{attributeName}_conformity")() == True
            assert self.processorLoaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorLoaded.set_target_from_instance(source) == True
        assert self.processorLoaded.targetId == 55
        assert self.processorLoaded.targetClassUuid == source.uuid
        assert self.processorLoaded.targetClassName == source.className
        assert self.processorLoaded.targetClassId == 12
        assert self.processorLoaded.targetClassCode == 0x120
        assert self.processorLoaded.targetComponentName == source.componentName
        assert self.processorLoaded.targetComponentType == source.componentType
        assert self.processorLoaded.targetSystemId == source.systemId
        assert self.processorLoaded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLoaded.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLoaded.set_target_from_instance(badSource) == False
        assert self.processorLoaded.targetId == 55

        source._componentName = 123
        assert self.processorLoaded.set_target_from_instance(source) == False

        self.processorLoaded.lock()
        assert self.processorLoaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorLoaded.set_target_from_component(source) == True
        assert self.processorLoaded.targetId == 55
        assert self.processorLoaded.targetClassUuid == source.uuid
        assert self.processorLoaded.targetClassName == source.className
        assert self.processorLoaded.targetClassId == 12
        assert self.processorLoaded.targetClassCode == 0x120
        assert self.processorLoaded.targetComponentName == source.componentName
        assert self.processorLoaded.targetComponentType == source.componentType
        assert self.processorLoaded.targetSystemId == source.systemId
        assert self.processorLoaded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLoaded.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLoaded.set_target_from_component(badSource) == False
        assert self.processorLoaded.targetId == 55

        source._componentName = 123
        assert self.processorLoaded.set_target_from_component(source) == False

        self.processorLoaded.lock()
        assert self.processorLoaded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorLoaded.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.processorLoaded.storageName == "new storage"
        assert self.processorLoaded.storageAction == "loaded"
        assert self.processorLoaded.targetProcessorCurrentFrequency == 4200.5
        assert self.processorLoaded.targetProcessorUsagePercentage == 95.5
        assert self.processorLoaded.targetComponentName == "new component"
        assert self.processorLoaded.targetComponentType == "soundCard"
        assert self.processorLoaded.targetSystemId == 8
        assert self.processorLoaded.targetId == 43
        assert self.processorLoaded.targetClassUuid == "new-target-uuid"
        assert self.processorLoaded.targetClassName == "NewTarget"
        assert self.processorLoaded.targetClassId == 11
        assert self.processorLoaded.targetClassCode == 257
        assert self.processorLoaded.description == "updated"

        assert self.processorLoaded.update({"unknownKey": 1}) == False
        assert self.processorLoaded.update("not_a_dict") == False
        assert self.processorLoaded.update({"readOnly": True}) == True
        assert self.processorLoaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorLoaded.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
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
        assert data["checksum"] == self.processorLoaded.checksum
        assert "checksum" not in self.processorLoaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorLoaded(readOnly=False)
        assert target.from_dict(self.processorLoaded.to_dict()) == True
        assert target == self.processorLoaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorLoaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorLoaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorLoaded)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.processorLoaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorLoaded.uuid == "restored-uuid"
        assert self.processorLoaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorLoaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorLoaded.checksum
        assert self.processorLoaded.restore_identity({}) == False
        assert self.processorLoaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorLoaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorLoaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorLoaded.clone()
            assert clone.uuid != self.processorLoaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorLoaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorLoaded = self.build_processorLoaded(readOnly=True)
        assert lockedProcessorLoaded.unlock() == True
        assert lockedProcessorLoaded.instanceVersion == 2
        assert lockedProcessorLoaded.unlock() == False
        assert lockedProcessorLoaded.instanceVersion == 2
