"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedRemoveSystemComponent import *

class Test_failedRemoveSystemComponent_u(unittest.TestCase):
    """
        testing class of the FailedRemoveSystemComponent

            attribute:
                failedRemoveSystemComponent: class to test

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

    def build_failedRemoveSystemComponent(self, readOnly: bool = False):
        return FailedRemoveSystemComponent(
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
            eventType="failedRemoveSystemComponent",
            event="failed remove system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemComponent",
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
            self.failedRemoveSystemComponent = self.build_failedRemoveSystemComponent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveSystemComponent, FailedRemoveSystemComponent)
        assert isinstance(self.failedRemoveSystemComponent, SystemMetadataError)
        assert isinstance(self.failedRemoveSystemComponent, SystemError)
        assert isinstance(self.failedRemoveSystemComponent, SystemEvent)
        assert isinstance(self.failedRemoveSystemComponent, ClassMetadataError)
        assert isinstance(self.failedRemoveSystemComponent, ClassMetadataEvent)
        assert isinstance(self.failedRemoveSystemComponent, ClassError)
        assert isinstance(self.failedRemoveSystemComponent, ClassEvent)
        assert isinstance(self.failedRemoveSystemComponent, Error)
        assert isinstance(self.failedRemoveSystemComponent, Event)
        assert isinstance(self.failedRemoveSystemComponent, MainClass)
        assert isinstance(self.failedRemoveSystemComponent, Exception)

        assert self.failedRemoveSystemComponent.id == 1
        assert self.failedRemoveSystemComponent.metadataField == "description"
        assert self.failedRemoveSystemComponent.modifiedKeys == ["description"]
        assert self.failedRemoveSystemComponent.targetSystemName == "office-computer"
        assert self.failedRemoveSystemComponent.targetSystemMachine == "AMD64"
        assert self.failedRemoveSystemComponent.targetSystemComponentCount == 4
        assert self.failedRemoveSystemComponent.targetId == 42
        assert self.failedRemoveSystemComponent.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveSystemComponent.targetClassName == "TestTarget"
        assert self.failedRemoveSystemComponent.targetClassId == 10
        assert self.failedRemoveSystemComponent.targetClassCode == 256
        assert self.failedRemoveSystemComponent.eventType == "failedRemoveSystemComponent"
        assert self.failedRemoveSystemComponent.event == "failed remove system component"
        assert self.failedRemoveSystemComponent.classType == "FailedRemoveSystemComponent"
        assert self.failedRemoveSystemComponent.className == "FailedRemoveSystemComponent"
        assert self.failedRemoveSystemComponent.isConform == True

    def test_creation(self):
        defaultFailedRemoveSystemComponent = FailedRemoveSystemComponent()
        assert defaultFailedRemoveSystemComponent.id == 0
        assert defaultFailedRemoveSystemComponent.readOnly == True
        assert defaultFailedRemoveSystemComponent.metadataField == "systemComponents"
        assert defaultFailedRemoveSystemComponent.modifiedKeys == []
        assert defaultFailedRemoveSystemComponent.targetSystemName == ""
        assert defaultFailedRemoveSystemComponent.targetSystemMachine == ""
        assert defaultFailedRemoveSystemComponent.targetSystemComponentCount == 0
        assert defaultFailedRemoveSystemComponent.targetId == 0
        assert defaultFailedRemoveSystemComponent.targetClassUuid == ""
        assert defaultFailedRemoveSystemComponent.targetClassName == ""
        assert defaultFailedRemoveSystemComponent.targetClassId == 0
        assert defaultFailedRemoveSystemComponent.targetClassCode == 0
        assert defaultFailedRemoveSystemComponent.eventType == "systemMetadataError"
        assert defaultFailedRemoveSystemComponent.event == "failed remove system component"
        assert defaultFailedRemoveSystemComponent.eventCode == 500
        assert defaultFailedRemoveSystemComponent.eventLevel == 2
        assert defaultFailedRemoveSystemComponent.classType == "FailedRemoveSystemComponent"
        assert defaultFailedRemoveSystemComponent.className == "FailedRemoveSystemComponent"
        assert defaultFailedRemoveSystemComponent.isConform == True

        with self.assertRaises(FailedRemoveSystemComponent):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(SystemMetadataError):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(SystemError):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(SystemEvent):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(Error):
            raise defaultFailedRemoveSystemComponent
        with self.assertRaises(Event):
            raise defaultFailedRemoveSystemComponent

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
                FailedRemoveSystemComponent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveSystemComponent.to_dict()
        createdFailedRemoveSystemComponent = FailedRemoveSystemComponent.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveSystemComponent, FailedRemoveSystemComponent)
        assert createdFailedRemoveSystemComponent == self.failedRemoveSystemComponent
        assert createdFailedRemoveSystemComponent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveSystemComponent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemComponent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveSystemComponent = FailedRemoveSystemComponent.__init_from_json__(self.failedRemoveSystemComponent.to_json())
        assert isinstance(createdFailedRemoveSystemComponent, FailedRemoveSystemComponent)
        assert createdFailedRemoveSystemComponent == self.failedRemoveSystemComponent

        with self.assertRaises(TypeError):
            FailedRemoveSystemComponent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemComponent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveSystemComponent = FailedRemoveSystemComponent.__init_from_bytes__(self.failedRemoveSystemComponent.to_bytes())
        assert isinstance(createdFailedRemoveSystemComponent, FailedRemoveSystemComponent)
        assert createdFailedRemoveSystemComponent == self.failedRemoveSystemComponent

        with self.assertRaises(TypeError):
            FailedRemoveSystemComponent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveSystemComponent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRemoveSystemComponent, attributeName, newValue)
            assert getattr(self.failedRemoveSystemComponent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveSystemComponent, attributeName, badValue)
            assert getattr(self.failedRemoveSystemComponent, attributeName) == newValue

            self.failedRemoveSystemComponent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveSystemComponent, attributeName, newValue)
            self.failedRemoveSystemComponent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveSystemComponent.check_attributes_conformity() == True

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
            value = getattr(self.failedRemoveSystemComponent, attributeName)
            setattr(self.failedRemoveSystemComponent, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveSystemComponent, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveSystemComponent.check_attributes_conformity() == False
            assert self.failedRemoveSystemComponent.isConform == False
            assert str(self.failedRemoveSystemComponent) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveSystemComponent, f"_{attributeName}", value)
            assert getattr(self.failedRemoveSystemComponent, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveSystemComponent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveSystemComponent.set_target_from_instance(source) == True
        assert self.failedRemoveSystemComponent.targetId == 55
        assert self.failedRemoveSystemComponent.targetClassUuid == source.uuid
        assert self.failedRemoveSystemComponent.targetClassName == source.className
        assert self.failedRemoveSystemComponent.targetClassId == 12
        assert self.failedRemoveSystemComponent.targetClassCode == 0x120
        assert self.failedRemoveSystemComponent.targetSystemName == source.systemName
        assert self.failedRemoveSystemComponent.targetSystemMachine == source.systemMachine
        assert self.failedRemoveSystemComponent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRemoveSystemComponent.set_target_from_instance(badSource) == False
        assert self.failedRemoveSystemComponent.targetId == 55

        source._systemName = 123
        assert self.failedRemoveSystemComponent.set_target_from_instance(source) == False

        self.failedRemoveSystemComponent.lock()
        assert self.failedRemoveSystemComponent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedRemoveSystemComponent.set_target_from_system(source) == True
        assert self.failedRemoveSystemComponent.targetId == 55
        assert self.failedRemoveSystemComponent.targetClassUuid == source.uuid
        assert self.failedRemoveSystemComponent.targetClassName == source.className
        assert self.failedRemoveSystemComponent.targetClassId == 12
        assert self.failedRemoveSystemComponent.targetClassCode == 0x120
        assert self.failedRemoveSystemComponent.targetSystemName == source.systemName
        assert self.failedRemoveSystemComponent.targetSystemMachine == source.systemMachine
        assert self.failedRemoveSystemComponent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRemoveSystemComponent.set_target_from_system(badSource) == False
        assert self.failedRemoveSystemComponent.targetId == 55

        source._systemName = 123
        assert self.failedRemoveSystemComponent.set_target_from_system(source) == False

        self.failedRemoveSystemComponent.lock()
        assert self.failedRemoveSystemComponent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveSystemComponent.update({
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
        assert self.failedRemoveSystemComponent.metadataField == "tags"
        assert self.failedRemoveSystemComponent.modifiedKeys == ["tags"]
        assert self.failedRemoveSystemComponent.targetSystemName == "new-computer"
        assert self.failedRemoveSystemComponent.targetSystemMachine == "arm64"
        assert self.failedRemoveSystemComponent.targetSystemComponentCount == 5
        assert self.failedRemoveSystemComponent.targetId == 43
        assert self.failedRemoveSystemComponent.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveSystemComponent.targetClassName == "NewTarget"
        assert self.failedRemoveSystemComponent.targetClassId == 11
        assert self.failedRemoveSystemComponent.targetClassCode == 257
        assert self.failedRemoveSystemComponent.description == "updated"

        assert self.failedRemoveSystemComponent.update({"unknownKey": 1}) == False
        assert self.failedRemoveSystemComponent.update("not_a_dict") == False
        assert self.failedRemoveSystemComponent.update({"readOnly": True}) == True
        assert self.failedRemoveSystemComponent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveSystemComponent.to_dict()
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
        assert data["checksum"] == self.failedRemoveSystemComponent.checksum
        assert "checksum" not in self.failedRemoveSystemComponent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveSystemComponent(readOnly=False)
        assert target.from_dict(self.failedRemoveSystemComponent.to_dict()) == True
        assert target == self.failedRemoveSystemComponent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveSystemComponent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveSystemComponent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveSystemComponent)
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
        assert self.failedRemoveSystemComponent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveSystemComponent.uuid == "restored-uuid"
        assert self.failedRemoveSystemComponent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveSystemComponent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveSystemComponent.checksum
        assert self.failedRemoveSystemComponent.restore_identity({}) == False
        assert self.failedRemoveSystemComponent.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveSystemComponent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveSystemComponent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveSystemComponent.clone()
            assert clone.uuid != self.failedRemoveSystemComponent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveSystemComponent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveSystemComponent = self.build_failedRemoveSystemComponent(readOnly=True)
        assert lockedFailedRemoveSystemComponent.unlock() == True
        assert lockedFailedRemoveSystemComponent.instanceVersion == 2
        assert lockedFailedRemoveSystemComponent.unlock() == False
        assert lockedFailedRemoveSystemComponent.instanceVersion == 2
