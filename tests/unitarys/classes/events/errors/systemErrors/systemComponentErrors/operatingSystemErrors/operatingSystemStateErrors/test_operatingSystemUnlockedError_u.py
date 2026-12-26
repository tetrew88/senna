"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemUnlockedError import *

class Test_operatingSystemUnlockedError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemUnlockedError

            attribute:
                operatingSystemUnlockedError: class to test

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

    def build_operatingSystemUnlockedError(self, readOnly: bool = False):
        return OperatingSystemUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemUnlockedError",
            event="operating system unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUnlockedError",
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
            self.operatingSystemUnlockedError = self.build_operatingSystemUnlockedError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemUnlockedError, OperatingSystemUnlockedError)
        assert isinstance(self.operatingSystemUnlockedError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemUnlockedError, OperatingSystemError)
        assert isinstance(self.operatingSystemUnlockedError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemUnlockedError, SystemComponentUnlockedError)
        assert isinstance(self.operatingSystemUnlockedError, SystemComponentStateError)
        assert isinstance(self.operatingSystemUnlockedError, SystemComponentError)
        assert isinstance(self.operatingSystemUnlockedError, SystemComponentEvent)
        assert isinstance(self.operatingSystemUnlockedError, ClassStateError)
        assert isinstance(self.operatingSystemUnlockedError, ClassStateEvent)
        assert isinstance(self.operatingSystemUnlockedError, ClassError)
        assert isinstance(self.operatingSystemUnlockedError, ClassEvent)
        assert isinstance(self.operatingSystemUnlockedError, Error)
        assert isinstance(self.operatingSystemUnlockedError, Event)
        assert isinstance(self.operatingSystemUnlockedError, MainClass)
        assert isinstance(self.operatingSystemUnlockedError, Exception)

        assert self.operatingSystemUnlockedError.id == 1
        assert self.operatingSystemUnlockedError.stateName == "readOnly"
        assert self.operatingSystemUnlockedError.oldState == "False"
        assert self.operatingSystemUnlockedError.newState == "True"
        assert self.operatingSystemUnlockedError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemUnlockedError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemUnlockedError.targetComponentName == "test component"
        assert self.operatingSystemUnlockedError.targetComponentType == "graphicCard"
        assert self.operatingSystemUnlockedError.targetSystemId == 7
        assert self.operatingSystemUnlockedError.targetId == 42
        assert self.operatingSystemUnlockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemUnlockedError.targetClassName == "TestTarget"
        assert self.operatingSystemUnlockedError.targetClassId == 10
        assert self.operatingSystemUnlockedError.targetClassCode == 256
        assert self.operatingSystemUnlockedError.eventType == "operatingSystemUnlockedError"
        assert self.operatingSystemUnlockedError.event == "operating system unlocked error"
        assert self.operatingSystemUnlockedError.classType == "OperatingSystemUnlockedError"
        assert self.operatingSystemUnlockedError.className == "OperatingSystemUnlockedError"
        assert self.operatingSystemUnlockedError.isConform == True

    def test_creation(self):
        defaultOperatingSystemUnlockedError = OperatingSystemUnlockedError()
        assert defaultOperatingSystemUnlockedError.id == 0
        assert defaultOperatingSystemUnlockedError.readOnly == True
        assert defaultOperatingSystemUnlockedError.stateName == "readOnly"
        assert defaultOperatingSystemUnlockedError.oldState == "False"
        assert defaultOperatingSystemUnlockedError.newState == "True"
        assert defaultOperatingSystemUnlockedError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemUnlockedError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemUnlockedError.targetComponentName == ""
        assert defaultOperatingSystemUnlockedError.targetComponentType == ""
        assert defaultOperatingSystemUnlockedError.targetSystemId == 0
        assert defaultOperatingSystemUnlockedError.targetId == 0
        assert defaultOperatingSystemUnlockedError.targetClassUuid == ""
        assert defaultOperatingSystemUnlockedError.targetClassName == ""
        assert defaultOperatingSystemUnlockedError.targetClassId == 0
        assert defaultOperatingSystemUnlockedError.targetClassCode == 0
        assert defaultOperatingSystemUnlockedError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemUnlockedError.event == "operating system unlocked error"
        assert defaultOperatingSystemUnlockedError.eventCode == 409
        assert defaultOperatingSystemUnlockedError.eventLevel == 2
        assert defaultOperatingSystemUnlockedError.classType == "OperatingSystemUnlockedError"
        assert defaultOperatingSystemUnlockedError.className == "OperatingSystemUnlockedError"
        assert defaultOperatingSystemUnlockedError.isConform == True

        with self.assertRaises(OperatingSystemUnlockedError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(Error):
            raise defaultOperatingSystemUnlockedError
        with self.assertRaises(Event):
            raise defaultOperatingSystemUnlockedError

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                OperatingSystemUnlockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemUnlockedError.to_dict()
        createdOperatingSystemUnlockedError = OperatingSystemUnlockedError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemUnlockedError, OperatingSystemUnlockedError)
        assert createdOperatingSystemUnlockedError == self.operatingSystemUnlockedError
        assert createdOperatingSystemUnlockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnlockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemUnlockedError = OperatingSystemUnlockedError.__init_from_json__(self.operatingSystemUnlockedError.to_json())
        assert isinstance(createdOperatingSystemUnlockedError, OperatingSystemUnlockedError)
        assert createdOperatingSystemUnlockedError == self.operatingSystemUnlockedError

        with self.assertRaises(TypeError):
            OperatingSystemUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnlockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemUnlockedError = OperatingSystemUnlockedError.__init_from_bytes__(self.operatingSystemUnlockedError.to_bytes())
        assert isinstance(createdOperatingSystemUnlockedError, OperatingSystemUnlockedError)
        assert createdOperatingSystemUnlockedError == self.operatingSystemUnlockedError

        with self.assertRaises(TypeError):
            OperatingSystemUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnlockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemUnlockedError, attributeName, newValue)
            assert getattr(self.operatingSystemUnlockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemUnlockedError, attributeName, badValue)
            assert getattr(self.operatingSystemUnlockedError, attributeName) == newValue

            self.operatingSystemUnlockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemUnlockedError, attributeName, newValue)
            self.operatingSystemUnlockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemUnlockedError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemUnlockedError, attributeName)
            setattr(self.operatingSystemUnlockedError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemUnlockedError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemUnlockedError.check_attributes_conformity() == False
            assert self.operatingSystemUnlockedError.isConform == False
            assert str(self.operatingSystemUnlockedError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemUnlockedError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemUnlockedError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemUnlockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemUnlockedError.set_target_from_instance(source) == True
        assert self.operatingSystemUnlockedError.targetId == 55
        assert self.operatingSystemUnlockedError.targetClassUuid == source.uuid
        assert self.operatingSystemUnlockedError.targetClassName == source.className
        assert self.operatingSystemUnlockedError.targetClassId == 12
        assert self.operatingSystemUnlockedError.targetClassCode == 0x120
        assert self.operatingSystemUnlockedError.targetComponentName == source.componentName
        assert self.operatingSystemUnlockedError.targetComponentType == source.componentType
        assert self.operatingSystemUnlockedError.targetSystemId == source.systemId
        assert self.operatingSystemUnlockedError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnlockedError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUnlockedError.set_target_from_instance(badSource) == False
        assert self.operatingSystemUnlockedError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUnlockedError.set_target_from_instance(source) == False

        self.operatingSystemUnlockedError.lock()
        assert self.operatingSystemUnlockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemUnlockedError.set_target_from_component(source) == True
        assert self.operatingSystemUnlockedError.targetId == 55
        assert self.operatingSystemUnlockedError.targetClassUuid == source.uuid
        assert self.operatingSystemUnlockedError.targetClassName == source.className
        assert self.operatingSystemUnlockedError.targetClassId == 12
        assert self.operatingSystemUnlockedError.targetClassCode == 0x120
        assert self.operatingSystemUnlockedError.targetComponentName == source.componentName
        assert self.operatingSystemUnlockedError.targetComponentType == source.componentType
        assert self.operatingSystemUnlockedError.targetSystemId == source.systemId
        assert self.operatingSystemUnlockedError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnlockedError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUnlockedError.set_target_from_component(badSource) == False
        assert self.operatingSystemUnlockedError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUnlockedError.set_target_from_component(source) == False

        self.operatingSystemUnlockedError.lock()
        assert self.operatingSystemUnlockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemUnlockedError.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.operatingSystemUnlockedError.stateName == "isActive"
        assert self.operatingSystemUnlockedError.oldState == "old"
        assert self.operatingSystemUnlockedError.newState == "new"
        assert self.operatingSystemUnlockedError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemUnlockedError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemUnlockedError.targetComponentName == "new component"
        assert self.operatingSystemUnlockedError.targetComponentType == "soundCard"
        assert self.operatingSystemUnlockedError.targetSystemId == 8
        assert self.operatingSystemUnlockedError.targetId == 43
        assert self.operatingSystemUnlockedError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemUnlockedError.targetClassName == "NewTarget"
        assert self.operatingSystemUnlockedError.targetClassId == 11
        assert self.operatingSystemUnlockedError.targetClassCode == 257
        assert self.operatingSystemUnlockedError.description == "updated"

        assert self.operatingSystemUnlockedError.update({"unknownKey": 1}) == False
        assert self.operatingSystemUnlockedError.update("not_a_dict") == False
        assert self.operatingSystemUnlockedError.update({"readOnly": True}) == True
        assert self.operatingSystemUnlockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemUnlockedError.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemUnlockedError.checksum
        assert "checksum" not in self.operatingSystemUnlockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemUnlockedError(readOnly=False)
        assert target.from_dict(self.operatingSystemUnlockedError.to_dict()) == True
        assert target == self.operatingSystemUnlockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemUnlockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemUnlockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemUnlockedError)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.operatingSystemUnlockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemUnlockedError.uuid == "restored-uuid"
        assert self.operatingSystemUnlockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemUnlockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemUnlockedError.checksum
        assert self.operatingSystemUnlockedError.restore_identity({}) == False
        assert self.operatingSystemUnlockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemUnlockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemUnlockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemUnlockedError.clone()
            assert clone.uuid != self.operatingSystemUnlockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemUnlockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemUnlockedError = self.build_operatingSystemUnlockedError(readOnly=True)
        assert lockedOperatingSystemUnlockedError.unlock() == True
        assert lockedOperatingSystemUnlockedError.instanceVersion == 2
        assert lockedOperatingSystemUnlockedError.unlock() == False
        assert lockedOperatingSystemUnlockedError.instanceVersion == 2
