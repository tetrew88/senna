"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedAddSystemComponent import *

class Test_failedAddSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedAddSystemComponent

            attribute:
                failedAddSystemComponent: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedAddSystemComponent(self, readOnly: bool = False):
        return FailedAddSystemComponent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedAddSystemComponent",
            event="failed add system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemComponent",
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
            self.failedAddSystemComponent = self.build_failedAddSystemComponent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddSystemComponent, FailedAddSystemComponent)
        assert isinstance(self.failedAddSystemComponent, SystemMetadataError)
        assert isinstance(self.failedAddSystemComponent, SystemError)
        assert isinstance(self.failedAddSystemComponent, SystemEvent)
        assert isinstance(self.failedAddSystemComponent, ClassMetadataError)
        assert isinstance(self.failedAddSystemComponent, ClassMetadataEvent)
        assert isinstance(self.failedAddSystemComponent, ClassError)
        assert isinstance(self.failedAddSystemComponent, ClassEvent)
        assert isinstance(self.failedAddSystemComponent, Error)
        assert isinstance(self.failedAddSystemComponent, Event)
        assert isinstance(self.failedAddSystemComponent, MainClass)
        assert isinstance(self.failedAddSystemComponent, Exception)

        assert self.failedAddSystemComponent.id == 1
        assert self.failedAddSystemComponent.metadataField == "description"
        assert self.failedAddSystemComponent.modifiedKeys == ["description"]
        assert self.failedAddSystemComponent.targetSystemName == "office-computer"
        assert self.failedAddSystemComponent.targetSystemMachine == "AMD64"
        assert self.failedAddSystemComponent.targetSystemComponentCount == 4
        assert self.failedAddSystemComponent.targetId == 42
        assert self.failedAddSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddSystemComponent.targetClassName == "TestTarget"
        assert self.failedAddSystemComponent.targetClassId == 10
        assert self.failedAddSystemComponent.targetClassCode == 256
        assert self.failedAddSystemComponent.eventType == "failedAddSystemComponent"
        assert self.failedAddSystemComponent.event == "failed add system component"
        assert self.failedAddSystemComponent.classType == "FailedAddSystemComponent"
        assert self.failedAddSystemComponent.className == "FailedAddSystemComponent"
        assert self.failedAddSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedAddSystemComponent = FailedAddSystemComponent()
        assert defaultFailedAddSystemComponent.id == 0
        assert defaultFailedAddSystemComponent.readOnly == True
        assert defaultFailedAddSystemComponent.metadataField == "systemComponents"
        assert defaultFailedAddSystemComponent.modifiedKeys == []
        assert defaultFailedAddSystemComponent.targetSystemName == ""
        assert defaultFailedAddSystemComponent.targetSystemMachine == ""
        assert defaultFailedAddSystemComponent.targetSystemComponentCount == 0
        assert defaultFailedAddSystemComponent.targetId == 0
        assert defaultFailedAddSystemComponent.targetClassUuid == ""
        assert defaultFailedAddSystemComponent.targetClassName == ""
        assert defaultFailedAddSystemComponent.targetClassId == 0
        assert defaultFailedAddSystemComponent.targetClassCode == 0
        assert defaultFailedAddSystemComponent.eventType == "systemMetadataError"
        assert defaultFailedAddSystemComponent.event == "failed add system component"
        assert defaultFailedAddSystemComponent.eventCode == 500
        assert defaultFailedAddSystemComponent.eventLevel == 2
        assert defaultFailedAddSystemComponent.classType == "FailedAddSystemComponent"
        assert defaultFailedAddSystemComponent.className == "FailedAddSystemComponent"
        assert defaultFailedAddSystemComponent.isConform == True

        with self.assertRaises(FailedAddSystemComponent):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(SystemMetadataError):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(SystemError):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(SystemEvent):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedAddSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedAddSystemComponent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                FailedAddSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddSystemComponent.to_dict()
        createdFailedAddSystemComponent = FailedAddSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddSystemComponent, FailedAddSystemComponent)
        assert createdFailedAddSystemComponent == self.failedAddSystemComponent
        assert createdFailedAddSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddSystemComponent = FailedAddSystemComponent.__init_from_json__(self.failedAddSystemComponent.to_json())
        assert isinstance(createdFailedAddSystemComponent, FailedAddSystemComponent)
        assert createdFailedAddSystemComponent == self.failedAddSystemComponent

        with self.assertRaises(TypeError):
            FailedAddSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddSystemComponent = FailedAddSystemComponent.__init_from_bytes__(self.failedAddSystemComponent.to_bytes())
        assert isinstance(createdFailedAddSystemComponent, FailedAddSystemComponent)
        assert createdFailedAddSystemComponent == self.failedAddSystemComponent

        with self.assertRaises(TypeError):
            FailedAddSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedAddSystemComponent, attributeName, newValue)
            assert getattr(self.failedAddSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddSystemComponent, attributeName, badValue)
            assert getattr(self.failedAddSystemComponent, attributeName) == newValue

            self.failedAddSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddSystemComponent, attributeName, newValue)
            self.failedAddSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddSystemComponent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedAddSystemComponent, attributeName)
            setattr(self.failedAddSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedAddSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedAddSystemComponent.check_attributes_conformity() == False
            assert self.failedAddSystemComponent.isConform == False
            assert str(self.failedAddSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedAddSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedAddSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedAddSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddSystemComponent.set_target_from_instance(source) == True
        assert self.failedAddSystemComponent.targetId == 55
        assert self.failedAddSystemComponent.targetClassUuid == source.uuid
        assert self.failedAddSystemComponent.targetClassName == source.className
        assert self.failedAddSystemComponent.targetClassId == 12
        assert self.failedAddSystemComponent.targetClassCode == 0x120
        assert self.failedAddSystemComponent.targetSystemName == source.systemName
        assert self.failedAddSystemComponent.targetSystemMachine == source.systemMachine
        assert self.failedAddSystemComponent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedAddSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedAddSystemComponent.targetId == 55

        source._systemName = 123
        assert self.failedAddSystemComponent.set_target_from_instance(source) == False

        self.failedAddSystemComponent.lock()
        assert self.failedAddSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedAddSystemComponent.set_target_from_system(source) == True
        assert self.failedAddSystemComponent.targetId == 55
        assert self.failedAddSystemComponent.targetClassUuid == source.uuid
        assert self.failedAddSystemComponent.targetClassName == source.className
        assert self.failedAddSystemComponent.targetClassId == 12
        assert self.failedAddSystemComponent.targetClassCode == 0x120
        assert self.failedAddSystemComponent.targetSystemName == source.systemName
        assert self.failedAddSystemComponent.targetSystemMachine == source.systemMachine
        assert self.failedAddSystemComponent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedAddSystemComponent.set_target_from_system(badSource) == False
        assert self.failedAddSystemComponent.targetId == 55

        source._systemName = 123
        assert self.failedAddSystemComponent.set_target_from_system(source) == False

        self.failedAddSystemComponent.lock()
        assert self.failedAddSystemComponent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddSystemComponent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.failedAddSystemComponent.metadataField == "tags"
        assert self.failedAddSystemComponent.modifiedKeys == ["tags"]
        assert self.failedAddSystemComponent.targetSystemName == "new-computer"
        assert self.failedAddSystemComponent.targetSystemMachine == "arm64"
        assert self.failedAddSystemComponent.targetSystemComponentCount == 5
        assert self.failedAddSystemComponent.targetId == 43
        assert self.failedAddSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedAddSystemComponent.targetClassName == "NewTarget"
        assert self.failedAddSystemComponent.targetClassId == 11
        assert self.failedAddSystemComponent.targetClassCode == 257
        assert self.failedAddSystemComponent.description == "updated"

        assert self.failedAddSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedAddSystemComponent.update("not_a_dict") == False
        assert self.failedAddSystemComponent.update({"readOnly": True}) == True
        assert self.failedAddSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddSystemComponent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedAddSystemComponent.checksum
        assert "checksum" not in self.failedAddSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddSystemComponent(readOnly=False)
        assert target.from_dict(self.failedAddSystemComponent.to_dict()) == True
        assert target == self.failedAddSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddSystemComponent)
        assert "metadataField: description" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.failedAddSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddSystemComponent.uuid == "restored-uuid"
        assert self.failedAddSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddSystemComponent.checksum
        assert self.failedAddSystemComponent.restore_identity({}) == False
        assert self.failedAddSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddSystemComponent.clone()
            assert clone.uuid != self.failedAddSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddSystemComponent = self.build_failedAddSystemComponent(readOnly=True)
        assert lockedFailedAddSystemComponent.unlock() == True
        assert lockedFailedAddSystemComponent.instanceVersion == 2
        assert lockedFailedAddSystemComponent.unlock() == False
        assert lockedFailedAddSystemComponent.instanceVersion == 2
