"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.systemTagsError import *

class Test_systemTagsError_u(unittest.TestCase):
    """
        testing class of the SystemTagsError

            attribute:
                systemTagsError: class to test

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

    def build_systemTagsError(self, readOnly: bool = False):
        return SystemTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTagsError",
            event="system tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagsError",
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
            self.systemTagsError = self.build_systemTagsError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemTagsError, SystemTagsError)
        assert isinstance(self.systemTagsError, SystemError)
        assert isinstance(self.systemTagsError, SystemEvent)
        assert isinstance(self.systemTagsError, ClassTagsError)
        assert isinstance(self.systemTagsError, ClassTagsEvent)
        assert isinstance(self.systemTagsError, ClassError)
        assert isinstance(self.systemTagsError, ClassEvent)
        assert isinstance(self.systemTagsError, Error)
        assert isinstance(self.systemTagsError, Event)
        assert isinstance(self.systemTagsError, MainClass)
        assert isinstance(self.systemTagsError, Exception)

        assert self.systemTagsError.id == 1
        assert self.systemTagsError.tagAction == "added"
        assert self.systemTagsError.targetTag == "office"
        assert self.systemTagsError.targetSystemName == "office-computer"
        assert self.systemTagsError.targetSystemMachine == "AMD64"
        assert self.systemTagsError.targetSystemComponentCount == 4
        assert self.systemTagsError.targetId == 42
        assert self.systemTagsError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemTagsError.targetClassName == "TestTarget"
        assert self.systemTagsError.targetClassId == 10
        assert self.systemTagsError.targetClassCode == 256
        assert self.systemTagsError.eventType == "systemTagsError"
        assert self.systemTagsError.event == "system tags error"
        assert self.systemTagsError.classType == "SystemTagsError"
        assert self.systemTagsError.className == "SystemTagsError"
        assert self.systemTagsError.isConform == True

    def test_creation(self):
        defaultSystemTagsError = SystemTagsError()
        assert defaultSystemTagsError.id == 0
        assert defaultSystemTagsError.readOnly == True
        assert defaultSystemTagsError.tagAction == ""
        assert defaultSystemTagsError.targetTag == ""
        assert defaultSystemTagsError.targetSystemName == ""
        assert defaultSystemTagsError.targetSystemMachine == ""
        assert defaultSystemTagsError.targetSystemComponentCount == 0
        assert defaultSystemTagsError.targetId == 0
        assert defaultSystemTagsError.targetClassUuid == ""
        assert defaultSystemTagsError.targetClassName == ""
        assert defaultSystemTagsError.targetClassId == 0
        assert defaultSystemTagsError.targetClassCode == 0
        assert defaultSystemTagsError.eventType == "systemTagsError"
        assert defaultSystemTagsError.event == "system tags error"
        assert defaultSystemTagsError.eventCode == 500
        assert defaultSystemTagsError.eventLevel == 2
        assert defaultSystemTagsError.classType == "SystemTagsError"
        assert defaultSystemTagsError.className == "SystemTagsError"
        assert defaultSystemTagsError.isConform == True

        with self.assertRaises(SystemTagsError):
            raise defaultSystemTagsError
        with self.assertRaises(SystemError):
            raise defaultSystemTagsError
        with self.assertRaises(SystemEvent):
            raise defaultSystemTagsError
        with self.assertRaises(ClassTagsError):
            raise defaultSystemTagsError
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemTagsError
        with self.assertRaises(ClassError):
            raise defaultSystemTagsError
        with self.assertRaises(ClassEvent):
            raise defaultSystemTagsError
        with self.assertRaises(Error):
            raise defaultSystemTagsError
        with self.assertRaises(Event):
            raise defaultSystemTagsError

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                SystemTagsError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemTagsError.to_dict()
        createdSystemTagsError = SystemTagsError.__init_from_dict__(validDict)
        assert isinstance(createdSystemTagsError, SystemTagsError)
        assert createdSystemTagsError == self.systemTagsError
        assert createdSystemTagsError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTagsError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemTagsError = SystemTagsError.__init_from_json__(self.systemTagsError.to_json())
        assert isinstance(createdSystemTagsError, SystemTagsError)
        assert createdSystemTagsError == self.systemTagsError

        with self.assertRaises(TypeError):
            SystemTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemTagsError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemTagsError = SystemTagsError.__init_from_bytes__(self.systemTagsError.to_bytes())
        assert isinstance(createdSystemTagsError, SystemTagsError)
        assert createdSystemTagsError == self.systemTagsError

        with self.assertRaises(TypeError):
            SystemTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemTagsError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemTagsError, attributeName, newValue)
            assert getattr(self.systemTagsError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemTagsError, attributeName, badValue)
            assert getattr(self.systemTagsError, attributeName) == newValue

            self.systemTagsError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemTagsError, attributeName, newValue)
            self.systemTagsError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemTagsError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemTagsError, attributeName)
            setattr(self.systemTagsError, f"_{attributeName}", badValue)
            assert getattr(self.systemTagsError, f"check_{attributeName}_conformity")() == False
            assert self.systemTagsError.check_attributes_conformity() == False
            assert self.systemTagsError.isConform == False
            assert str(self.systemTagsError) == NOT_CONFORM_TEXT

            setattr(self.systemTagsError, f"_{attributeName}", value)
            assert getattr(self.systemTagsError, f"check_{attributeName}_conformity")() == True
            assert self.systemTagsError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemTagsError.set_target_from_instance(source) == True
        assert self.systemTagsError.targetId == 55
        assert self.systemTagsError.targetClassUuid == source.uuid
        assert self.systemTagsError.targetClassName == source.className
        assert self.systemTagsError.targetClassId == 12
        assert self.systemTagsError.targetClassCode == 0x120
        assert self.systemTagsError.targetSystemName == source.systemName
        assert self.systemTagsError.targetSystemMachine == source.systemMachine
        assert self.systemTagsError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagsError.set_target_from_instance(badSource) == False
        assert self.systemTagsError.targetId == 55

        source._systemName = 123
        assert self.systemTagsError.set_target_from_instance(source) == False

        self.systemTagsError.lock()
        assert self.systemTagsError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemTagsError.set_target_from_system(source) == True
        assert self.systemTagsError.targetId == 55
        assert self.systemTagsError.targetClassUuid == source.uuid
        assert self.systemTagsError.targetClassName == source.className
        assert self.systemTagsError.targetClassId == 12
        assert self.systemTagsError.targetClassCode == 0x120
        assert self.systemTagsError.targetSystemName == source.systemName
        assert self.systemTagsError.targetSystemMachine == source.systemMachine
        assert self.systemTagsError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagsError.set_target_from_system(badSource) == False
        assert self.systemTagsError.targetId == 55

        source._systemName = 123
        assert self.systemTagsError.set_target_from_system(source) == False

        self.systemTagsError.lock()
        assert self.systemTagsError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemTagsError.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.systemTagsError.tagAction == "removed"
        assert self.systemTagsError.targetTag == "home"
        assert self.systemTagsError.targetSystemName == "new-computer"
        assert self.systemTagsError.targetSystemMachine == "arm64"
        assert self.systemTagsError.targetSystemComponentCount == 5
        assert self.systemTagsError.targetId == 43
        assert self.systemTagsError.targetClassUuid == "new-target-uuid"
        assert self.systemTagsError.targetClassName == "NewTarget"
        assert self.systemTagsError.targetClassId == 11
        assert self.systemTagsError.targetClassCode == 257
        assert self.systemTagsError.description == "updated"

        assert self.systemTagsError.update({"unknownKey": 1}) == False
        assert self.systemTagsError.update("not_a_dict") == False
        assert self.systemTagsError.update({"readOnly": True}) == True
        assert self.systemTagsError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemTagsError.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemTagsError.checksum
        assert "checksum" not in self.systemTagsError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemTagsError(readOnly=False)
        assert target.from_dict(self.systemTagsError.to_dict()) == True
        assert target == self.systemTagsError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemTagsError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemTagsError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemTagsError)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.systemTagsError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemTagsError.uuid == "restored-uuid"
        assert self.systemTagsError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemTagsError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemTagsError.checksum
        assert self.systemTagsError.restore_identity({}) == False
        assert self.systemTagsError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemTagsError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemTagsError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemTagsError.clone()
            assert clone.uuid != self.systemTagsError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemTagsError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemTagsError = self.build_systemTagsError(readOnly=True)
        assert lockedSystemTagsError.unlock() == True
        assert lockedSystemTagsError.instanceVersion == 2
        assert lockedSystemTagsError.unlock() == False
        assert lockedSystemTagsError.instanceVersion == 2
