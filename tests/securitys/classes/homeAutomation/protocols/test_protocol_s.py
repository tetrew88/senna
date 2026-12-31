"""extra import"""
import threading
import unittest

"""core imports"""
from classes.homeAutomation.protocols.protocol import Protocol
from tests.commons.testHelpers.testProtocols import *

class Test_protocol_s(ProtocolsTests, unittest.TestCase):
    """
        security testing class of the Protocol

            heritage:
                ProtocolsTests

            test list:
                a falsified data changes nothing, and never starts a protocol
                a disabled protocol does nothing
                secrets and addresses never shown
                addresses of the new devices never shown
                too many false devices sent by radio
                a device found does nothing without the choice of the user
                several threads search and find at the same time
    """

    def test_security_falsified_data(self):
        protocol = Protocol(protocolName="zwave", readOnly=False)
        data = protocol.to_dict()

        for badData in [{"protocolName": "a\nb"}, {"logFilePath": None}, {"isActive": "True"}]:
            assert protocol.from_dict(data | badData) == False
            assert protocol.to_dict() == data

        assert protocol.from_dict(data | {"protocolStatus": "started"}) == True
        assert protocol.protocolIsStarted == False

    def test_security_disabled_protocol(self):
        protocol = self.create_protocol()
        assert protocol.disable() == True
        assert protocol.start() == False
        assert protocol.receive_value(LAMP_ADDRESS, "brightness", 30) == False
        assert (protocol.calls, self.receivedEvents) == ([], [])

    def test_security_secrets(self):
        protocol = self.create_started_protocol()
        self.relay.homeAutomationDeviceProtocolName = "zwave"
        assert self.manager.request_value(self.relay.uuid, "code", "1234-secret") == True
        assert protocol.send_value(self.relay.uuid, "code") == True
        protocol.hardwareAnswer = OSError(f"{RELAY_ADDRESS} 1234-secret")
        assert protocol.send_value(self.relay.uuid, "code") == protocol.stop() == False

        with open(protocol.logFilePath, encoding="utf-8") as log:
            texts = log.read() + str(protocol) + "".join(str(event) + str(event.to_dict()) for event in self.protocolEvents)

        assert ("1234-secret" in texts, RELAY_ADDRESS in texts) == (False, False)

    def test_security_new_device_address(self):
        protocol = self.create_started_protocol(SearchProtocol)
        device = self.create_new_device("AA-BB-secret")
        assert protocol.start_search() == protocol.receive_new_device(device) == True
        assert protocol.accept_new_device(device.uuid, {"homeAutomationDeviceName": ["AA-BB-secret"]}) == False
        assert protocol.accept_new_device(device.uuid) == True
        protocol.searchAnswer = OSError("AA-BB-secret")
        assert protocol.stop_search() == False

        with open(protocol.logFilePath, encoding="utf-8") as log:
            texts = log.read() + str(protocol) + "".join(str(event) + str(event.to_dict()) for event in self.protocolEvents)

        assert "AA-BB-secret" not in texts

    def test_security_false_devices(self):
        protocol = self.create_started_protocol()

        for number in range(150):
            protocol.receive_new_device(self.create_new_device(str(1000 + number)))

        assert (len(protocol.get_new_devices()), len(self.protocolEvents)) == (100, 100)

    def test_security_choice_of_the_user(self):
        protocol = self.create_started_protocol()
        device = self.create_new_device()
        assert protocol.receive_new_device(device) == True
        assert protocol.receive_value("30", "on", True) == protocol.receive_sign("30") == False
        assert self.manager.get_device(device.uuid) is None
        assert "new relay" not in protocol.to_json()

    def test_security_threads(self):
        protocol = self.create_started_protocol(SearchProtocol)

        def search():
            for number in range(20):
                protocol.start_search()
                protocol.receive_new_device(self.create_new_device("30"))
                protocol.stop_search()

        threads = [threading.Thread(target=search, daemon=True) for number in range(4)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)

        assert [thread.is_alive() for thread in threads] == [False] * 4
        assert (len(protocol.get_new_devices()), protocol.protocolIsSearching, protocol._searchTimer) == (1, False, None)
        # the network is closed at the end
        assert protocol.calls[-1] == "stopSearch"
