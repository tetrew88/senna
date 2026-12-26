"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorRegistered import *

class Test_processorRegistered_u(unittest.TestCase):
    """
        testing class of the ProcessorRegistered

            attribute:
                processorRegistered: class to test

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

    def build_processorRegistered(self, readOnly: bool = False):
        return ProcessorRegistered(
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
            eventType="processorRegistered",
            event="processor registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorRegistered",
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
            self.processorRegistered = self.build_processorRegistered()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorRegistered, ProcessorRegistered)
        assert isinstance(self.processorRegistered, ProcessorStorageEvent)
        assert isinstance(self.processorRegistered, ProcessorEvent)
        assert isinstance(self.processorRegistered, SystemComponentRegistered)
        assert isinstance(self.processorRegistered, SystemComponentStorageEvent)
        assert isinstance(self.processorRegistered, SystemComponentEvent)
        assert isinstance(self.processorRegistered, ClassStorageEvent)
        assert isinstance(self.processorRegistered, ClassEvent)
        assert isinstance(self.processorRegistered, Event)
        assert isinstance(self.processorRegistered, MainClass)
        assert isinstance(self.processorRegistered, Exception)

        assert self.processorRegistered.id == 1
        assert self.processorRegistered.storageName == "test storage"
        assert self.processorRegistered.storageAction == "saved"
        assert self.processorRegistered.targetProcessorCurrentFrequency == 3600.0
        assert self.processorRegistered.targetProcessorUsagePercentage == 12.5
        assert self.processorRegistered.targetComponentName == "test component"
        assert self.processorRegistered.targetComponentType == "graphicCard"
        assert self.processorRegistered.targetSystemId == 7
        assert self.processorRegistered.targetId == 42
        assert self.processorRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.processorRegistered.targetClassName == "TestTarget"
        assert self.processorRegistered.targetClassId == 10
        assert self.processorRegistered.targetClassCode == 256
        assert self.processorRegistered.eventType == "processorRegistered"
        assert self.processorRegistered.event == "processor registered"
        assert self.processorRegistered.classType == "ProcessorRegistered"
        assert self.processorRegistered.className == "ProcessorRegistered"
        assert self.processorRegistered.isConform == True

    def test_creation(self):
        defaultProcessorRegistered = ProcessorRegistered()
        assert defaultProcessorRegistered.id == 0
        assert defaultProcessorRegistered.readOnly == True
        assert defaultProcessorRegistered.storageName == ""
        assert defaultProcessorRegistered.storageAction == "register"
        assert defaultProcessorRegistered.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorRegistered.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorRegistered.targetComponentName == ""
        assert defaultProcessorRegistered.targetComponentType == ""
        assert defaultProcessorRegistered.targetSystemId == 0
        assert defaultProcessorRegistered.targetId == 0
        assert defaultProcessorRegistered.targetClassUuid == ""
        assert defaultProcessorRegistered.targetClassName == ""
        assert defaultProcessorRegistered.targetClassId == 0
        assert defaultProcessorRegistered.targetClassCode == 0
        assert defaultProcessorRegistered.eventType == "processorStorageEvent"
        assert defaultProcessorRegistered.event == "processor registered"
        assert defaultProcessorRegistered.eventCode == 0
        assert defaultProcessorRegistered.eventLevel == 0
        assert defaultProcessorRegistered.classType == "ProcessorRegistered"
        assert defaultProcessorRegistered.className == "ProcessorRegistered"
        assert defaultProcessorRegistered.isConform == True

        with self.assertRaises(ProcessorRegistered):
            raise defaultProcessorRegistered
        with self.assertRaises(ProcessorStorageEvent):
            raise defaultProcessorRegistered
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorRegistered
        with self.assertRaises(SystemComponentRegistered):
            raise defaultProcessorRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultProcessorRegistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorRegistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultProcessorRegistered
        with self.assertRaises(ClassEvent):
            raise defaultProcessorRegistered
        with self.assertRaises(Event):
            raise defaultProcessorRegistered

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
                ProcessorRegistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorRegistered.to_dict()
        createdProcessorRegistered = ProcessorRegistered.__init_from_dict__(validDict)
        assert isinstance(createdProcessorRegistered, ProcessorRegistered)
        assert createdProcessorRegistered == self.processorRegistered
        assert createdProcessorRegistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorRegistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorRegistered = ProcessorRegistered.__init_from_json__(self.processorRegistered.to_json())
        assert isinstance(createdProcessorRegistered, ProcessorRegistered)
        assert createdProcessorRegistered == self.processorRegistered

        with self.assertRaises(TypeError):
            ProcessorRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorRegistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorRegistered = ProcessorRegistered.__init_from_bytes__(self.processorRegistered.to_bytes())
        assert isinstance(createdProcessorRegistered, ProcessorRegistered)
        assert createdProcessorRegistered == self.processorRegistered

        with self.assertRaises(TypeError):
            ProcessorRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorRegistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorRegistered, attributeName, newValue)
            assert getattr(self.processorRegistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorRegistered, attributeName, badValue)
            assert getattr(self.processorRegistered, attributeName) == newValue

            self.processorRegistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorRegistered, attributeName, newValue)
            self.processorRegistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorRegistered.check_attributes_conformity() == True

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
            value = getattr(self.processorRegistered, attributeName)
            setattr(self.processorRegistered, f"_{attributeName}", badValue)
            assert getattr(self.processorRegistered, f"check_{attributeName}_conformity")() == False
            assert self.processorRegistered.check_attributes_conformity() == False
            assert self.processorRegistered.isConform == False
            assert str(self.processorRegistered) == NOT_CONFORM_TEXT

            setattr(self.processorRegistered, f"_{attributeName}", value)
            assert getattr(self.processorRegistered, f"check_{attributeName}_conformity")() == True
            assert self.processorRegistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorRegistered.set_target_from_instance(source) == True
        assert self.processorRegistered.targetId == 55
        assert self.processorRegistered.targetClassUuid == source.uuid
        assert self.processorRegistered.targetClassName == source.className
        assert self.processorRegistered.targetClassId == 12
        assert self.processorRegistered.targetClassCode == 0x120
        assert self.processorRegistered.targetComponentName == source.componentName
        assert self.processorRegistered.targetComponentType == source.componentType
        assert self.processorRegistered.targetSystemId == source.systemId
        assert self.processorRegistered.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorRegistered.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorRegistered.set_target_from_instance(badSource) == False
        assert self.processorRegistered.targetId == 55

        source._componentName = 123
        assert self.processorRegistered.set_target_from_instance(source) == False

        self.processorRegistered.lock()
        assert self.processorRegistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorRegistered.set_target_from_component(source) == True
        assert self.processorRegistered.targetId == 55
        assert self.processorRegistered.targetClassUuid == source.uuid
        assert self.processorRegistered.targetClassName == source.className
        assert self.processorRegistered.targetClassId == 12
        assert self.processorRegistered.targetClassCode == 0x120
        assert self.processorRegistered.targetComponentName == source.componentName
        assert self.processorRegistered.targetComponentType == source.componentType
        assert self.processorRegistered.targetSystemId == source.systemId
        assert self.processorRegistered.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorRegistered.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorRegistered.set_target_from_component(badSource) == False
        assert self.processorRegistered.targetId == 55

        source._componentName = 123
        assert self.processorRegistered.set_target_from_component(source) == False

        self.processorRegistered.lock()
        assert self.processorRegistered.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorRegistered.update({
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
        assert self.processorRegistered.storageName == "new storage"
        assert self.processorRegistered.storageAction == "loaded"
        assert self.processorRegistered.targetProcessorCurrentFrequency == 4200.5
        assert self.processorRegistered.targetProcessorUsagePercentage == 95.5
        assert self.processorRegistered.targetComponentName == "new component"
        assert self.processorRegistered.targetComponentType == "soundCard"
        assert self.processorRegistered.targetSystemId == 8
        assert self.processorRegistered.targetId == 43
        assert self.processorRegistered.targetClassUuid == "new-target-uuid"
        assert self.processorRegistered.targetClassName == "NewTarget"
        assert self.processorRegistered.targetClassId == 11
        assert self.processorRegistered.targetClassCode == 257
        assert self.processorRegistered.description == "updated"

        assert self.processorRegistered.update({"unknownKey": 1}) == False
        assert self.processorRegistered.update("not_a_dict") == False
        assert self.processorRegistered.update({"readOnly": True}) == True
        assert self.processorRegistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorRegistered.to_dict()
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
        assert data["checksum"] == self.processorRegistered.checksum
        assert "checksum" not in self.processorRegistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorRegistered(readOnly=False)
        assert target.from_dict(self.processorRegistered.to_dict()) == True
        assert target == self.processorRegistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorRegistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorRegistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorRegistered)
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
        assert self.processorRegistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorRegistered.uuid == "restored-uuid"
        assert self.processorRegistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorRegistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorRegistered.checksum
        assert self.processorRegistered.restore_identity({}) == False
        assert self.processorRegistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorRegistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorRegistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorRegistered.clone()
            assert clone.uuid != self.processorRegistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorRegistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorRegistered = self.build_processorRegistered(readOnly=True)
        assert lockedProcessorRegistered.unlock() == True
        assert lockedProcessorRegistered.instanceVersion == 2
        assert lockedProcessorRegistered.unlock() == False
        assert lockedProcessorRegistered.instanceVersion == 2
