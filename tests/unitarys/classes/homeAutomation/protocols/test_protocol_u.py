"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice
from classes.homeAutomation.protocols.protocol import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testProtocols import *

class Test_protocol_u(CommonClassTests_u, ProtocolsTests, unittest.TestCase):
    """
        testing class of the Protocol

            heritage:
                CommonClassTests_u
                ProtocolsTests

            test list (in addition to the inherited tests):
                creation, bad values
                properties, check methods
                update, to_dict, from_dict, __str__
                mother without hardware
                set_device_manager, disable
                start, stop, lost connection, protocol which needs to be started again
                get_devices, get_device
                send_value, send_waiting_values
                receive_value, receive_sign, lose_device
                events and log
    """

    coreClass = Protocol
    attributes = {"protocolName": ("zwave", [1, None, "a\nb", " a"]), "logFilePath": ("protocol.log", [1, None])}

    def setUp(self):
        ProtocolsTests.setUp(self)
        self.instance = Protocol(protocolName="zwave", logFilePath="protocol.log", id=1, readOnly=False, tags=["testTag"])

    def test_creation(self):
        protocol = Protocol()
        assert (protocol.protocolName, protocol.logFilePath, protocol.protocolStatus, protocol.protocolIsStarted) == ("", "", PROTOCOL_STOPPED, False)
        assert (protocol.isActive, protocol.readOnly, protocol.isConform, protocol.className, protocol.classType) == (False, True, True, "Protocol", "Protocol")
        assert (self.instance.protocolName, self.instance.logFilePath) == ("zwave", "protocol.log")

        for name, (value, badValues) in self.attributes.items():
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    Protocol(**{name: badValue})

    def test_properties(self):
        for name, (value, badValues) in self.attributes.items():
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, badValue)
            setattr(self.instance, name, "new")
            assert getattr(self.instance, name) == "new"

        for name in ["protocolStatus", "protocolIsStarted", "protocolNeedsStart"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, True)

        self.instance.lock()
        for name in self.attributes:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "locked")

    def test_check_methods(self):
        for name, (value, badValues) in self.attributes.items():
            protocol = Protocol()
            assert getattr(protocol, f"check_{name}_conformity")() == True
            setattr(protocol, f"_{name}", 1)
            assert getattr(protocol, f"check_{name}_conformity")() == protocol.check_attributes_conformity() == False
            assert (protocol.to_dict(), str(protocol)) == ({}, NOT_CONFORM_TEXT)

        protocol = Protocol()
        protocol._id = "bad"
        assert protocol.check_attributes_conformity() == False

    def test_update(self):
        assert self.instance.update({"protocolName": "wifi", "logFilePath": "", "isActive": True, "unknown": 1}) == True
        assert (self.instance.protocolName, self.instance.logFilePath, self.instance.isActive) == ("wifi", "", True)
        assert self.instance.update({"protocolName": "wifi"}) == True
        assert self.instance.update({"unknown": 1}) == self.instance.update("bad") == False
        self.instance.lock()
        assert self.instance.update({"protocolName": "wifi"}) == False

    def test_dict(self):
        data = self.instance.to_dict()
        assert (data["protocolName"], data["logFilePath"], "protocolStatus" in data) == ("zwave", "protocol.log", False)
        protocol = Protocol(readOnly=False)
        assert protocol.from_dict(data) == True
        assert protocol.to_dict() == data

        for badData in [{**data, "id": "bad"}, {**data, "protocolName": 1}, {}, "bad"]:
            assert protocol.from_dict(badData) == False
            assert protocol.to_dict() == data
        assert Protocol().from_dict(data) == False

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert protocol.to_dict() == {}

    def test_str(self):
        for text in ["protocolName: zwave", "protocolStatus: stopped", "logFilePath: protocol.log"]:
            assert text in str(self.instance)

    def test_mother_without_hardware(self):
        assert (self.instance.connect(), self.instance.disconnect(), self.instance.on_event(None)) == (False, None, None)
        assert self.instance.execute_send(None, "on", True, "12") == False
        assert self.instance.get_protocol_device_class() is ProtocolDevice
        assert (self.instance.get_devices(), self.instance.get_device("12"), self.instance.get_device_manager()) == ([], None, None)

    def test_set_device_manager(self):
        protocol = self.create_protocol()
        assert protocol.get_device_manager() is self.manager
        assert protocol.set_device_manager("bad") == False
        assert protocol.start() == True
        # the manager does not change while the protocol works
        assert protocol.set_device_manager(self.manager) == False
        assert protocol.stop() == True
        protocol.lock()
        assert protocol.set_device_manager(self.manager) == False

    def test_disable(self):
        protocol = self.create_started_protocol()
        protocol.hardwareAnswer = OSError("bad")
        assert protocol.disable() == False
        assert (protocol.isActive, protocol.protocolIsStarted) == (True, True)
        protocol.hardwareAnswer = True
        assert protocol.disable() == True
        assert (protocol.isActive, protocol.protocolStatus) == (False, PROTOCOL_STOPPED)
        assert protocol.disable() == True
        protocol.lock()
        assert protocol.disable() == False

    def test_start(self):
        protocol = self.create_protocol()
        assert protocol.start() == True
        assert (protocol.protocolStatus, protocol.protocolIsStarted, protocol.calls) == (PROTOCOL_STARTED, True, ["connect"])
        event = self.protocolEvents[-1]
        assert (event.targetProtocolName, event.targetProtocolStatus, event.protocolAttributeName, event.protocolOldValue, event.protocolNewValue) == ("zwave", "started", "protocolStatus", "stopped", "started")
        # already started: nothing happens
        assert protocol.start() == False
        assert self.get_protocol_events() == [("ProtocolStarted", "")]

    def test_start_refused(self):
        protocol = self.create_protocol()

        for name, value, refusal in [("_isActive", False, "protocol disabled"), ("_protocolName", "", "protocol without name"), ("_deviceManager", None, "no device manager")]:
            with mock.patch.object(protocol, name, value):
                assert protocol.start() == False
            assert self.get_protocol_events() == [("FailedStartProtocol", refusal)]

        assert protocol.calls == []
        protocol.lock()
        assert protocol.start() == False
        assert self.get_protocol_events() == []

    def test_start_without_answer(self):
        protocol = self.create_protocol()

        for answer, reason in [(False, "no connection"), (None, "no connection"), (OSError("COM3"), "OSError")]:
            protocol.hardwareAnswer = answer
            protocol.calls.clear()
            assert protocol.start() == False
            assert (protocol.protocolStatus, protocol.calls) == (PROTOCOL_STOPPED, ["connect", "disconnect"])
            assert self.get_protocol_events() == [("FailedStartProtocol", reason)]

    def test_connection_lost_during_the_start(self):
        protocol = self.create_protocol()

        for answer, reason in [(True, "connection lost"), (False, "no connection")]:
            protocol.connect = lambda: protocol.lose_connection("unplugged") and answer
            assert protocol.start() == False
            assert protocol.protocolStatus == PROTOCOL_CONNECTION_LOST
            assert self.get_protocol_events() == [("ProtocolConnectionLost", "unplugged"), ("FailedStartProtocol", reason)]

    def test_stop(self):
        protocol = self.create_started_protocol()
        protocol.hardwareAnswer = OSError("COM3")
        assert protocol.stop() == False
        assert (protocol.protocolIsStarted, self.get_protocol_events()) == (True, [("FailedStopProtocol", "OSError")])
        protocol.hardwareAnswer = True
        assert protocol.stop() == True
        assert (protocol.protocolStatus, self.lamp.homeAutomationDeviceIsReachable, self.relay.homeAutomationDeviceIsReachable) == (PROTOCOL_STOPPED, False, True)
        assert protocol.stop() == False
        assert self.get_protocol_events() == [("ProtocolStopped", "")]

        assert protocol.start() == True
        protocol.lock()
        assert protocol.stop() == False

    def test_needs_start(self):
        protocol = self.create_protocol()
        assert protocol.protocolNeedsStart == False
        protocol.hardwareAnswer = False
        assert protocol.start() == False
        assert protocol.protocolNeedsStart == True

        # the user does not want it anymore: there is nothing to close
        protocol.calls.clear()
        self.protocolEvents.clear()
        assert protocol.stop() == True
        assert (protocol.protocolNeedsStart, protocol.calls, self.get_protocol_events()) == (False, [], [])
        assert protocol.stop() == False

        assert protocol.start() == False
        assert protocol.disable() == True
        assert (protocol.isActive, protocol.protocolNeedsStart) == (False, False)

        protocol.hardwareAnswer = True
        assert protocol.activate() == protocol.start() == True
        assert protocol.protocolNeedsStart == False
        assert protocol.lose_connection("unplugged") == protocol.protocolNeedsStart == True
        assert protocol.stop() == True
        assert protocol.protocolNeedsStart == False

    def test_lose_connection(self):
        protocol = self.create_started_protocol()
        assert protocol.lose_connection("unplugged") == True
        assert (protocol.protocolStatus, self.lamp.homeAutomationDeviceIsReachable, self.relay.homeAutomationDeviceIsReachable) == (PROTOCOL_CONNECTION_LOST, False, True)
        assert self.get_events_names() == ["HomeAutomationDeviceUnreachable"]
        assert protocol.lose_connection() == False

        # what stays of the old connection is closed before the new one
        assert protocol.start() == True
        assert protocol.calls == ["disconnect", "connect"]
        assert self.get_protocol_events() == [("ProtocolConnectionLost", "unplugged"), ("ProtocolStarted", "")]

        assert protocol.lose_connection() == protocol.stop() == True
        assert protocol.protocolStatus == PROTOCOL_STOPPED

    def test_get_devices(self):
        protocol = self.create_protocol()
        assert protocol.get_devices() == [self.doubleRelay, self.lamp]
        assert protocol.get_device(LAMP_ADDRESS) is self.lamp
        assert protocol.get_device("20") is self.doubleRelay
        assert protocol.get_device("20", "2") is self.doubleRelay.multiDeviceParts[1]
        assert protocol.get_device("20", "3") is protocol.get_device(LAMP_ADDRESS, "1") is protocol.get_device("99") is protocol.get_device(RELAY_ADDRESS) is None

    def test_accepts_device(self):
        protocol = self.create_protocol()
        device = HomeAutomationDevice(homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="240", readOnly=False)
        assert (protocol.accepts_device(device), protocol.accepts_device(self.relay), protocol.accepts_device("bad")) == (True, False, False)
        # the ProtocolDevice of a daughter knows its addresses
        with mock.patch.object(FakeProtocol, "get_protocol_device_class", staticmethod(lambda: ZwaveDevice)):
            assert protocol.accepts_device(device) == False
        device.homeAutomationDeviceAddress = ""
        assert protocol.accepts_device(device) == False
        assert Protocol().accepts_device(HomeAutomationDevice(homeAutomationDeviceAddress="12")) == False

    def test_send_value(self):
        protocol = self.create_started_protocol()
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == True
        assert protocol.send_value(self.lamp.uuid, "brightness") == True
        assert protocol.sentOrders == [(LAMP_ADDRESS, "", "brightness", 50)]
        event = self.protocolEvents[-1]
        assert event.extraData == {"homeAutomationDeviceUuid": self.lamp.uuid, "homeAutomationDeviceName": "lamp", "homeAutomationDeviceValueKey": "brightness", "homeAutomationDeviceValueContent": 50}
        assert self.get_protocol_events() == [("ProtocolValueSent", "")]
        # only the answer of the device confirms the content
        assert self.lamp.get_value("brightness").is_waiting() == True

    def test_send_value_to_a_part(self):
        protocol = self.create_started_protocol()
        part = self.doubleRelay.multiDeviceParts[1]
        assert self.manager.set_device_reachable(self.doubleRelay.uuid) == True
        assert self.manager.request_value(part.uuid, "on", True) == protocol.send_value(part.uuid, "on") == True
        assert protocol.sentOrders == [("20", "2", "on", True)]
        assert (self.protocolEvents[-1].extraData["homeAutomationDeviceName"], self.protocolEvents[-1].extraData["multiDeviceName"]) == ("pump", "double relay")

    def test_send_value_refused(self):
        protocol = self.create_protocol()
        assert protocol.send_value(self.lamp.uuid, "brightness") == protocol.send_waiting_values() == False
        assert self.get_protocol_events() == [("FailedSendProtocolValue", "protocol not started")]
        assert protocol.start() == True
        self.protocolEvents.clear()

        for deviceUuid, key, reason in [("unknown", "on", "device unknown"), (self.relay.uuid, "open", "device refused by the protocol"), (self.lamp.uuid, "unknown", "nothing to send"), (self.lamp.uuid, "brightness", "nothing to send")]:
            assert protocol.send_value(deviceUuid, key) == False
            assert self.get_protocol_events() == [("FailedSendProtocolValue", reason)]

        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == True

        for answer, reason in [(False, "order not sent"), (OSError("COM3"), "OSError")]:
            protocol.hardwareAnswer = answer
            assert protocol.send_value(self.lamp.uuid, "brightness") == False
            assert self.get_protocol_events() == [("FailedSendProtocolValue", reason)]

        self.lamp.isActive = False
        assert protocol.send_value(self.lamp.uuid, "brightness") == False
        assert self.get_protocol_events() == [("FailedSendProtocolValue", "device disabled")]

    def test_send_waiting_values(self):
        protocol = self.create_started_protocol()
        assert protocol.send_waiting_values() == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == self.manager.request_value(self.relay.uuid, "open", True) == True
        assert protocol.send_waiting_values() == True
        assert protocol.sentOrders == [(LAMP_ADDRESS, "", "brightness", 50)]
        protocol.hardwareAnswer = False
        assert protocol.send_waiting_values() == False

    def test_receive_value(self):
        protocol = self.create_started_protocol()
        assert protocol.receive_value(LAMP_ADDRESS, "brightness", 30) == True
        assert protocol.receive_value("20", "on", True, "2") == True
        assert (self.lamp.get_value("brightness").homeAutomationDeviceValueConfirmed, self.doubleRelay.multiDeviceParts[1].get_value("on").homeAutomationDeviceValueConfirmed) == (30, True)
        # another protocol, unknown value, bad content
        assert protocol.receive_value(RELAY_ADDRESS, "open", True) == protocol.receive_value(LAMP_ADDRESS, "unknown", 1) == protocol.receive_value(LAMP_ADDRESS, "brightness", "bad") == False

    def test_receive_sign_and_lose_device(self):
        protocol = self.create_started_protocol()
        assert protocol.lose_device(LAMP_ADDRESS) == True
        assert self.lamp.homeAutomationDeviceIsReachable == False
        assert protocol.receive_sign(LAMP_ADDRESS) == True
        assert self.lamp.homeAutomationDeviceIsReachable == True
        assert protocol.receive_sign("99") == protocol.lose_device("99") == False

    def test_stopped_protocol_hears_nothing(self):
        protocol = self.create_protocol()
        assert protocol.receive_value(LAMP_ADDRESS, "brightness", 30) == protocol.receive_sign(LAMP_ADDRESS) == protocol.lose_device(LAMP_ADDRESS) == protocol.lose_connection() == False

    def test_events_and_log(self):
        protocol = self.create_started_protocol()
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == protocol.send_value(self.lamp.uuid, "brightness") == True
        with open(protocol.logFilePath, encoding="utf-8") as log:
            assert "protocol value sent: lamp (brightness)" in log.read()

        # an error in the on_event of a mod never stops the protocol
        protocol.on_event = mock.Mock(side_effect=ValueError("secret"))
        assert protocol.emit_protocol_event("stopped") == False
        with open(protocol.logFilePath, encoding="utf-8") as log:
            assert "secret" not in log.read()

    def test_write_log(self):
        path = os.path.join(self.directory, "protocol.log")
        assert Protocol().write_log("message") == False
        assert Protocol(logFilePath=path).write_log("message") == True
        with open(path, encoding="utf-8") as log:
            assert "Protocol" in log.read()
        with mock.patch("classes.homeAutomation.protocols.protocol.MAX_LOG_SIZE", 1):
            assert Protocol(logFilePath=path).write_log("message") == True
        # the folder of the log is created
        assert Protocol(logFilePath=os.path.join(self.directory, "newFolder", "protocol.log")).write_log("message") == True
        # a file is not a folder: the log can not be written
        assert Protocol(logFilePath=os.path.join(path, "bad.log")).write_log("message") == False
