"""extra import"""
import threading
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested
from classes.homeAutomation.protocols.protocol import Protocol
from tests.commons.testHelpers.testProtocols import *

class Test_protocol_f(ProtocolsTests, unittest.TestCase):
    """
        functional testing class of the Protocol

            heritage:
                ProtocolsTests

            test scenarios:
                a light is turned on by a mod protocol, which loses then finds again its hardware
                orders and answers at the same time, in two threads
    """

    def test_scenario(self):
        class AnsweringProtocol(FakeProtocol):
            def execute_send(self, device, key, content, address, partAddress=""):
                # the device obeys and answers immediately
                return FakeProtocol.execute_send(self, device, key, content, address, partAddress) and self.receive_value(address, key, content, partAddress)

        protocol = self.create_started_protocol(AnsweringProtocol)

        # the program gives to the protocol the orders of the manager
        def on_event(event):
            self.receivedEvents.append(event)
            if isinstance(event, HomeAutomationDeviceValueRequested):
                protocol.send_value(event.targetHomeAutomationDeviceUuid, "brightness")

        self.manager.on_event = on_event
        assert self.manager.request_value(self.lamp.uuid, "brightness", 80) == True
        assert (self.lamp.get_value("brightness").homeAutomationDeviceValueConfirmed, self.lamp.get_waiting_values()) == (80, [])

        # USB key removed: the orders are refused, they are not done later
        assert protocol.lose_connection("unplugged") == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 10) == False
        assert protocol.start() == protocol.receive_sign(LAMP_ADDRESS) == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 20) == True
        assert [order[3] for order in protocol.sentOrders] == [80, 20]

        # saved then loaded: the choice of the user stays, the protocol waits for its start
        savedProtocol = Protocol.__init_from_bytes__(protocol.to_bytes())
        assert (savedProtocol.isActive, savedProtocol.protocolIsStarted) == (True, False)

    def test_two_threads(self):
        protocol = self.create_started_protocol()
        self.manager.on_event = lambda event: isinstance(event, HomeAutomationDeviceValueRequested) and protocol.send_value(self.lamp.uuid, "brightness")

        def ask():
            for number in range(50):
                self.manager.request_value(self.lamp.uuid, "brightness", number)

        def answer():
            for number in range(50):
                protocol.receive_value(LAMP_ADDRESS, "brightness", number)

        threads = [threading.Thread(target=work, daemon=True) for work in [ask, answer]]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)
        # no thread waits for the lock of the other one
        assert [thread.is_alive() for thread in threads] == [False, False]
