"""extra import"""
import os

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationManagers.protocolManager import ProtocolManager
from classes.homeAutomation.protocols.protocol import Protocol
from tests.commons.testHelpers.testDevices import *

class FakeProtocol(Protocol):
    """
        protocol of the tests, without hardware: it keeps the orders that it sends

            hardwareAnswer: answer of the hardware: True, False, or an exception
    """
    hardwareAnswer = True

    # __new__ and not __init__: the class is built again from a dict with the parameters of the __init__ of Protocol
    def __new__(cls, *args, **kwargs):
        protocol = Protocol.__new__(cls)
        protocol.sentOrders = []
        protocol.calls = []

        return protocol

    def get_hardware_answer(self):
        """
            method used for give the answer of the hardware, or raise it
        """
        if isinstance(self.hardwareAnswer, Exception):
            raise self.hardwareAnswer

        return self.hardwareAnswer

    def connect(self):
        self.calls.append("connect")
        return self.get_hardware_answer()

    def disconnect(self):
        self.calls.append("disconnect")
        self.get_hardware_answer()

    def execute_send(self, device, key, content, address, partAddress=""):
        answer = self.get_hardware_answer()
        self.sentOrders.append((address, partAddress, key, content))
        return answer

class SearchProtocol(FakeProtocol):
    """
        protocol of the tests which can search new devices

            searchAnswer: answer of the hardware for the search: True, False, or an exception
    """
    searchAnswer = True

    def execute_start_search(self, duration):
        self.calls.append("startSearch")
        if isinstance(self.searchAnswer, Exception):
            raise self.searchAnswer

        return self.searchAnswer

    def execute_stop_search(self):
        self.calls.append("stopSearch")
        if isinstance(self.searchAnswer, Exception):
            raise self.searchAnswer

class ProtocolsTests(DevicesTests):
    """
        mother of the tests which use a protocol, its devices and their manager
    """
    def create_double_relay(self):
        """
            method used for create a device with two relays, only one address
        """
        relays = [Relay(homeAutomationDeviceName=name, homeAutomationDeviceAddress=address, readOnly=False) for name, address in [("garden light", "1"), ("pump", "2")]]
        return MultiDevice(homeAutomationDeviceName="double relay", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="20", multiDeviceParts=relays, readOnly=False)

    def create_protocol(self, protocolClass: type = FakeProtocol):
        """
            method used for create a protocol ready to start, with a lamp, a relay of another protocol and a double relay: the events of the manager are forgotten
        """
        self.manager = self.create_domicile()
        self.doubleRelay = self.create_double_relay()
        assert self.manager.add_device(self.doubleRelay) == True
        self.protocolEvents = []
        protocol = protocolClass(protocolName="zwave", logFilePath=os.path.join(self.directory, "logs", "zwave.log"), readOnly=False)
        protocol.on_event = self.protocolEvents.append
        assert protocol.set_device_manager(self.manager) == True
        assert protocol.activate() == True
        self.receivedEvents.clear()

        return protocol

    def create_started_protocol(self, protocolClass: type = FakeProtocol):
        """
            method used for create a protocol already started, its events are forgotten
        """
        protocol = self.create_protocol(protocolClass)
        assert protocol.start() == True
        self.protocolEvents.clear()
        protocol.calls.clear()

        return protocol

    def create_new_device(self, address: str = "30"):
        """
            method used for create a device found by the hardware
        """
        return Relay(homeAutomationDeviceName="new relay", homeAutomationDeviceAddress=address, homeAutomationDeviceManufacturer="Aeotec", homeAutomationDeviceModel="ZW141", readOnly=False)

    def get_protocol_events(self):
        """
            method used for get the names of the events of the protocol and their subEvent, then forget them
        """
        events = [(type(event).__name__, event.subEvent) for event in self.protocolEvents]
        self.protocolEvents.clear()

        return events

class ProtocolManagersTests(ProtocolsTests):
    """
        mother of the tests which use a ProtocolManager, with the devices of a domicile
    """
    def create_protocol_manager(self, storage: ElementStorage = None):
        """
            method used for create a manager without protocol, connected to the manager of the devices, it keeps its events in protocolEvents
        """
        if storage is None:
            storage = ElementStorage(readOnly=False)

        self.manager = self.create_domicile()
        self.protocolEvents = []
        protocolManager = ProtocolManager(managerName="protocols", logFilePath=os.path.join(self.directory, "logs", "protocols.log"), readOnly=False)
        protocolManager.on_event = self.protocolEvents.append
        assert protocolManager.set_device_manager(self.manager) == True
        assert protocolManager.open(storage) == True
        self.manager.on_event = protocolManager.treat_event
        self.protocolEvents.clear()

        return protocolManager

    def create_manager_with_protocol(self, storage: ElementStorage = None, isActive: bool = False, protocolClass: type = FakeProtocol):
        """
            method used for create a manager with the protocol of the lamp, disabled by default
        """
        protocolManager = self.create_protocol_manager(storage)
        self.protocol = protocolClass(protocolName="zwave", isActive=isActive, readOnly=False)
        assert protocolManager.add_protocol(self.protocol) == True
        self.protocolEvents.clear()

        return protocolManager
