"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAttributeNotConform import *

class Test_systemAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the SystemAttributeNotConform

            attribute:
                systemAttributeNotConform: class to test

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

    def build_systemAttributeNotConform(self, readOnly: bool = False):
        return SystemAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemAttributeNotConform",
            event="system attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAttributeNotConform",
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
            self.systemAttributeNotConform = self.build_systemAttributeNotConform()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemAttributeNotConform, SystemAttributeNotConform)
        assert isinstance(self.systemAttributeNotConform, SystemError)
        assert isinstance(self.systemAttributeNotConform, SystemEvent)
        assert isinstance(self.systemAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.systemAttributeNotConform, ClassError)
        assert isinstance(self.systemAttributeNotConform, ClassEvent)
        assert isinstance(self.systemAttributeNotConform, Error)
        assert isinstance(self.systemAttributeNotConform, Event)
        assert isinstance(self.systemAttributeNotConform, MainClass)
        assert isinstance(self.systemAttributeNotConform, Exception)

        assert self.systemAttributeNotConform.id == 1
        assert self.systemAttributeNotConform.attributeName == "description"
        assert self.systemAttributeNotConform.expectedType == "str"
        assert self.systemAttributeNotConform.targetSystemName == "office-computer"
        assert self.systemAttributeNotConform.targetSystemMachine == "AMD64"
        assert self.systemAttributeNotConform.targetSystemComponentCount == 4
        assert self.systemAttributeNotConform.targetId == 42
        assert self.systemAttributeNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.systemAttributeNotConform.targetClassName == "TestTarget"
        assert self.systemAttributeNotConform.targetClassId == 10
        assert self.systemAttributeNotConform.targetClassCode == 256
        assert self.systemAttributeNotConform.eventType == "systemAttributeNotConform"
        assert self.systemAttributeNotConform.event == "system attribute not conform"
        assert self.systemAttributeNotConform.classType == "SystemAttributeNotConform"
        assert self.systemAttributeNotConform.className == "SystemAttributeNotConform"
        assert self.systemAttributeNotConform.isConform == True

    def test_creation(self):
        defaultSystemAttributeNotConform = SystemAttributeNotConform()
        assert defaultSystemAttributeNotConform.id == 0
        assert defaultSystemAttributeNotConform.readOnly == True
        assert defaultSystemAttributeNotConform.attributeName == ""
        assert defaultSystemAttributeNotConform.expectedType == ""
        assert defaultSystemAttributeNotConform.targetSystemName == ""
        assert defaultSystemAttributeNotConform.targetSystemMachine == ""
        assert defaultSystemAttributeNotConform.targetSystemComponentCount == 0
        assert defaultSystemAttributeNotConform.targetId == 0
        assert defaultSystemAttributeNotConform.targetClassUuid == ""
        assert defaultSystemAttributeNotConform.targetClassName == ""
        assert defaultSystemAttributeNotConform.targetClassId == 0
        assert defaultSystemAttributeNotConform.targetClassCode == 0
        assert defaultSystemAttributeNotConform.eventType == "systemError"
        assert defaultSystemAttributeNotConform.event == "system attribute not conform"
        assert defaultSystemAttributeNotConform.eventCode == 422
        assert defaultSystemAttributeNotConform.eventLevel == 2
        assert defaultSystemAttributeNotConform.classType == "SystemAttributeNotConform"
        assert defaultSystemAttributeNotConform.className == "SystemAttributeNotConform"
        assert defaultSystemAttributeNotConform.isConform == True

        with self.assertRaises(SystemAttributeNotConform):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(SystemError):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(SystemEvent):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(ClassError):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(Error):
            raise defaultSystemAttributeNotConform
        with self.assertRaises(Event):
            raise defaultSystemAttributeNotConform

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
                SystemAttributeNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemAttributeNotConform.to_dict()
        createdSystemAttributeNotConform = SystemAttributeNotConform.__init_from_dict__(validDict)
        assert isinstance(createdSystemAttributeNotConform, SystemAttributeNotConform)
        assert createdSystemAttributeNotConform == self.systemAttributeNotConform
        assert createdSystemAttributeNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemAttributeNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemAttributeNotConform = SystemAttributeNotConform.__init_from_json__(self.systemAttributeNotConform.to_json())
        assert isinstance(createdSystemAttributeNotConform, SystemAttributeNotConform)
        assert createdSystemAttributeNotConform == self.systemAttributeNotConform

        with self.assertRaises(TypeError):
            SystemAttributeNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemAttributeNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemAttributeNotConform = SystemAttributeNotConform.__init_from_bytes__(self.systemAttributeNotConform.to_bytes())
        assert isinstance(createdSystemAttributeNotConform, SystemAttributeNotConform)
        assert createdSystemAttributeNotConform == self.systemAttributeNotConform

        with self.assertRaises(TypeError):
            SystemAttributeNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemAttributeNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("attributeName", "tags", 123),
            ("expectedType", "list", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemAttributeNotConform, attributeName, newValue)
            assert getattr(self.systemAttributeNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemAttributeNotConform, attributeName, badValue)
            assert getattr(self.systemAttributeNotConform, attributeName) == newValue

            self.systemAttributeNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemAttributeNotConform, attributeName, newValue)
            self.systemAttributeNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemAttributeNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemAttributeNotConform, attributeName)
            setattr(self.systemAttributeNotConform, f"_{attributeName}", badValue)
            assert getattr(self.systemAttributeNotConform, f"check_{attributeName}_conformity")() == False
            assert self.systemAttributeNotConform.check_attributes_conformity() == False
            assert self.systemAttributeNotConform.isConform == False
            assert str(self.systemAttributeNotConform) == NOT_CONFORM_TEXT

            setattr(self.systemAttributeNotConform, f"_{attributeName}", value)
            assert getattr(self.systemAttributeNotConform, f"check_{attributeName}_conformity")() == True
            assert self.systemAttributeNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemAttributeNotConform.set_target_from_instance(source) == True
        assert self.systemAttributeNotConform.targetId == 55
        assert self.systemAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemAttributeNotConform.targetClassName == source.className
        assert self.systemAttributeNotConform.targetClassId == 12
        assert self.systemAttributeNotConform.targetClassCode == 0x120
        assert self.systemAttributeNotConform.targetSystemName == source.systemName
        assert self.systemAttributeNotConform.targetSystemMachine == source.systemMachine
        assert self.systemAttributeNotConform.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAttributeNotConform.set_target_from_instance(badSource) == False
        assert self.systemAttributeNotConform.targetId == 55

        source._systemName = 123
        assert self.systemAttributeNotConform.set_target_from_instance(source) == False

        self.systemAttributeNotConform.lock()
        assert self.systemAttributeNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemAttributeNotConform.set_target_from_system(source) == True
        assert self.systemAttributeNotConform.targetId == 55
        assert self.systemAttributeNotConform.targetClassUuid == source.uuid
        assert self.systemAttributeNotConform.targetClassName == source.className
        assert self.systemAttributeNotConform.targetClassId == 12
        assert self.systemAttributeNotConform.targetClassCode == 0x120
        assert self.systemAttributeNotConform.targetSystemName == source.systemName
        assert self.systemAttributeNotConform.targetSystemMachine == source.systemMachine
        assert self.systemAttributeNotConform.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAttributeNotConform.set_target_from_system(badSource) == False
        assert self.systemAttributeNotConform.targetId == 55

        source._systemName = 123
        assert self.systemAttributeNotConform.set_target_from_system(source) == False

        self.systemAttributeNotConform.lock()
        assert self.systemAttributeNotConform.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemAttributeNotConform.update({
            "attributeName": "tags",
            "expectedType": "list",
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
        assert self.systemAttributeNotConform.attributeName == "tags"
        assert self.systemAttributeNotConform.expectedType == "list"
        assert self.systemAttributeNotConform.targetSystemName == "new-computer"
        assert self.systemAttributeNotConform.targetSystemMachine == "arm64"
        assert self.systemAttributeNotConform.targetSystemComponentCount == 5
        assert self.systemAttributeNotConform.targetId == 43
        assert self.systemAttributeNotConform.targetClassUuid == "new-target-uuid"
        assert self.systemAttributeNotConform.targetClassName == "NewTarget"
        assert self.systemAttributeNotConform.targetClassId == 11
        assert self.systemAttributeNotConform.targetClassCode == 257
        assert self.systemAttributeNotConform.description == "updated"

        assert self.systemAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.systemAttributeNotConform.update("not_a_dict") == False
        assert self.systemAttributeNotConform.update({"readOnly": True}) == True
        assert self.systemAttributeNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemAttributeNotConform.to_dict()
        assert data["attributeName"] == "description"
        assert data["expectedType"] == "str"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemAttributeNotConform.checksum
        assert "checksum" not in self.systemAttributeNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemAttributeNotConform(readOnly=False)
        assert target.from_dict(self.systemAttributeNotConform.to_dict()) == True
        assert target == self.systemAttributeNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemAttributeNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemAttributeNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemAttributeNotConform)
        assert "attributeName: description" in text
        assert "expectedType: str" in text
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
        assert self.systemAttributeNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemAttributeNotConform.uuid == "restored-uuid"
        assert self.systemAttributeNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemAttributeNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemAttributeNotConform.checksum
        assert self.systemAttributeNotConform.restore_identity({}) == False
        assert self.systemAttributeNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemAttributeNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemAttributeNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemAttributeNotConform.clone()
            assert clone.uuid != self.systemAttributeNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemAttributeNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemAttributeNotConform = self.build_systemAttributeNotConform(readOnly=True)
        assert lockedSystemAttributeNotConform.unlock() == True
        assert lockedSystemAttributeNotConform.instanceVersion == 2
        assert lockedSystemAttributeNotConform.unlock() == False
        assert lockedSystemAttributeNotConform.instanceVersion == 2
