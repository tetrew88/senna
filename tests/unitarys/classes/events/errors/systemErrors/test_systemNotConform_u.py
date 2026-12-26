"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemNotConform import *

class Test_systemNotConform_u(unittest.TestCase):
    """
        testing class of the SystemNotConform

            attribute:
                systemNotConform: class to test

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

    def build_systemNotConform(self, readOnly: bool = False):
        return SystemNotConform(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemNotConform",
            event="system not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemNotConform",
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
            self.systemNotConform = self.build_systemNotConform()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemNotConform, SystemNotConform)
        assert isinstance(self.systemNotConform, SystemError)
        assert isinstance(self.systemNotConform, SystemEvent)
        assert isinstance(self.systemNotConform, ClassNotConform)
        assert isinstance(self.systemNotConform, ClassError)
        assert isinstance(self.systemNotConform, ClassEvent)
        assert isinstance(self.systemNotConform, Error)
        assert isinstance(self.systemNotConform, Event)
        assert isinstance(self.systemNotConform, MainClass)
        assert isinstance(self.systemNotConform, Exception)

        assert self.systemNotConform.id == 1
        assert self.systemNotConform.targetSystemName == "office-computer"
        assert self.systemNotConform.targetSystemMachine == "AMD64"
        assert self.systemNotConform.targetSystemComponentCount == 4
        assert self.systemNotConform.targetId == 42
        assert self.systemNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.systemNotConform.targetClassName == "TestTarget"
        assert self.systemNotConform.targetClassId == 10
        assert self.systemNotConform.targetClassCode == 256
        assert self.systemNotConform.eventType == "systemNotConform"
        assert self.systemNotConform.event == "system not conform"
        assert self.systemNotConform.classType == "SystemNotConform"
        assert self.systemNotConform.className == "SystemNotConform"
        assert self.systemNotConform.isConform == True

    def test_creation(self):
        defaultSystemNotConform = SystemNotConform()
        assert defaultSystemNotConform.id == 0
        assert defaultSystemNotConform.readOnly == True
        assert defaultSystemNotConform.targetSystemName == ""
        assert defaultSystemNotConform.targetSystemMachine == ""
        assert defaultSystemNotConform.targetSystemComponentCount == 0
        assert defaultSystemNotConform.targetId == 0
        assert defaultSystemNotConform.targetClassUuid == ""
        assert defaultSystemNotConform.targetClassName == ""
        assert defaultSystemNotConform.targetClassId == 0
        assert defaultSystemNotConform.targetClassCode == 0
        assert defaultSystemNotConform.eventType == "systemError"
        assert defaultSystemNotConform.event == "system not conform"
        assert defaultSystemNotConform.eventCode == 422
        assert defaultSystemNotConform.eventLevel == 3
        assert defaultSystemNotConform.classType == "SystemNotConform"
        assert defaultSystemNotConform.className == "SystemNotConform"
        assert defaultSystemNotConform.isConform == True

        with self.assertRaises(SystemNotConform):
            raise defaultSystemNotConform
        with self.assertRaises(SystemError):
            raise defaultSystemNotConform
        with self.assertRaises(SystemEvent):
            raise defaultSystemNotConform
        with self.assertRaises(ClassNotConform):
            raise defaultSystemNotConform
        with self.assertRaises(ClassError):
            raise defaultSystemNotConform
        with self.assertRaises(ClassEvent):
            raise defaultSystemNotConform
        with self.assertRaises(Error):
            raise defaultSystemNotConform
        with self.assertRaises(Event):
            raise defaultSystemNotConform

        for attributeName, badValue in [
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
                SystemNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemNotConform.to_dict()
        createdSystemNotConform = SystemNotConform.__init_from_dict__(validDict)
        assert isinstance(createdSystemNotConform, SystemNotConform)
        assert createdSystemNotConform == self.systemNotConform
        assert createdSystemNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemNotConform = SystemNotConform.__init_from_json__(self.systemNotConform.to_json())
        assert isinstance(createdSystemNotConform, SystemNotConform)
        assert createdSystemNotConform == self.systemNotConform

        with self.assertRaises(TypeError):
            SystemNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemNotConform = SystemNotConform.__init_from_bytes__(self.systemNotConform.to_bytes())
        assert isinstance(createdSystemNotConform, SystemNotConform)
        assert createdSystemNotConform == self.systemNotConform

        with self.assertRaises(TypeError):
            SystemNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemNotConform, attributeName, newValue)
            assert getattr(self.systemNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemNotConform, attributeName, badValue)
            assert getattr(self.systemNotConform, attributeName) == newValue

            self.systemNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemNotConform, attributeName, newValue)
            self.systemNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemNotConform, attributeName)
            setattr(self.systemNotConform, f"_{attributeName}", badValue)
            assert getattr(self.systemNotConform, f"check_{attributeName}_conformity")() == False
            assert self.systemNotConform.check_attributes_conformity() == False
            assert self.systemNotConform.isConform == False
            assert str(self.systemNotConform) == NOT_CONFORM_TEXT

            setattr(self.systemNotConform, f"_{attributeName}", value)
            assert getattr(self.systemNotConform, f"check_{attributeName}_conformity")() == True
            assert self.systemNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemNotConform.set_target_from_instance(source) == True
        assert self.systemNotConform.targetId == 55
        assert self.systemNotConform.targetClassUuid == source.uuid
        assert self.systemNotConform.targetClassName == source.className
        assert self.systemNotConform.targetClassId == 12
        assert self.systemNotConform.targetClassCode == 0x120
        assert self.systemNotConform.targetSystemName == source.systemName
        assert self.systemNotConform.targetSystemMachine == source.systemMachine
        assert self.systemNotConform.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemNotConform.set_target_from_instance(badSource) == False
        assert self.systemNotConform.targetId == 55

        source._systemName = 123
        assert self.systemNotConform.set_target_from_instance(source) == False

        self.systemNotConform.lock()
        assert self.systemNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemNotConform.set_target_from_system(source) == True
        assert self.systemNotConform.targetId == 55
        assert self.systemNotConform.targetClassUuid == source.uuid
        assert self.systemNotConform.targetClassName == source.className
        assert self.systemNotConform.targetClassId == 12
        assert self.systemNotConform.targetClassCode == 0x120
        assert self.systemNotConform.targetSystemName == source.systemName
        assert self.systemNotConform.targetSystemMachine == source.systemMachine
        assert self.systemNotConform.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemNotConform.set_target_from_system(badSource) == False
        assert self.systemNotConform.targetId == 55

        source._systemName = 123
        assert self.systemNotConform.set_target_from_system(source) == False

        self.systemNotConform.lock()
        assert self.systemNotConform.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemNotConform.update({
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
        assert self.systemNotConform.targetSystemName == "new-computer"
        assert self.systemNotConform.targetSystemMachine == "arm64"
        assert self.systemNotConform.targetSystemComponentCount == 5
        assert self.systemNotConform.targetId == 43
        assert self.systemNotConform.targetClassUuid == "new-target-uuid"
        assert self.systemNotConform.targetClassName == "NewTarget"
        assert self.systemNotConform.targetClassId == 11
        assert self.systemNotConform.targetClassCode == 257
        assert self.systemNotConform.description == "updated"

        assert self.systemNotConform.update({"unknownKey": 1}) == False
        assert self.systemNotConform.update("not_a_dict") == False
        assert self.systemNotConform.update({"readOnly": True}) == True
        assert self.systemNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemNotConform.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemNotConform.checksum
        assert "checksum" not in self.systemNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemNotConform(readOnly=False)
        assert target.from_dict(self.systemNotConform.to_dict()) == True
        assert target == self.systemNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemNotConform)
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
        assert self.systemNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemNotConform.uuid == "restored-uuid"
        assert self.systemNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemNotConform.checksum
        assert self.systemNotConform.restore_identity({}) == False
        assert self.systemNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemNotConform.clone()
            assert clone.uuid != self.systemNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemNotConform = self.build_systemNotConform(readOnly=True)
        assert lockedSystemNotConform.unlock() == True
        assert lockedSystemNotConform.instanceVersion == 2
        assert lockedSystemNotConform.unlock() == False
        assert lockedSystemNotConform.instanceVersion == 2
