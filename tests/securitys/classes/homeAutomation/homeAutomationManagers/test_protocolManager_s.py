"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.protocolManager import ProtocolManager
from tests.commons.testHelpers.testProtocols import *

class Test_protocolManager_s(ProtocolManagersTests, unittest.TestCase):
    """
        security testing class of the ProtocolManager

            heritage:
                ProtocolManagersTests

            test list:
                a new protocol never starts without the choice of the user
                a locked manager changes nothing
                a falsified record never gives another class than a protocol
                settings, addresses and secrets never shown
    """

    def test_security_new_protocol(self):
        protocolManager = self.create_manager_with_protocol()
        assert protocolManager.start_protocol(self.protocol.uuid) == False
        assert protocolManager.start_protocols() == True
        assert self.protocol.calls == []

    def test_security_locked_manager(self):
        protocolManager = self.create_manager_with_protocol()
        protocolManager.lock()

        for method in [protocolManager.activate_protocol, protocolManager.disable_protocol, protocolManager.start_protocol, protocolManager.stop_protocol, protocolManager.remove_protocol]:
            assert method(self.protocol.uuid) == False

        assert protocolManager.update_protocol(self.protocol.uuid, {"protocolName": "other"}) == False
        assert protocolManager.set_device_manager(self.manager) == False
        assert (self.protocol.isActive, self.protocol.protocolName, protocolManager.protocolsCount) == (False, "zwave", 1)

    def test_security_falsified_record(self):
        record = ProtocolManager.get_protocol_record(FakeProtocol(protocolName="zwave"))

        for className in ["ProtocolManager", "Protocol", "MainClass", "__class__", None, ["FakeProtocol"]]:
            assert ProtocolManager.build_protocol({**record, "protocolClassName": className}) is None

    def test_security_secrets(self):
        protocolManager = self.create_manager_with_protocol(isActive=True)
        assert protocolManager.update_protocol(self.protocol.uuid, {"extraData": {"networkKey": "1234-secret"}}) == protocolManager.start_protocols() == True
        self.relay.homeAutomationDeviceProtocolName = "zwave"
        self.protocol.hardwareAnswer = OSError(f"{RELAY_ADDRESS} 1234-secret")
        assert self.manager.request_value(self.relay.uuid, "code", "1234-secret") == protocolManager.wait_orders() == True

        with open(protocolManager.logFilePath, encoding="utf-8") as log:
            texts = log.read() + str(protocolManager) + "".join(str(event) + str(event.to_dict()) for event in self.protocolEvents)

        assert ("1234-secret" in texts, RELAY_ADDRESS in texts) == (False, False)
