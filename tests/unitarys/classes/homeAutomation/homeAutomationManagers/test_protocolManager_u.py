"""extra import"""
import threading
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.protocolManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testProtocols import *

class Test_protocolManager_u(CommonClassTests_u, ProtocolManagersTests, unittest.TestCase):
    """
        testing class of the ProtocolManager

            heritage:
                CommonClassTests_u
                ProtocolManagersTests

            test list (in addition to the inherited tests):
                creation
                open, load_protocols, records
                set_device_manager
                get methods
                add_protocol, remove_protocol, update_protocol
                activate_protocol, disable_protocol
                start and stop
                search of new devices
                orders
                events
    """

    coreClass = ProtocolManager

    def setUp(self):
        ProtocolManagersTests.setUp(self)
        self.instance = ProtocolManager(managerName="protocols", readOnly=False)

    def test_creation(self):
        assert (self.instance.protocolsCount, self.instance.startedProtocolsCount, self.instance.get_device_manager()) == (0, 0, None)
        assert (self.instance.className, self.instance.classType, self.instance.isConform) == ("ProtocolManager", "ProtocolManager", True)
        assert "protocolsCount: 0" in str(self.instance)
        for name in ["protocolsCount", "startedProtocolsCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)
        with self.assertRaises(TypeError):
            ProtocolManager(managerName=1)
        self.instance._id = "bad"
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_records(self):
        protocol = FakeProtocol(protocolName="zwave", isActive=True)
        record = ProtocolManager.get_protocol_record(protocol)
        assert record["protocolClassName"] == "FakeProtocol"
        loadedProtocol = ProtocolManager.build_protocol(record)
        assert (type(loadedProtocol), loadedProtocol.uuid, loadedProtocol.isActive, loadedProtocol.readOnly) == (FakeProtocol, protocol.uuid, True, False)

        # the class of a mod which is not loaded, and damaged records
        for badRecord in [{**record, "protocolClassName": "UnknownProtocol"}, {**record, "uuid": "other"}, {**record, "protocolData": {}}, {}, None]:
            assert ProtocolManager.build_protocol(badRecord) is None

        protocol._protocolName = 1
        assert ProtocolManager.get_protocol_record(protocol) == ProtocolManager.get_protocol_record("bad") == {}
        assert ProtocolManager.get_protocol_classes()["FakeProtocol"] is FakeProtocol

    def test_open_and_load(self):
        storage = ElementStorage(readOnly=False)
        protocolManager = self.create_manager_with_protocol(storage)
        assert storage.save_element({**ProtocolManager.get_protocol_record(FakeProtocol(protocolName="mod")), "protocolClassName": "UnknownProtocol"}) == True
        assert storage.save_element(ProtocolManager.get_protocol_record(FakeProtocol(protocolName="zwave"))) == True

        assert protocolManager.load_protocols() == True
        assert self.get_protocol_events() == [("FailedLoadProtocol", "damaged record, or class not loaded"), ("FailedLoadProtocol", "another protocol has the same name")]
        # new instance: the old one is not followed anymore. Nothing is lost in the storage
        loadedProtocol = protocolManager.get_protocol(self.protocol.uuid)
        assert (loadedProtocol is not self.protocol, loadedProtocol.get_device_manager() is self.manager, protocolManager.protocolsCount, len(storage.read_elements())) == (True, True, 1, 3)
        assert self.protocol.emit_protocol_event("started") == True
        assert self.get_protocol_events() == []

        with mock.patch.object(ElementStorage, "read_elements", return_value=None):
            assert protocolManager.load_protocols() == False
        assert self.get_protocol_events() == [("FailedLoadProtocol", "storage not read")]
        assert protocolManager.activate_protocol(loadedProtocol.uuid) == True
        self.protocolEvents.clear()
        assert protocolManager.load_protocols() == False
        assert self.get_protocol_events() == [("FailedLoadProtocol", "protocol not stopped")]
        assert ProtocolManager(readOnly=False).load_protocols() == ProtocolManager(readOnly=False).open("bad") == False

    def test_set_device_manager(self):
        protocolManager = self.create_manager_with_protocol()
        assert self.protocol.get_device_manager() is protocolManager.get_device_manager() is self.manager
        newManager = self.create_manager()
        assert protocolManager.set_device_manager(newManager) == True
        assert self.protocol.get_device_manager() is newManager
        assert protocolManager.activate_protocol(self.protocol.uuid) == True
        assert protocolManager.set_device_manager(self.manager) == protocolManager.set_device_manager("bad") == False
        assert self.protocol.get_device_manager() is newManager

    def test_get_methods(self):
        protocolManager = self.create_manager_with_protocol()
        gpio = FakeProtocol(protocolName="GPIO", isActive=True, readOnly=False)
        assert protocolManager.add_protocol(gpio) == True
        assert protocolManager.get_protocols() == [gpio, self.protocol]
        assert (protocolManager.get_active_protocols(), protocolManager.get_started_protocols()) == ([gpio], [])
        assert protocolManager.get_protocol(self.protocol.uuid) is protocolManager.get_protocol_by_name("zwave") is protocolManager.get_device_protocol(self.lamp.uuid) is self.protocol
        assert protocolManager.get_protocol(1) is protocolManager.get_protocol("unknown") is protocolManager.get_protocol_by_name("unknown") is protocolManager.get_device_protocol("unknown") is self.instance.get_device_protocol(self.lamp.uuid) is None
        assert protocolManager.start_protocols() == True
        assert (protocolManager.get_started_protocols(), protocolManager.startedProtocolsCount) == ([gpio], 1)

    def test_add_protocol(self):
        protocolManager = self.create_protocol_manager()
        protocol = FakeProtocol(protocolName="zwave", readOnly=False)
        startedProtocol = FakeProtocol(protocolName="started", readOnly=False)
        startedProtocol._protocolStatus = "started"

        for badProtocol, reason in [("bad", "protocol not conform"), (FakeProtocol(protocolName="locked"), "protocol locked"), (FakeProtocol(readOnly=False), "protocol without name"), (startedProtocol, "protocol not stopped")]:
            assert protocolManager.add_protocol(badProtocol) == False
            assert self.get_protocol_events() == [("FailedRegisterProtocol", reason)]

        with mock.patch.object(ElementStorage, "save_element", return_value=False):
            assert protocolManager.add_protocol(protocol) == False
        assert self.get_protocol_events() == [("FailedRegisterProtocol", "protocol not saved")]

        assert protocolManager.add_protocol(protocol) == True
        assert self.protocolEvents[-1].targetProtocolName == "zwave"
        assert protocolManager.add_protocol(protocol) == protocolManager.add_protocol(FakeProtocol(protocolName="zwave", readOnly=False)) == False
        assert self.get_protocol_events() == [("ProtocolRegistered", ""), ("ProtocolAlreadyExists", ""), ("ProtocolAlreadyExists", "")]
        protocolManager.lock()
        assert protocolManager.add_protocol(FakeProtocol(protocolName="wifi", readOnly=False)) == False

        # manager without storage
        assert self.instance.add_protocol(FakeProtocol(protocolName="wifi", readOnly=False)) == False
        # without manager of the devices, it will be given later
        assert self.instance.open(ElementStorage(readOnly=False)) == True
        wifi = FakeProtocol(protocolName="wifi", readOnly=False)
        assert self.instance.add_protocol(wifi) == self.instance.activate_protocol(wifi.uuid) == True
        assert (wifi.get_device_manager(), wifi.calls) == (None, [])

    def test_remove_protocol(self):
        protocolManager = self.create_manager_with_protocol(isActive=True)
        assert protocolManager.start_protocols() == True
        self.protocolEvents.clear()
        self.protocol.hardwareAnswer = OSError("bad")
        assert protocolManager.remove_protocol(self.protocol.uuid) == False
        self.protocol.hardwareAnswer = True
        with mock.patch.object(ElementStorage, "remove_element", return_value=False):
            assert protocolManager.remove_protocol(self.protocol.uuid) == False
        assert self.get_protocol_events() == [("FailedStopProtocol", "OSError"), ("FailedUnregisterProtocol", "protocol not stopped"), ("ProtocolStopped", ""), ("FailedUnregisterProtocol", "storage not written")]
        assert protocolManager.remove_protocol(self.protocol.uuid) == True
        assert protocolManager.remove_protocol(self.protocol.uuid) == False
        assert (protocolManager.protocolsCount, self.get_protocol_events()) == (0, [("ProtocolUnregistered", ""), ("ProtocolNotFound", "")])

    def test_update_protocol(self):
        storage = ElementStorage(readOnly=False)
        protocolManager = self.create_manager_with_protocol(storage)
        assert protocolManager.add_protocol(FakeProtocol(protocolName="wifi", readOnly=False)) == True
        self.protocolEvents.clear()
        logFilePath = os.path.join(self.directory, "private.log")
        assert protocolManager.update_protocol(self.protocol.uuid, {"logFilePath": logFilePath, "protocolName": "zwave", "unknown": 1}) == True
        assert self.protocolEvents[-1].extraData == {"changedAttributes": ["logFilePath"]}
        assert storage.read_element(self.protocol.uuid)["protocolData"]["logFilePath"] == logFilePath
        self.protocolEvents.clear()

        for badData, reason in [({"protocolName": "wifi"}, "another protocol has the same name"), ({"protocolName": ""}, "protocol without name"), ({"protocolName": 1}, "TypeError"), ({"unknown": 1}, "value not conform"), ("bad", "value not conform")]:
            assert protocolManager.update_protocol(self.protocol.uuid, badData) == False
            assert (self.protocol.protocolName, self.get_protocol_events()) == ("zwave", [("FailedUpdateProtocol", reason)])

        with mock.patch.object(ElementStorage, "save_element", return_value=False):
            assert protocolManager.update_protocol(self.protocol.uuid, {"protocolName": "other"}) == False
        assert protocolManager.update_protocol("unknown", {}) == False
        assert protocolManager.activate_protocol(self.protocol.uuid) == True
        self.protocolEvents.clear()
        assert protocolManager.update_protocol(self.protocol.uuid, {"protocolName": "other"}) == False
        assert (self.protocol.protocolName, self.protocol.protocolIsStarted, self.get_protocol_events()) == ("zwave", True, [("FailedUpdateProtocol", "protocol not stopped")])

    def test_activate_and_disable(self):
        storage = ElementStorage(readOnly=False)
        protocolManager = self.create_manager_with_protocol(storage)

        with mock.patch.object(ElementStorage, "save_element", return_value=False):
            assert protocolManager.activate_protocol(self.protocol.uuid) == False
        assert (self.protocol.isActive, self.protocol.calls) == (False, [])
        assert protocolManager.activate_protocol(self.protocol.uuid) == protocolManager.activate_protocol(self.protocol.uuid) == True
        assert (self.protocol.protocolIsStarted, storage.read_element(self.protocol.uuid)["protocolData"]["isActive"]) == (True, True)
        assert self.get_protocol_events() == [("FailedActivateProtocol", "choice not saved"), ("ProtocolActivated", ""), ("ProtocolStarted", "")]

        self.protocol.hardwareAnswer = OSError("bad")
        assert protocolManager.disable_protocol(self.protocol.uuid) == False
        self.protocol.hardwareAnswer = True
        with mock.patch.object(ElementStorage, "save_element", return_value=False):
            assert protocolManager.disable_protocol(self.protocol.uuid) == False
        assert self.protocol.isActive == True
        assert protocolManager.disable_protocol(self.protocol.uuid) == protocolManager.disable_protocol(self.protocol.uuid) == True
        assert storage.read_element(self.protocol.uuid)["protocolData"]["isActive"] == False
        assert self.get_protocol_events() == [("FailedStopProtocol", "OSError"), ("FailedDisableProtocol", "protocol not stopped"), ("ProtocolStopped", ""), ("FailedDisableProtocol", "choice not saved"), ("ProtocolDisabled", "")]
        assert protocolManager.activate_protocol("unknown") == protocolManager.disable_protocol("unknown") == False

    def test_start_and_stop(self):
        protocolManager = self.create_manager_with_protocol(isActive=True)
        badProtocol = FakeProtocol(protocolName="bad", isActive=True, readOnly=False)
        badProtocol.hardwareAnswer = False
        assert protocolManager.add_protocol(badProtocol) == protocolManager.add_protocol(FakeProtocol(protocolName="disabled", readOnly=False)) == True
        # one protocol without hardware never prevents the other ones from starting
        assert protocolManager.start_protocols() == False
        assert protocolManager.get_started_protocols() == [self.protocol]
        badProtocol.hardwareAnswer = True
        assert protocolManager.start_protocols() == True
        assert self.protocol.calls == ["connect"]

        assert self.protocol.lose_connection() == protocolManager.start_protocol(self.protocol.uuid) == True
        assert protocolManager.stop_protocol(self.protocol.uuid) == True
        assert (self.protocol.isActive, protocolManager.start_protocol(self.protocol.uuid)) == (True, True)
        assert protocolManager.start_protocol("unknown") == protocolManager.stop_protocol("unknown") == False

        badProtocol.hardwareAnswer = OSError("bad")
        assert protocolManager.stop_protocols() == False
        badProtocol.hardwareAnswer = True
        assert protocolManager.stop_protocols() == True
        protocolManager.lock()
        assert protocolManager.start_protocols() == protocolManager.stop_protocols() == False

    def test_treat_event(self):
        protocolManager = self.create_manager_with_protocol(isActive=True)
        assert protocolManager.start_protocols() == True
        self.protocolEvents.clear()
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == True
        assert protocolManager.wait_orders() == True
        assert (self.protocol.sentOrders, self.get_protocol_events()) == ([(LAMP_ADDRESS, "", "brightness", 50)], [("ProtocolValueSent", "")])

        # the protocol of the relay is unknown
        assert self.manager.request_value(self.relay.uuid, "open", True) == True
        assert self.protocolEvents[-1].extraData == {"homeAutomationDeviceUuid": self.relay.uuid, "homeAutomationDeviceName": "Door"}
        assert self.get_protocol_events() == [("ProtocolNotFound", "no protocol for this device")]
        assert protocolManager.treat_event("bad") == False
        with open(protocolManager.logFilePath, encoding="utf-8") as log:
            assert "protocol value sent: zwave: lamp: brightness" in log.read()

    def test_orders_queue(self):
        protocolManager = self.create_manager_with_protocol(isActive=True)
        isBusy, canContinue, sentOrders = threading.Event(), threading.Event(), []

        def send_value(deviceUuid, key):
            sentOrders.append((deviceUuid, key))
            isBusy.set()
            canContinue.wait(10)
            if key == "error":
                # called by the thread of the orders: it does not wait for itself
                assert protocolManager.wait_orders() == False
                raise ValueError("secret")

        with mock.patch.object(self.protocol, "send_value", send_value):
            protocolManager.add_order(self.protocol, "1", "on")
            assert isBusy.wait(10) == True
            # while the first one leaves, the same order is only added once
            for key in ["error", "error", "on"]:
                protocolManager.add_order(self.protocol, "2", key)
            assert protocolManager.wait_orders(0.01) == False
            canContinue.set()
            assert protocolManager.wait_orders() == True

        # an error never stops the next orders
        assert sentOrders == [("1", "on"), ("2", "error"), ("2", "on")]
        with open(protocolManager.logFilePath, encoding="utf-8") as log:
            text = log.read()
        assert ("order not sent: ValueError" in text, "secret" in text) == (True, False)

    def test_search(self):
        protocolManager = self.create_manager_with_protocol(protocolClass=SearchProtocol)
        protocolUuid = self.protocol.uuid
        assert protocolManager.start_search(protocolUuid) == protocolManager.start_search("unknown") == protocolManager.stop_search("unknown") == False
        assert self.get_protocol_events() == [("FailedStartProtocolSearch", "protocol not started"), ("ProtocolNotFound", ""), ("ProtocolNotFound", "")]

        assert protocolManager.activate_protocol(protocolUuid) == protocolManager.start_search(protocolUuid, 30) == True
        assert protocolManager.get_searching_protocols() == [self.protocol]
        assert protocolManager.stop_search(protocolUuid) == True
        assert protocolManager.get_searching_protocols() == []

    def test_new_devices(self):
        protocolManager = self.create_manager_with_protocol()
        assert protocolManager.add_protocol(FakeProtocol(protocolName="bluetooth", readOnly=False)) == protocolManager.activate_protocol(self.protocol.uuid) == True
        firstDevice = self.create_new_device("30")
        secondDevice = self.create_new_device("31")
        assert self.protocol.receive_new_device(firstDevice) == self.protocol.receive_new_device(secondDevice) == True
        assert protocolManager.get_new_devices() == [firstDevice, secondDevice]
        assert protocolManager.get_new_device_protocol(firstDevice.uuid) is self.protocol
        self.protocolEvents.clear()

        assert protocolManager.accept_new_device(firstDevice.uuid, {"homeAutomationDeviceName": "pump"}) == protocolManager.refuse_new_device(secondDevice.uuid) == True
        assert (protocolManager.get_new_devices(), self.manager.get_device(firstDevice.uuid), self.manager.get_device(secondDevice.uuid)) == ([], firstDevice, None)
        assert protocolManager.accept_new_device(firstDevice.uuid) == protocolManager.refuse_new_device("unknown") == False
        assert self.get_protocol_events() == [("ProtocolNewDeviceAccepted", ""), ("ProtocolNewDeviceRefused", ""), ("ProtocolNotFound", "no protocol found this new device"), ("ProtocolNotFound", "no protocol found this new device")]

        protocolManager.lock()
        assert protocolManager.accept_new_device(firstDevice.uuid) == protocolManager.start_search(self.protocol.uuid) == False
