"""extra import"""
import os
import tempfile
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.messages.message import Message
from classes.registries.classRegistry import ClassRegistry

class GardenPump(HomeAutomationDevice):
    """
        example of mod: a pump which knows its flow
    """
    @property
    def flow(self):
        return self.extraData.get("flow", 0)


class Test_homeAutomationDevice_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDevice

            test scenarios:
                1. A device is created, answers, does not answer anymore, then changes its protocol
                2. A device is saved in a file, then loaded after a restart
                3. A device is sent to an other program in a signed message
                4. A program searches the relay which opens the door
                5. A mod adds its own device, the registry builds it again with its class
    """

    def test_functional_life_of_a_device(self):
        device = HomeAutomationDevice(homeAutomationDeviceName="ceiling", homeAutomationDevicePlaceId="kitchen", homeAutomationDeviceProtocolName="simulated", readOnly=False)
        uuid = device.uuid

        # a new device has not been seen yet
        assert device.homeAutomationDeviceIsReachable == False
        assert device.set_reachable() == True
        assert device.homeAutomationDeviceIsReachable == True
        assert device.set_unreachable() == True
        assert device.homeAutomationDeviceIsReachable == False

        # the lamp is replaced by a Z-Wave one: the device stays the same
        device.homeAutomationDeviceProtocolName = "zwave"
        assert (device.uuid, device.homeAutomationDeviceName, device.homeAutomationDeviceProtocolName) == (uuid, "ceiling", "zwave")

    def test_functional_saved_device(self):
        device = HomeAutomationDevice(homeAutomationDeviceName="plafond été", homeAutomationDevicePlaceId="cuisine", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceIsReachable=True)

        with tempfile.TemporaryDirectory() as folder:
            filePath = os.path.join(folder, "device.json")

            with open(filePath, "w", encoding="utf-8") as file:
                file.write(device.to_json())
            with open(filePath, "r", encoding="utf-8") as file:
                loaded = HomeAutomationDevice.__init_from_json__(file.read())

        assert loaded == device
        assert loaded.uuid == device.uuid
        assert loaded.homeAutomationDeviceName == "plafond été"

    def test_functional_device_sent_to_an_other_program(self):
        secretKey = Message.create_secret_key()
        registry = ClassRegistry()
        device = HomeAutomationDevice(homeAutomationDeviceName="ceiling", homeAutomationDevicePlaceId="kitchen", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceIsReachable=True)

        message = Message(messageSender="engine", messageRecipient="system", messageSubject="device", readOnly=False)
        assert message.set_content_from_instance(device, registry) == True
        assert message.sign(secretKey) == True

        received = Message.__init_from_bytes__(message.to_bytes())
        assert received.check_signature(secretKey) == True
        receivedDevice = received.create_content_instance(registry, HomeAutomationDevice)
        assert type(receivedDevice) is HomeAutomationDevice
        assert receivedDevice == device

    def test_functional_search_with_the_role(self):
        relay = HomeAutomationDevice(homeAutomationDeviceName="relay 1", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_DOOR_OPENING, homeAutomationDeviceIsReachable=True)
        brokenRelay = HomeAutomationDevice(homeAutomationDeviceName="relay 2", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_DOOR_OPENING)
        lamp = HomeAutomationDevice(homeAutomationDeviceName="lamp", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_LIGHTING, homeAutomationDeviceIsReachable=True)
        # a role which is not in the proposed ones
        feeder = HomeAutomationDevice(homeAutomationDeviceName="feeder", homeAutomationDeviceRole="feeding of the cat", homeAutomationDeviceIsReachable=True)
        devices = [relay, brokenRelay, lamp, feeder]

        assert [device for device in devices if device.has_role(HOME_AUTOMATION_ROLE_DOOR_OPENING) and device.is_usable()] == [relay]
        assert [device for device in devices if device.has_role("feeding of the cat")] == [feeder]

    def test_functional_device_of_a_mod(self):
        registry = ClassRegistry(readOnly=False)
        assert registry.register_class(GardenPump) == True
        pump = GardenPump(homeAutomationDeviceName="pump", homeAutomationDevicePlaceId="garden", extraData={"flow": 12})

        rebuilt = registry.create_instance_from_dict(pump.to_dict(), registry.get_class_name(pump), HomeAutomationDevice)
        assert type(rebuilt) is GardenPump
        assert (rebuilt.flow, rebuilt.homeAutomationDevicePlaceId) == (12, "garden")
