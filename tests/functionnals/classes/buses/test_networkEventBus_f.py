"""extra import"""
import unittest

"""core imports"""
from classes.buses.networkEventBus import *
from globalValues import SYSTEM_BUS
from classes.buses.busManager import BusManager
from classes.events.processEvents.processOperationEvents.processCrashed import ProcessCrashed
from tests.commons.testHelpers.testClients import *
from tests.commons.testHelpers.testBuses import *

class BusServer(RecordingServer):
    """
        central computer: its messages and its own events go on the bus
    """
    bus = None

    def on_message(self, message):
        self.bus.receive_message(message)

    def on_event(self, event):
        if self.bus is not None:
            self.bus.publish(event)


class BusClient(RecordingClient):
    """
        other computer: the events of the central computer go on its bus
    """
    bus = None

    def on_message(self, message):
        self.bus.receive_message(message)


class Test_networkEventBus_f(BusTests, NetworkClientTests, unittest.TestCase):
    """
        functional testing class of the NetworkEventBus

            heritage:
                BusTests
                NetworkClientTests

            test scenarios:
                event of the central computer
                event of a client arrives everywhere once
                event not shared stays here
                with the manager
    """

    def setUp(self):
        self.use_short_delays()
        self.secretKey = Message.create_secret_key()
        self.received = {}

        # the three programs are in this computer, with real connections
        self.serverBus = self.create_network_bus("homeAutomationSystem")
        self.server = self.create_server(BusServer)
        self.server.bus = self.serverBus
        assert self.server.start(self.secretKey) == True
        assert self.serverBus.connect(self.server) == True
        self.clientsBuses = {}

        for name in ("kitchen", "garage"):
            bus = self.create_network_bus(name)
            client = self.create_network_client(self.server.networkServerListenedPort, BusClient, networkClientName=name)
            client.bus = bus
            assert client.start(self.secretKey) == True
            assert client.wait_connection(10) == True
            assert bus.connect(client) == True
            self.clientsBuses[name] = bus

        assert self.wait_until(lambda: len(self.server.networkServerClientsNames) == 2) == True

    def create_network_bus(self, name: str):
        bus = NetworkEventBus(busName="events", networkBusSharedClassesNames=["ProcessEvent"], readOnly=False)
        self.received[name] = []
        bus.subscribe("all", self.received[name].append)

        return self.start_bus(bus)

    def get_uuids(self, name: str):
        # the bus of the central computer also carries the events of its server: they stay there
        return [event.uuid for event in self.received[name] if isinstance(event, ProcessCrashed)]

    def test_scenario_event_of_the_central_computer(self):
        event = ProcessCrashed(subEvent="camera")
        assert self.serverBus.publish(event) == True

        for name in ("kitchen", "garage"):
            assert self.wait_until(lambda: self.get_uuids(name) == [event.uuid]) == True
            assert type(self.received[name][0]) is ProcessCrashed
            assert self.received[name][0].subEvent == "camera"

    def test_scenario_event_of_a_client_arrives_everywhere_once(self):
        event = ProcessCrashed()
        self.clientsBuses["kitchen"].publish(event)
        assert self.wait_until(lambda: self.get_uuids("garage") == [event.uuid]) == True
        assert self.wait_until(lambda: self.get_uuids("homeAutomationSystem") == [event.uuid]) == True

        # a last event, for be sure that the first one did not come back
        last = ProcessCrashed()
        self.serverBus.publish(last)
        assert self.wait_until(lambda: last.uuid in self.get_uuids("kitchen") and last.uuid in self.get_uuids("garage")) == True
        assert self.get_uuids("kitchen") == self.get_uuids("garage") == [event.uuid, last.uuid]

    def test_scenario_event_not_shared_stays_here(self):
        hidden = Event()
        shared = ProcessCrashed()
        self.serverBus.publish(hidden)
        self.serverBus.publish(shared)
        assert self.wait_until(lambda: len(self.received["kitchen"]) == 1) == True
        assert self.get_uuids("kitchen") == [shared.uuid]

    def test_scenario_with_the_manager(self):
        manager = BusManager.create_core_manager()
        self.addCleanup(self.end_bus, manager)
        received = []
        self.serverBus.busName = "shared"
        assert manager.add_bus(self.serverBus) == True
        self.serverBus.subscribe("local", manager.publish)
        manager.subscribe(SYSTEM_BUS, "system", received.append)
        manager.start()

        # an event of another computer, then an event of this one: each of them arrives one time on the bus "system"
        far = ProcessCrashed()
        near = ProcessCrashed()
        self.clientsBuses["garage"].publish(far)
        assert self.wait_until(lambda: len(received) == 1) == True
        manager.publish(near)
        assert self.wait_until(lambda: near.uuid in self.get_uuids("garage")) == True
        manager.stop()
        assert [event.uuid for event in received] == [far.uuid, near.uuid]
