"""extra import"""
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
