"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentNotFound import *

class Test_systemComponentNotFound_u(unittest.TestCase):
    """
        testing class of the SystemComponentNotFound

            attribute:
                systemComponentNotFound: class to test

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

    def build_systemComponentNotFound(self, readOnly: bool = False):
        return SystemComponentNotFound(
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
            eventType="systemComponentNotFound",
            event="system component not found",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentNotFound",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentNotFound",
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
            self.systemComponentNotFound = self.build_systemComponentNotFound()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentNotFound, SystemComponentNotFound)
        assert isinstance(self.systemComponentNotFound, SystemMetadataError)
        assert isinstance(self.systemComponentNotFound, SystemError)
        assert isinstance(self.systemComponentNotFound, SystemEvent)
        assert isinstance(self.systemComponentNotFound, ClassMetadataError)
        assert isinstance(self.systemComponentNotFound, ClassMetadataEvent)
        assert isinstance(self.systemComponentNotFound, ClassError)
        assert isinstance(self.systemComponentNotFound, ClassEvent)
        assert isinstance(self.systemComponentNotFound, Error)
        assert isinstance(self.systemComponentNotFound, Event)
        assert isinstance(self.systemComponentNotFound, MainClass)
        assert isinstance(self.systemComponentNotFound, Exception)

        assert self.systemComponentNotFound.id == 1
        assert self.systemComponentNotFound.metadataField == "description"
        assert self.systemComponentNotFound.modifiedKeys == ["description"]
        assert self.systemComponentNotFound.targetSystemName == "office-computer"
        assert self.systemComponentNotFound.targetSystemMachine == "AMD64"
        assert self.systemComponentNotFound.targetSystemComponentCount == 4
        assert self.systemComponentNotFound.targetId == 42
        assert self.systemComponentNotFound.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentNotFound.targetClassName == "TestTarget"
        assert self.systemComponentNotFound.targetClassId == 10
        assert self.systemComponentNotFound.targetClassCode == 256
        assert self.systemComponentNotFound.eventType == "systemComponentNotFound"
        assert self.systemComponentNotFound.event == "system component not found"
        assert self.systemComponentNotFound.classType == "SystemComponentNotFound"
        assert self.systemComponentNotFound.className == "SystemComponentNotFound"
        assert self.systemComponentNotFound.isConform == True

    def test_creation(self):
        defaultSystemComponentNotFound = SystemComponentNotFound()
        assert defaultSystemComponentNotFound.id == 0
        assert defaultSystemComponentNotFound.readOnly == True
        assert defaultSystemComponentNotFound.metadataField == "systemComponents"
        assert defaultSystemComponentNotFound.modifiedKeys == []
        assert defaultSystemComponentNotFound.targetSystemName == ""
        assert defaultSystemComponentNotFound.targetSystemMachine == ""
        assert defaultSystemComponentNotFound.targetSystemComponentCount == 0
        assert defaultSystemComponentNotFound.targetId == 0
        assert defaultSystemComponentNotFound.targetClassUuid == ""
        assert defaultSystemComponentNotFound.targetClassName == ""
        assert defaultSystemComponentNotFound.targetClassId == 0
        assert defaultSystemComponentNotFound.targetClassCode == 0
        assert defaultSystemComponentNotFound.eventType == "systemMetadataError"
        assert defaultSystemComponentNotFound.event == "system component not found"
        assert defaultSystemComponentNotFound.eventCode == 404
        assert defaultSystemComponentNotFound.eventLevel == 2
        assert defaultSystemComponentNotFound.classType == "SystemComponentNotFound"
        assert defaultSystemComponentNotFound.className == "SystemComponentNotFound"
        assert defaultSystemComponentNotFound.isConform == True

        with self.assertRaises(SystemComponentNotFound):
            raise defaultSystemComponentNotFound
        with self.assertRaises(SystemMetadataError):
            raise defaultSystemComponentNotFound
        with self.assertRaises(SystemError):
            raise defaultSystemComponentNotFound
        with self.assertRaises(SystemEvent):
            raise defaultSystemComponentNotFound
        with self.assertRaises(ClassMetadataError):
            raise defaultSystemComponentNotFound
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentNotFound
        with self.assertRaises(ClassError):
            raise defaultSystemComponentNotFound
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentNotFound
        with self.assertRaises(Error):
            raise defaultSystemComponentNotFound
        with self.assertRaises(Event):
            raise defaultSystemComponentNotFound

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
                SystemComponentNotFound(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentNotFound.to_dict()
        createdSystemComponentNotFound = SystemComponentNotFound.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentNotFound, SystemComponentNotFound)
        assert createdSystemComponentNotFound == self.systemComponentNotFound
        assert createdSystemComponentNotFound.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentNotFound.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentNotFound.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentNotFound = SystemComponentNotFound.__init_from_json__(self.systemComponentNotFound.to_json())
        assert isinstance(createdSystemComponentNotFound, SystemComponentNotFound)
        assert createdSystemComponentNotFound == self.systemComponentNotFound

        with self.assertRaises(TypeError):
            SystemComponentNotFound.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentNotFound.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentNotFound = SystemComponentNotFound.__init_from_bytes__(self.systemComponentNotFound.to_bytes())
        assert isinstance(createdSystemComponentNotFound, SystemComponentNotFound)
        assert createdSystemComponentNotFound == self.systemComponentNotFound

        with self.assertRaises(TypeError):
            SystemComponentNotFound.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentNotFound.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentNotFound, attributeName, newValue)
            assert getattr(self.systemComponentNotFound, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentNotFound, attributeName, badValue)
            assert getattr(self.systemComponentNotFound, attributeName) == newValue

            self.systemComponentNotFound.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentNotFound, attributeName, newValue)
            self.systemComponentNotFound.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentNotFound.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentNotFound, attributeName)
            setattr(self.systemComponentNotFound, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentNotFound, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentNotFound.check_attributes_conformity() == False
            assert self.systemComponentNotFound.isConform == False
            assert str(self.systemComponentNotFound) == NOT_CONFORM_TEXT

            setattr(self.systemComponentNotFound, f"_{attributeName}", value)
            assert getattr(self.systemComponentNotFound, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentNotFound.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentNotFound.set_target_from_instance(source) == True
        assert self.systemComponentNotFound.targetId == 55
        assert self.systemComponentNotFound.targetClassUuid == source.uuid
        assert self.systemComponentNotFound.targetClassName == source.className
        assert self.systemComponentNotFound.targetClassId == 12
        assert self.systemComponentNotFound.targetClassCode == 0x120
        assert self.systemComponentNotFound.targetSystemName == source.systemName
        assert self.systemComponentNotFound.targetSystemMachine == source.systemMachine
        assert self.systemComponentNotFound.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentNotFound.set_target_from_instance(badSource) == False
        assert self.systemComponentNotFound.targetId == 55

        source._systemName = 123
        assert self.systemComponentNotFound.set_target_from_instance(source) == False

        self.systemComponentNotFound.lock()
        assert self.systemComponentNotFound.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemComponentNotFound.set_target_from_system(source) == True
        assert self.systemComponentNotFound.targetId == 55
        assert self.systemComponentNotFound.targetClassUuid == source.uuid
        assert self.systemComponentNotFound.targetClassName == source.className
        assert self.systemComponentNotFound.targetClassId == 12
        assert self.systemComponentNotFound.targetClassCode == 0x120
        assert self.systemComponentNotFound.targetSystemName == source.systemName
        assert self.systemComponentNotFound.targetSystemMachine == source.systemMachine
        assert self.systemComponentNotFound.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentNotFound.set_target_from_system(badSource) == False
        assert self.systemComponentNotFound.targetId == 55

        source._systemName = 123
        assert self.systemComponentNotFound.set_target_from_system(source) == False

        self.systemComponentNotFound.lock()
        assert self.systemComponentNotFound.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentNotFound.update({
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
        assert self.systemComponentNotFound.metadataField == "tags"
        assert self.systemComponentNotFound.modifiedKeys == ["tags"]
        assert self.systemComponentNotFound.targetSystemName == "new-computer"
        assert self.systemComponentNotFound.targetSystemMachine == "arm64"
        assert self.systemComponentNotFound.targetSystemComponentCount == 5
        assert self.systemComponentNotFound.targetId == 43
        assert self.systemComponentNotFound.targetClassUuid == "new-target-uuid"
        assert self.systemComponentNotFound.targetClassName == "NewTarget"
        assert self.systemComponentNotFound.targetClassId == 11
        assert self.systemComponentNotFound.targetClassCode == 257
        assert self.systemComponentNotFound.description == "updated"

        assert self.systemComponentNotFound.update({"unknownKey": 1}) == False
        assert self.systemComponentNotFound.update("not_a_dict") == False
        assert self.systemComponentNotFound.update({"readOnly": True}) == True
        assert self.systemComponentNotFound.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentNotFound.to_dict()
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
        assert data["checksum"] == self.systemComponentNotFound.checksum
        assert "checksum" not in self.systemComponentNotFound.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentNotFound(readOnly=False)
        assert target.from_dict(self.systemComponentNotFound.to_dict()) == True
        assert target == self.systemComponentNotFound

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentNotFound.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentNotFound.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentNotFound)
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
        assert self.systemComponentNotFound.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentNotFound.uuid == "restored-uuid"
        assert self.systemComponentNotFound.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentNotFound.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentNotFound.checksum
        assert self.systemComponentNotFound.restore_identity({}) == False
        assert self.systemComponentNotFound.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentNotFound.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentNotFound.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentNotFound.clone()
            assert clone.uuid != self.systemComponentNotFound.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentNotFound.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentNotFound = self.build_systemComponentNotFound(readOnly=True)
        assert lockedSystemComponentNotFound.unlock() == True
        assert lockedSystemComponentNotFound.instanceVersion == 2
        assert lockedSystemComponentNotFound.unlock() == False
        assert lockedSystemComponentNotFound.instanceVersion == 2
