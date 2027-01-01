"""extra import"""
import unittest

"""core imports"""
from classes.buses.networkEventBus import *
from classes.events.messageEvents.messageOperationEvents.messageSent import MessageSent
from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import FailedSendMessage
from classes.registries.classRegistry import ClassRegistry
from tests.commons.testHelpers.testBuses import *

class Test_networkEventBus_s(BusTests, unittest.TestCase):
    """
        security testing class of the NetworkEventBus

            heritage:
                BusTests

            test list:
                nothing is shared by default
                events of the network never travel
                content which is not an event
                damaged content
    """

    def setUp(self):
        self.registry = ClassRegistry()
        self.server = NetworkServer(networkServerName="homeAutomationSystem")
        self.server._networkServerRegistry = self.registry
        self.bus = self.start_bus(NetworkEventBus(readOnly=False))
        self.bus.connect(self.server)

    def create_message(self, instance):
        message = Message(messageSender="kitchen", messageSubject=NETWORK_EVENT_SUBJECT, readOnly=False)
        message.set_content_from_instance(instance, self.registry)

        return message

    def test_security_nothing_is_shared_by_default(self):
        with mock.patch.object(NetworkServer, "networkServerClientsNames", new=["kitchen"]), mock.patch.object(NetworkServer, "send_event") as send:
            assert self.bus.receive_message(self.create_message(Event())) == False
            assert self.bus.publish(Event()) == True
            self.bus.stop()
            send.assert_not_called()

    def test_security_events_of_the_network_never_travel(self):
        self.bus.networkBusSharedClassesNames = ["MainClass", "MessageEvent"]
        for event in (MessageSent(), FailedSendMessage()):
            assert self.bus.is_event_shared(event) == False

    def test_security_content_which_is_not_an_event(self):
        self.bus.networkBusSharedClassesNames = ["MainClass"]
        assert self.bus.receive_message(self.create_message(MainClass())) == False

    def test_security_damaged_content(self):
        self.bus.networkBusSharedClassesNames = ["Event"]
        message = self.create_message(Event())
        message._messageContent["eventLevel"] = "bad"
        assert self.bus.receive_message(message) == False
