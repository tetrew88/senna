"""extra import"""
import unittest

"""core imports"""
from classes.buses.networkEventBus import *
from classes.events.messageEvents.messageOperationEvents.messageSent import MessageSent
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStarted import NetworkServerStarted
from classes.registries.classRegistry import ClassRegistry
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testBuses import *

class Test_networkEventBus_u(BusAttributesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NetworkEventBus

            heritage:
                BusAttributesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                connect and disconnect
                is event shared
                receive message
                senders limit
                send from the server
                send from a client
    """

    coreClass = NetworkEventBus
    motherClass = EventBus
    goodValues = {"networkBusSharedClassesNames": (["ProcessEvent"], [])}
    badValues = {"networkBusSharedClassesNames": ["ProcessEvent", [""], [1]]}
    readOnlyNames = ("networkBusIsConnected",)
    corruptedNames = ("_networkBusSharedClassesNames", "_busName")

    def setUp(self):
        self.instance = NetworkEventBus(busName="events", networkBusSharedClassesNames=["Event"], id=1, readOnly=False)
        self.addCleanup(self.end_bus, self.instance)
        self.registry = ClassRegistry()
        self.server = NetworkServer(networkServerName="homeAutomationSystem")
        self.server._networkServerRegistry = self.registry

    def create_message(self, event, sender: str = "kitchen"):
        message = Message(messageSender=sender, messageSubject=NETWORK_EVENT_SUBJECT, readOnly=False)
        assert message.set_content_from_instance(event, self.registry) == True

        return message

    def test_connect_and_disconnect(self):
        assert self.instance.disconnect() == self.instance.connect("bad") == NetworkEventBus().connect(self.server) == False
        assert self.instance.connect(self.server) == True
        assert self.instance.networkBusIsConnected == True
        assert self.instance.busSubscribersNames == [NETWORK_BUS_SUBSCRIBER]
        assert self.instance.connect(self.server) == False
        assert self.instance.disconnect() == True
        assert (self.instance.networkBusIsConnected, self.instance.busSubscribersCount) == (False, 0)

        # the name of the subscriber is already used
        self.instance.subscribe(NETWORK_BUS_SUBSCRIBER, str)
        assert self.instance.connect(self.server) == False
        assert self.instance.networkBusIsConnected == False

    def test_is_event_shared(self):
        assert self.instance.is_event_shared(Event()) == True
        for event in (MessageSent(), NetworkServerStarted()):
            assert self.instance.is_event_shared(event) == False

        self.instance.networkBusSharedClassesNames = []
        assert self.instance.is_event_shared(Event()) == False

    def test_receive_message(self):
        message = self.create_message(Event())
        self.instance.start()
        assert self.instance.receive_message(message) == False

        self.instance.connect(self.server)
        assert self.instance.receive_message("bad") == self.instance.receive_message(Message()) == False
        assert self.instance.receive_message(message) == True
        assert self.instance.receive_message(message) == False

        # not shared: refused
        assert self.instance.receive_message(self.create_message(MessageSent())) == False

        # the registry fails
        with mock.patch.object(Message, "create_content_instance", side_effect=ValueError):
            assert self.instance.receive_message(self.create_message(Event())) == False

    def test_senders_limit(self):
        self.instance.connect(self.server)
        with mock.patch("classes.buses.networkEventBus.MAX_BUS_EVENT_UUIDS", 2):
            for index in range(3):
                self.instance.receive_message(self.create_message(Event()))

        assert len(self.instance._eventSenders) == 2

    def test_send_from_the_server(self):
        event = Event()
        assert self.instance.send_network_event(event) == []
        self.instance.connect(self.server)
        sent = []
        with mock.patch.object(NetworkServer, "networkServerClientsNames", new=["garage", "kitchen"]), mock.patch.object(NetworkServer, "send_event", side_effect=lambda name, event: sent.append(name) or name != "garage"):
            assert self.instance.send_network_event(event) == ["kitchen"]
            assert self.instance.send_network_event(MessageSent()) == []

        assert sent == ["garage", "kitchen"]

    def test_send_from_a_client(self):
        client = NetworkClient(networkClientName="kitchen", networkClientServerName="homeAutomationSystem")
        client._networkClientRegistry = self.registry
        self.instance.connect(client)
        self.instance.start()
        received = Event()
        assert self.instance.send_network_event(Event()) == []
        assert self.instance.receive_message(self.create_message(received, "homeAutomationSystem")) == True

        with mock.patch.object(NetworkClient, "networkClientIsConnected", new=True), mock.patch.object(NetworkClient, "send_event", return_value=True):
            assert self.instance.send_network_event(Event()) == ["homeAutomationSystem"]
            # never given back to the server
            assert self.instance.send_network_event(received) == []
