"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemLockedError import *

class Test_operatingSystemLockedError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemLockedError

            attribute:
                operatingSystemLockedError: class to test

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

    def build_operatingSystemLockedError(self, readOnly: bool = False):
        return OperatingSystemLockedError(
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
            eventType="operatingSystemLockedError",
            event="operating system locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLockedError",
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
            self.operatingSystemLockedError = self.build_operatingSystemLockedError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemLockedError, OperatingSystemLockedError)
        assert isinstance(self.operatingSystemLockedError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemLockedError, OperatingSystemError)
        assert isinstance(self.operatingSystemLockedError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemLockedError, SystemComponentLockedError)
        assert isinstance(self.operatingSystemLockedError, SystemComponentStateError)
        assert isinstance(self.operatingSystemLockedError, SystemComponentError)
        assert isinstance(self.operatingSystemLockedError, SystemComponentEvent)
        assert isinstance(self.operatingSystemLockedError, ClassStateError)
        assert isinstance(self.operatingSystemLockedError, ClassStateEvent)
        assert isinstance(self.operatingSystemLockedError, ClassError)
        assert isinstance(self.operatingSystemLockedError, ClassEvent)
        assert isinstance(self.operatingSystemLockedError, Error)
        assert isinstance(self.operatingSystemLockedError, Event)
        assert isinstance(self.operatingSystemLockedError, MainClass)
        assert isinstance(self.operatingSystemLockedError, Exception)

        assert self.operatingSystemLockedError.id == 1
        assert self.operatingSystemLockedError.stateName == "readOnly"
        assert self.operatingSystemLockedError.oldState == "False"
        assert self.operatingSystemLockedError.newState == "True"
        assert self.operatingSystemLockedError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemLockedError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemLockedError.targetComponentName == "test component"
        assert self.operatingSystemLockedError.targetComponentType == "graphicCard"
        assert self.operatingSystemLockedError.targetSystemId == 7
        assert self.operatingSystemLockedError.targetId == 42
        assert self.operatingSystemLockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemLockedError.targetClassName == "TestTarget"
        assert self.operatingSystemLockedError.targetClassId == 10
        assert self.operatingSystemLockedError.targetClassCode == 256
        assert self.operatingSystemLockedError.eventType == "operatingSystemLockedError"
        assert self.operatingSystemLockedError.event == "operating system locked error"
        assert self.operatingSystemLockedError.classType == "OperatingSystemLockedError"
        assert self.operatingSystemLockedError.className == "OperatingSystemLockedError"
        assert self.operatingSystemLockedError.isConform == True

    def test_creation(self):
        defaultOperatingSystemLockedError = OperatingSystemLockedError()
        assert defaultOperatingSystemLockedError.id == 0
        assert defaultOperatingSystemLockedError.readOnly == True
        assert defaultOperatingSystemLockedError.stateName == "readOnly"
        assert defaultOperatingSystemLockedError.oldState == "True"
        assert defaultOperatingSystemLockedError.newState == "False"
        assert defaultOperatingSystemLockedError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemLockedError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemLockedError.targetComponentName == ""
        assert defaultOperatingSystemLockedError.targetComponentType == ""
        assert defaultOperatingSystemLockedError.targetSystemId == 0
        assert defaultOperatingSystemLockedError.targetId == 0
        assert defaultOperatingSystemLockedError.targetClassUuid == ""
        assert defaultOperatingSystemLockedError.targetClassName == ""
        assert defaultOperatingSystemLockedError.targetClassId == 0
        assert defaultOperatingSystemLockedError.targetClassCode == 0
        assert defaultOperatingSystemLockedError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemLockedError.event == "operating system locked error"
        assert defaultOperatingSystemLockedError.eventCode == 423
        assert defaultOperatingSystemLockedError.eventLevel == 2
        assert defaultOperatingSystemLockedError.classType == "OperatingSystemLockedError"
        assert defaultOperatingSystemLockedError.className == "OperatingSystemLockedError"
        assert defaultOperatingSystemLockedError.isConform == True

        with self.assertRaises(OperatingSystemLockedError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(SystemComponentLockedError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(Error):
            raise defaultOperatingSystemLockedError
        with self.assertRaises(Event):
            raise defaultOperatingSystemLockedError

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
                OperatingSystemLockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemLockedError.to_dict()
        createdOperatingSystemLockedError = OperatingSystemLockedError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemLockedError, OperatingSystemLockedError)
        assert createdOperatingSystemLockedError == self.operatingSystemLockedError
        assert createdOperatingSystemLockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemLockedError = OperatingSystemLockedError.__init_from_json__(self.operatingSystemLockedError.to_json())
        assert isinstance(createdOperatingSystemLockedError, OperatingSystemLockedError)
        assert createdOperatingSystemLockedError == self.operatingSystemLockedError

        with self.assertRaises(TypeError):
            OperatingSystemLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemLockedError = OperatingSystemLockedError.__init_from_bytes__(self.operatingSystemLockedError.to_bytes())
        assert isinstance(createdOperatingSystemLockedError, OperatingSystemLockedError)
        assert createdOperatingSystemLockedError == self.operatingSystemLockedError

        with self.assertRaises(TypeError):
            OperatingSystemLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemLockedError, attributeName, newValue)
            assert getattr(self.operatingSystemLockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemLockedError, attributeName, badValue)
            assert getattr(self.operatingSystemLockedError, attributeName) == newValue

            self.operatingSystemLockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemLockedError, attributeName, newValue)
            self.operatingSystemLockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemLockedError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemLockedError, attributeName)
            setattr(self.operatingSystemLockedError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemLockedError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemLockedError.check_attributes_conformity() == False
            assert self.operatingSystemLockedError.isConform == False
            assert str(self.operatingSystemLockedError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemLockedError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemLockedError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemLockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemLockedError.set_target_from_instance(source) == True
        assert self.operatingSystemLockedError.targetId == 55
        assert self.operatingSystemLockedError.targetClassUuid == source.uuid
        assert self.operatingSystemLockedError.targetClassName == source.className
        assert self.operatingSystemLockedError.targetClassId == 12
        assert self.operatingSystemLockedError.targetClassCode == 0x120
        assert self.operatingSystemLockedError.targetComponentName == source.componentName
        assert self.operatingSystemLockedError.targetComponentType == source.componentType
        assert self.operatingSystemLockedError.targetSystemId == source.systemId
        assert self.operatingSystemLockedError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLockedError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLockedError.set_target_from_instance(badSource) == False
        assert self.operatingSystemLockedError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLockedError.set_target_from_instance(source) == False

        self.operatingSystemLockedError.lock()
        assert self.operatingSystemLockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemLockedError.set_target_from_component(source) == True
        assert self.operatingSystemLockedError.targetId == 55
        assert self.operatingSystemLockedError.targetClassUuid == source.uuid
        assert self.operatingSystemLockedError.targetClassName == source.className
        assert self.operatingSystemLockedError.targetClassId == 12
        assert self.operatingSystemLockedError.targetClassCode == 0x120
        assert self.operatingSystemLockedError.targetComponentName == source.componentName
        assert self.operatingSystemLockedError.targetComponentType == source.componentType
        assert self.operatingSystemLockedError.targetSystemId == source.systemId
        assert self.operatingSystemLockedError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLockedError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLockedError.set_target_from_component(badSource) == False
        assert self.operatingSystemLockedError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLockedError.set_target_from_component(source) == False

        self.operatingSystemLockedError.lock()
        assert self.operatingSystemLockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemLockedError.update({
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
        assert self.operatingSystemLockedError.stateName == "isActive"
        assert self.operatingSystemLockedError.oldState == "old"
        assert self.operatingSystemLockedError.newState == "new"
        assert self.operatingSystemLockedError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemLockedError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemLockedError.targetComponentName == "new component"
        assert self.operatingSystemLockedError.targetComponentType == "soundCard"
        assert self.operatingSystemLockedError.targetSystemId == 8
        assert self.operatingSystemLockedError.targetId == 43
        assert self.operatingSystemLockedError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemLockedError.targetClassName == "NewTarget"
        assert self.operatingSystemLockedError.targetClassId == 11
        assert self.operatingSystemLockedError.targetClassCode == 257
        assert self.operatingSystemLockedError.description == "updated"

        assert self.operatingSystemLockedError.update({"unknownKey": 1}) == False
        assert self.operatingSystemLockedError.update("not_a_dict") == False
        assert self.operatingSystemLockedError.update({"readOnly": True}) == True
        assert self.operatingSystemLockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemLockedError.to_dict()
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
        assert data["checksum"] == self.operatingSystemLockedError.checksum
        assert "checksum" not in self.operatingSystemLockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemLockedError(readOnly=False)
        assert target.from_dict(self.operatingSystemLockedError.to_dict()) == True
        assert target == self.operatingSystemLockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemLockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemLockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemLockedError)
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
        assert self.operatingSystemLockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemLockedError.uuid == "restored-uuid"
        assert self.operatingSystemLockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemLockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemLockedError.checksum
        assert self.operatingSystemLockedError.restore_identity({}) == False
        assert self.operatingSystemLockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemLockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemLockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemLockedError.clone()
            assert clone.uuid != self.operatingSystemLockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemLockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemLockedError = self.build_operatingSystemLockedError(readOnly=True)
        assert lockedOperatingSystemLockedError.unlock() == True
        assert lockedOperatingSystemLockedError.instanceVersion == 2
        assert lockedOperatingSystemLockedError.unlock() == False
        assert lockedOperatingSystemLockedError.instanceVersion == 2
