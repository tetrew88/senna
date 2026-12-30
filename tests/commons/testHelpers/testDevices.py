"""
    tools shared by the tests of the devices: temporary folder, manager with a lamp and a relay
"""

"""extra import"""
import os
import shutil
import tempfile

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import HomeAutomationDeviceTextValue
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.storages.elementStorage import ElementStorage
from classes.storages.encryptedElementStorage import EncryptedElementStorage

# private informations only used by these tests
LAMP_ADDRESS = "adresse-secrete-lampe"
RELAY_ADDRESS = "adresse-secrete-relais"
RELAY_CODE = "code-secret-1234"

class DevicesTests:
    """
        mother of the tests which use the devices of a domicile
    """
    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)
        self.receivedEvents = []

    def create_lamp(self):
        """
            method used for create a lamp whose brightness can be changed, its power is only read
        """
        lamp = HomeAutomationDevice(homeAutomationDeviceName="lamp", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_LIGHTING, homeAutomationDevicePlaceId="kitchen", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress=LAMP_ADDRESS, readOnly=False)
        assert lamp.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False)) == True
        assert lamp.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="power", homeAutomationDeviceValueIsWritable=False, readOnly=False)) == True

        return lamp

    def create_relay(self):
        """
            method used for create a relay which opens a door, with a secret code
        """
        relay = HomeAutomationDevice(homeAutomationDeviceName="Door", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_DOOR_OPENING, homeAutomationDevicePlaceId="entrance", homeAutomationDeviceProtocolName="gpio", homeAutomationDeviceAddress=RELAY_ADDRESS, readOnly=False)
        assert relay.add_value(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="open", homeAutomationDeviceValueIsWritable=True, readOnly=False)) == True
        assert relay.add_value(HomeAutomationDeviceTextValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueIsSecret=True, readOnly=False)) == True

        return relay

    def create_file_storage(self):
        """
            method used for create a storage in an encrypted file of the temporary folder
        """
        storage = EncryptedElementStorage(storageName="homeAutomationDevices", storagePath=os.path.join(self.directory, "devices", "devices.sen"), readOnly=False)
        assert storage.open() == True

        return storage

    def create_manager(self, storage: ElementStorage = None, managerClass: type = HomeAutomationDeviceManager):
        """
            method used for create a manager without device, it keeps its events in receivedEvents (storage: None for the memory of the program)
        """
        if storage is None:
            storage = ElementStorage(readOnly=False)

        manager = managerClass(managerName="devices", logFilePath=os.path.join(self.directory, "logs", "devices.log"), readOnly=False)
        manager.on_event = self.receivedEvents.append
        assert manager.open(storage) == True

        return manager

    def create_domicile(self, storage: ElementStorage = None, managerClass: type = HomeAutomationDeviceManager):
        """
            method used for create a manager with a lamp and a relay which answer
        """
        manager = self.create_manager(storage, managerClass)
        self.lamp = self.create_lamp()
        self.relay = self.create_relay()

        for device in [self.lamp, self.relay]:
            assert manager.add_device(device) == True
            assert manager.set_device_reachable(device.uuid) == True

        self.receivedEvents.clear()

        return manager

    def get_events_names(self):
        """
            method used for get the names of the classes of the received events, then forget them
        """
        names = [type(event).__name__ for event in self.receivedEvents]
        self.receivedEvents.clear()

        return names
