"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorSaved import *

class Test_processorSaved_u(unittest.TestCase):
    """
        testing class of the ProcessorSaved

            attribute:
                processorSaved: class to test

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

    def build_processorSaved(self, readOnly: bool = False):
        return ProcessorSaved(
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
            eventType="processorSaved",
            event="processor saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSaved",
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
            self.processorSaved = self.build_processorSaved()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorSaved, ProcessorSaved)
        assert isinstance(self.processorSaved, ProcessorStorageEvent)
        assert isinstance(self.processorSaved, ProcessorEvent)
        assert isinstance(self.processorSaved, SystemComponentSaved)
        assert isinstance(self.processorSaved, SystemComponentStorageEvent)
        assert isinstance(self.processorSaved, SystemComponentEvent)
        assert isinstance(self.processorSaved, ClassStorageEvent)
        assert isinstance(self.processorSaved, ClassEvent)
        assert isinstance(self.processorSaved, Event)
        assert isinstance(self.processorSaved, MainClass)
        assert isinstance(self.processorSaved, Exception)

        assert self.processorSaved.id == 1
        assert self.processorSaved.storageName == "test storage"
        assert self.processorSaved.storageAction == "saved"
        assert self.processorSaved.targetProcessorCurrentFrequency == 3600.0
        assert self.processorSaved.targetProcessorUsagePercentage == 12.5
        assert self.processorSaved.targetComponentName == "test component"
        assert self.processorSaved.targetComponentType == "graphicCard"
        assert self.processorSaved.targetSystemId == 7
        assert self.processorSaved.targetId == 42
        assert self.processorSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.processorSaved.targetClassName == "TestTarget"
        assert self.processorSaved.targetClassId == 10
        assert self.processorSaved.targetClassCode == 256
        assert self.processorSaved.eventType == "processorSaved"
        assert self.processorSaved.event == "processor saved"
        assert self.processorSaved.classType == "ProcessorSaved"
        assert self.processorSaved.className == "ProcessorSaved"
        assert self.processorSaved.isConform == True

    def test_creation(self):
        defaultProcessorSaved = ProcessorSaved()
        assert defaultProcessorSaved.id == 0
        assert defaultProcessorSaved.readOnly == True
        assert defaultProcessorSaved.storageName == ""
        assert defaultProcessorSaved.storageAction == "save"
        assert defaultProcessorSaved.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorSaved.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorSaved.targetComponentName == ""
        assert defaultProcessorSaved.targetComponentType == ""
        assert defaultProcessorSaved.targetSystemId == 0
        assert defaultProcessorSaved.targetId == 0
        assert defaultProcessorSaved.targetClassUuid == ""
        assert defaultProcessorSaved.targetClassName == ""
        assert defaultProcessorSaved.targetClassId == 0
        assert defaultProcessorSaved.targetClassCode == 0
        assert defaultProcessorSaved.eventType == "processorStorageEvent"
        assert defaultProcessorSaved.event == "processor saved"
        assert defaultProcessorSaved.eventCode == 0
        assert defaultProcessorSaved.eventLevel == 0
        assert defaultProcessorSaved.classType == "ProcessorSaved"
        assert defaultProcessorSaved.className == "ProcessorSaved"
        assert defaultProcessorSaved.isConform == True

        with self.assertRaises(ProcessorSaved):
            raise defaultProcessorSaved
        with self.assertRaises(ProcessorStorageEvent):
            raise defaultProcessorSaved
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorSaved
        with self.assertRaises(SystemComponentSaved):
            raise defaultProcessorSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultProcessorSaved
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorSaved
        with self.assertRaises(ClassStorageEvent):
            raise defaultProcessorSaved
        with self.assertRaises(ClassEvent):
            raise defaultProcessorSaved
        with self.assertRaises(Event):
            raise defaultProcessorSaved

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
                ProcessorSaved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorSaved.to_dict()
        createdProcessorSaved = ProcessorSaved.__init_from_dict__(validDict)
        assert isinstance(createdProcessorSaved, ProcessorSaved)
        assert createdProcessorSaved == self.processorSaved
        assert createdProcessorSaved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorSaved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorSaved = ProcessorSaved.__init_from_json__(self.processorSaved.to_json())
        assert isinstance(createdProcessorSaved, ProcessorSaved)
        assert createdProcessorSaved == self.processorSaved

        with self.assertRaises(TypeError):
            ProcessorSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorSaved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorSaved = ProcessorSaved.__init_from_bytes__(self.processorSaved.to_bytes())
        assert isinstance(createdProcessorSaved, ProcessorSaved)
        assert createdProcessorSaved == self.processorSaved

        with self.assertRaises(TypeError):
            ProcessorSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorSaved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorSaved, attributeName, newValue)
            assert getattr(self.processorSaved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorSaved, attributeName, badValue)
            assert getattr(self.processorSaved, attributeName) == newValue

            self.processorSaved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorSaved, attributeName, newValue)
            self.processorSaved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorSaved.check_attributes_conformity() == True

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
            value = getattr(self.processorSaved, attributeName)
            setattr(self.processorSaved, f"_{attributeName}", badValue)
            assert getattr(self.processorSaved, f"check_{attributeName}_conformity")() == False
            assert self.processorSaved.check_attributes_conformity() == False
            assert self.processorSaved.isConform == False
            assert str(self.processorSaved) == NOT_CONFORM_TEXT

            setattr(self.processorSaved, f"_{attributeName}", value)
            assert getattr(self.processorSaved, f"check_{attributeName}_conformity")() == True
            assert self.processorSaved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorSaved.set_target_from_instance(source) == True
        assert self.processorSaved.targetId == 55
        assert self.processorSaved.targetClassUuid == source.uuid
        assert self.processorSaved.targetClassName == source.className
        assert self.processorSaved.targetClassId == 12
        assert self.processorSaved.targetClassCode == 0x120
        assert self.processorSaved.targetComponentName == source.componentName
        assert self.processorSaved.targetComponentType == source.componentType
        assert self.processorSaved.targetSystemId == source.systemId
        assert self.processorSaved.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSaved.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSaved.set_target_from_instance(badSource) == False
        assert self.processorSaved.targetId == 55

        source._componentName = 123
        assert self.processorSaved.set_target_from_instance(source) == False

        self.processorSaved.lock()
        assert self.processorSaved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorSaved.set_target_from_component(source) == True
        assert self.processorSaved.targetId == 55
        assert self.processorSaved.targetClassUuid == source.uuid
        assert self.processorSaved.targetClassName == source.className
        assert self.processorSaved.targetClassId == 12
        assert self.processorSaved.targetClassCode == 0x120
        assert self.processorSaved.targetComponentName == source.componentName
        assert self.processorSaved.targetComponentType == source.componentType
        assert self.processorSaved.targetSystemId == source.systemId
        assert self.processorSaved.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSaved.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSaved.set_target_from_component(badSource) == False
        assert self.processorSaved.targetId == 55

        source._componentName = 123
        assert self.processorSaved.set_target_from_component(source) == False

        self.processorSaved.lock()
        assert self.processorSaved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorSaved.update({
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
        assert self.processorSaved.storageName == "new storage"
        assert self.processorSaved.storageAction == "loaded"
        assert self.processorSaved.targetProcessorCurrentFrequency == 4200.5
        assert self.processorSaved.targetProcessorUsagePercentage == 95.5
        assert self.processorSaved.targetComponentName == "new component"
        assert self.processorSaved.targetComponentType == "soundCard"
        assert self.processorSaved.targetSystemId == 8
        assert self.processorSaved.targetId == 43
        assert self.processorSaved.targetClassUuid == "new-target-uuid"
        assert self.processorSaved.targetClassName == "NewTarget"
        assert self.processorSaved.targetClassId == 11
        assert self.processorSaved.targetClassCode == 257
        assert self.processorSaved.description == "updated"

        assert self.processorSaved.update({"unknownKey": 1}) == False
        assert self.processorSaved.update("not_a_dict") == False
        assert self.processorSaved.update({"readOnly": True}) == True
        assert self.processorSaved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorSaved.to_dict()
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
        assert data["checksum"] == self.processorSaved.checksum
        assert "checksum" not in self.processorSaved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorSaved(readOnly=False)
        assert target.from_dict(self.processorSaved.to_dict()) == True
        assert target == self.processorSaved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorSaved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorSaved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorSaved)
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
        assert self.processorSaved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorSaved.uuid == "restored-uuid"
        assert self.processorSaved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorSaved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorSaved.checksum
        assert self.processorSaved.restore_identity({}) == False
        assert self.processorSaved.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorSaved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorSaved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorSaved.clone()
            assert clone.uuid != self.processorSaved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorSaved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorSaved = self.build_processorSaved(readOnly=True)
        assert lockedProcessorSaved.unlock() == True
        assert lockedProcessorSaved.instanceVersion == 2
        assert lockedProcessorSaved.unlock() == False
        assert lockedProcessorSaved.instanceVersion == 2
