"""extra import"""
import threading
import time
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.protocolManager import ProtocolManager
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from tests.commons.testHelpers.testProtocols import *

class Test_protocolManager_f(ProtocolManagersTests, unittest.TestCase):
    """
        functional testing class of the ProtocolManager

            heritage:
                ProtocolManagersTests

            test scenarios:
                the user activates a protocol, turns on a light, then the program starts again
                hardware which waits for the answer of the device before the end of an order
                search of new devices: it stops alone, the device accepted is still here after a new start of the program
    """

    def create_protocols_storage(self):
        """
            method used for create a storage in an encrypted file of the temporary folder
        """
        storage = EncryptedElementStorage(storageName="protocols", storagePath=os.path.join(self.directory, "protocols", "protocols.sen"), readOnly=False)
        assert storage.open() == True

        return storage

    def test_scenario(self):
        protocolManager = self.create_manager_with_protocol(self.create_protocols_storage())
        assert protocolManager.activate_protocol(self.protocol.uuid) == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 80) == protocolManager.wait_orders() == True
        assert self.protocol.receive_value(LAMP_ADDRESS, "brightness", 80) == True
        assert (self.lamp.get_value("brightness").homeAutomationDeviceValueConfirmed, self.lamp.get_waiting_values()) == (80, [])
        assert protocolManager.stop_protocols() == True

        # another start of the program: the choice of the user is known
        protocolManager = self.create_protocol_manager(self.create_protocols_storage())
        savedProtocol = protocolManager.get_protocol_by_name("zwave")
        assert (savedProtocol.isActive, savedProtocol.protocolIsStarted) == (True, False)
        assert protocolManager.start_protocols() == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 20) == protocolManager.wait_orders() == True
        assert savedProtocol.sentOrders == [(LAMP_ADDRESS, "", "brightness", 20)]

    def test_hardware_which_waits_for_the_answer(self):
        class WaitingProtocol(FakeProtocol):
            def execute_send(self, device, key, content, address, partAddress=""):
                # the answer comes in the thread of the hardware, the order ends after it
                answer = threading.Thread(target=self.receive_value, args=(address, key, content), daemon=True)
                answer.start()
                answer.join(10)
                return answer.is_alive() == False

        protocolManager = self.create_protocol_manager()
        protocol = WaitingProtocol(protocolName="zwave", isActive=True, readOnly=False)
        assert protocolManager.add_protocol(protocol) == protocolManager.start_protocols() == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 40) == protocolManager.wait_orders() == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueConfirmed == 40
        assert self.get_protocol_events()[-1] == ("ProtocolValueSent", "")

    def test_search_of_new_devices(self):
        protocolManager = self.create_manager_with_protocol(protocolClass=SearchProtocol)
        assert protocolManager.activate_protocol(self.protocol.uuid) == protocolManager.start_search(self.protocol.uuid, 0.3) == True

        # the hardware finds two devices, in its own thread
        for address in ["30", "31"]:
            finder = threading.Thread(target=self.protocol.receive_new_device, args=(self.create_new_device(address),), daemon=True)
            finder.start()
            finder.join(10)

        limit = time.monotonic() + 30
        while "ProtocolSearchStopped" not in [type(event).__name__ for event in self.protocolEvents] and time.monotonic() < limit:
            time.sleep(0.02)
        assert (self.protocol.protocolIsSearching, self.protocol.calls) == (False, ["connect", "startSearch", "stopSearch"])
        assert self.protocolEvents[-1].subEvent == "end of the duration"

        # the user wants the first one, he can use it immediately
        pump, neighbourRelay = protocolManager.get_new_devices()
        assert protocolManager.accept_new_device(pump.uuid, {"homeAutomationDeviceName": "garden pump"}) == protocolManager.refuse_new_device(neighbourRelay.uuid) == True
        assert self.manager.request_value(pump.uuid, "on", True) == protocolManager.wait_orders() == True
        assert self.protocol.sentOrders == [("30", "", "on", True)]
        assert protocolManager.stop_protocols() == self.manager.load_devices() == True
        assert self.manager.get_device(pump.uuid).homeAutomationDeviceName == "garden pump"
