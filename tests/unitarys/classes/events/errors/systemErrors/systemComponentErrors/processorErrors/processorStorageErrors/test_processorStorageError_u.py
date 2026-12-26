"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.processorStorageError import *

class Test_processorStorageError_u(unittest.TestCase):
    """
        testing class of the ProcessorStorageError

            attribute:
                processorStorageError: class to test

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

    def build_processorStorageError(self, readOnly: bool = False):
        return ProcessorStorageError(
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
            eventType="processorStorageError",
            event="processor storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStorageError",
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
            self.processorStorageError = self.build_processorStorageError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorStorageError, ProcessorStorageError)
        assert isinstance(self.processorStorageError, ProcessorError)
        assert isinstance(self.processorStorageError, ProcessorEvent)
        assert isinstance(self.processorStorageError, SystemComponentStorageError)
        assert isinstance(self.processorStorageError, SystemComponentError)
        assert isinstance(self.processorStorageError, SystemComponentEvent)
        assert isinstance(self.processorStorageError, ClassStorageError)
        assert isinstance(self.processorStorageError, ClassStorageEvent)
        assert isinstance(self.processorStorageError, ClassError)
        assert isinstance(self.processorStorageError, ClassEvent)
        assert isinstance(self.processorStorageError, Error)
        assert isinstance(self.processorStorageError, Event)
        assert isinstance(self.processorStorageError, MainClass)
        assert isinstance(self.processorStorageError, Exception)

        assert self.processorStorageError.id == 1
        assert self.processorStorageError.storageName == "test storage"
        assert self.processorStorageError.storageAction == "saved"
        assert self.processorStorageError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorStorageError.targetProcessorUsagePercentage == 12.5
        assert self.processorStorageError.targetComponentName == "test component"
        assert self.processorStorageError.targetComponentType == "graphicCard"
        assert self.processorStorageError.targetSystemId == 7
        assert self.processorStorageError.targetId == 42
        assert self.processorStorageError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorStorageError.targetClassName == "TestTarget"
        assert self.processorStorageError.targetClassId == 10
        assert self.processorStorageError.targetClassCode == 256
        assert self.processorStorageError.eventType == "processorStorageError"
        assert self.processorStorageError.event == "processor storage error"
        assert self.processorStorageError.classType == "ProcessorStorageError"
        assert self.processorStorageError.className == "ProcessorStorageError"
        assert self.processorStorageError.isConform == True

    def test_creation(self):
        defaultProcessorStorageError = ProcessorStorageError()
        assert defaultProcessorStorageError.id == 0
        assert defaultProcessorStorageError.readOnly == True
        assert defaultProcessorStorageError.storageName == ""
        assert defaultProcessorStorageError.storageAction == ""
        assert defaultProcessorStorageError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorStorageError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorStorageError.targetComponentName == ""
        assert defaultProcessorStorageError.targetComponentType == ""
        assert defaultProcessorStorageError.targetSystemId == 0
        assert defaultProcessorStorageError.targetId == 0
        assert defaultProcessorStorageError.targetClassUuid == ""
        assert defaultProcessorStorageError.targetClassName == ""
        assert defaultProcessorStorageError.targetClassId == 0
        assert defaultProcessorStorageError.targetClassCode == 0
        assert defaultProcessorStorageError.eventType == "processorStorageError"
        assert defaultProcessorStorageError.event == "processor storage error"
        assert defaultProcessorStorageError.eventCode == 500
        assert defaultProcessorStorageError.eventLevel == 2
        assert defaultProcessorStorageError.classType == "ProcessorStorageError"
        assert defaultProcessorStorageError.className == "ProcessorStorageError"
        assert defaultProcessorStorageError.isConform == True

        with self.assertRaises(ProcessorStorageError):
            raise defaultProcessorStorageError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorStorageError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorStorageError
        with self.assertRaises(SystemComponentStorageError):
            raise defaultProcessorStorageError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorStorageError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorStorageError
        with self.assertRaises(ClassStorageError):
            raise defaultProcessorStorageError
        with self.assertRaises(ClassStorageEvent):
            raise defaultProcessorStorageError
        with self.assertRaises(ClassError):
            raise defaultProcessorStorageError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorStorageError
        with self.assertRaises(Error):
            raise defaultProcessorStorageError
        with self.assertRaises(Event):
            raise defaultProcessorStorageError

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
                ProcessorStorageError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorStorageError.to_dict()
        createdProcessorStorageError = ProcessorStorageError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorStorageError, ProcessorStorageError)
        assert createdProcessorStorageError == self.processorStorageError
        assert createdProcessorStorageError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorStorageError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorStorageError = ProcessorStorageError.__init_from_json__(self.processorStorageError.to_json())
        assert isinstance(createdProcessorStorageError, ProcessorStorageError)
        assert createdProcessorStorageError == self.processorStorageError

        with self.assertRaises(TypeError):
            ProcessorStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorStorageError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorStorageError = ProcessorStorageError.__init_from_bytes__(self.processorStorageError.to_bytes())
        assert isinstance(createdProcessorStorageError, ProcessorStorageError)
        assert createdProcessorStorageError == self.processorStorageError

        with self.assertRaises(TypeError):
            ProcessorStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorStorageError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorStorageError, attributeName, newValue)
            assert getattr(self.processorStorageError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorStorageError, attributeName, badValue)
            assert getattr(self.processorStorageError, attributeName) == newValue

            self.processorStorageError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorStorageError, attributeName, newValue)
            self.processorStorageError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorStorageError.check_attributes_conformity() == True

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
            value = getattr(self.processorStorageError, attributeName)
            setattr(self.processorStorageError, f"_{attributeName}", badValue)
            assert getattr(self.processorStorageError, f"check_{attributeName}_conformity")() == False
            assert self.processorStorageError.check_attributes_conformity() == False
            assert self.processorStorageError.isConform == False
            assert str(self.processorStorageError) == NOT_CONFORM_TEXT

            setattr(self.processorStorageError, f"_{attributeName}", value)
            assert getattr(self.processorStorageError, f"check_{attributeName}_conformity")() == True
            assert self.processorStorageError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorStorageError.set_target_from_instance(source) == True
        assert self.processorStorageError.targetId == 55
        assert self.processorStorageError.targetClassUuid == source.uuid
        assert self.processorStorageError.targetClassName == source.className
        assert self.processorStorageError.targetClassId == 12
        assert self.processorStorageError.targetClassCode == 0x120
        assert self.processorStorageError.targetComponentName == source.componentName
        assert self.processorStorageError.targetComponentType == source.componentType
        assert self.processorStorageError.targetSystemId == source.systemId
        assert self.processorStorageError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStorageError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStorageError.set_target_from_instance(badSource) == False
        assert self.processorStorageError.targetId == 55

        source._componentName = 123
        assert self.processorStorageError.set_target_from_instance(source) == False

        self.processorStorageError.lock()
        assert self.processorStorageError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorStorageError.set_target_from_component(source) == True
        assert self.processorStorageError.targetId == 55
        assert self.processorStorageError.targetClassUuid == source.uuid
        assert self.processorStorageError.targetClassName == source.className
        assert self.processorStorageError.targetClassId == 12
        assert self.processorStorageError.targetClassCode == 0x120
        assert self.processorStorageError.targetComponentName == source.componentName
        assert self.processorStorageError.targetComponentType == source.componentType
        assert self.processorStorageError.targetSystemId == source.systemId
        assert self.processorStorageError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStorageError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStorageError.set_target_from_component(badSource) == False
        assert self.processorStorageError.targetId == 55

        source._componentName = 123
        assert self.processorStorageError.set_target_from_component(source) == False

        self.processorStorageError.lock()
        assert self.processorStorageError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorStorageError.update({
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
        assert self.processorStorageError.storageName == "new storage"
        assert self.processorStorageError.storageAction == "loaded"
        assert self.processorStorageError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorStorageError.targetProcessorUsagePercentage == 95.5
        assert self.processorStorageError.targetComponentName == "new component"
        assert self.processorStorageError.targetComponentType == "soundCard"
        assert self.processorStorageError.targetSystemId == 8
        assert self.processorStorageError.targetId == 43
        assert self.processorStorageError.targetClassUuid == "new-target-uuid"
        assert self.processorStorageError.targetClassName == "NewTarget"
        assert self.processorStorageError.targetClassId == 11
        assert self.processorStorageError.targetClassCode == 257
        assert self.processorStorageError.description == "updated"

        assert self.processorStorageError.update({"unknownKey": 1}) == False
        assert self.processorStorageError.update("not_a_dict") == False
        assert self.processorStorageError.update({"readOnly": True}) == True
        assert self.processorStorageError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorStorageError.to_dict()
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
        assert data["checksum"] == self.processorStorageError.checksum
        assert "checksum" not in self.processorStorageError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorStorageError(readOnly=False)
        assert target.from_dict(self.processorStorageError.to_dict()) == True
        assert target == self.processorStorageError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorStorageError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorStorageError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorStorageError)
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
        assert self.processorStorageError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorStorageError.uuid == "restored-uuid"
        assert self.processorStorageError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorStorageError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorStorageError.checksum
        assert self.processorStorageError.restore_identity({}) == False
        assert self.processorStorageError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorStorageError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorStorageError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorStorageError.clone()
            assert clone.uuid != self.processorStorageError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorStorageError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorStorageError = self.build_processorStorageError(readOnly=True)
        assert lockedProcessorStorageError.unlock() == True
        assert lockedProcessorStorageError.instanceVersion == 2
        assert lockedProcessorStorageError.unlock() == False
        assert lockedProcessorStorageError.instanceVersion == 2
