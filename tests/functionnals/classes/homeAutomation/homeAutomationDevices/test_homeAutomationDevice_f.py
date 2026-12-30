"""extra import"""
import os
import tempfile
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotReachable import HomeAutomationDeviceNotReachable
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnreachable import HomeAutomationDeviceUnreachable
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueConfirmed import HomeAutomationDeviceValueConfirmed
from classes.messages.message import Message
from classes.registries.classRegistry import ClassRegistry

class GardenPump(HomeAutomationDevice):
    """
        example of mod: a pump which knows its flow
    """
    @property
    def flow(self):
        return self.extraData.get("flow", 0)


class ColorValue(HomeAutomationDeviceValue):
    """
        example of mod: a color like "#ff8800"
    """
    @staticmethod
    def check_value_type_conformity(value):
        return type(value) is str and len(value) == 7 and value.startswith("#")


class Test_homeAutomationDevice_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDevice

            test scenarios:
                1. A device is created, answers, does not answer anymore, then changes its protocol
                2. A device is saved in a file, then loaded after a restart
                3. A device is sent to an other program in a signed message
                4. A program searches the relay which opens the door
                5. A mod adds its own device, the registry builds it again with its class
                6. The user changes the brightness of a lamp, the protocol sends the value and the lamp answers
                7. A page shows all the values that the user can change, the settings apart
                8. A device with a value of a mod is sent to an other program
                9. The events tell what happens to a lamp, an other program reads them
    """

    def create_lamp(self):
        """
            method used for create a lamp with its values
        """
        return HomeAutomationDevice(homeAutomationDeviceName="ceiling", homeAutomationDeviceValues=[
            HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="switch", homeAutomationDeviceValueConfirmed=False, homeAutomationDeviceValueIsWritable=True, readOnly=False),
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceNumberValueUnit="%", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False),
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="fadeDuration", homeAutomationDeviceNumberValueUnit="s", homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueIsAdvanced=True, readOnly=False),
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="power", homeAutomationDeviceNumberValueUnit="W", readOnly=False)
        ], readOnly=False)

    def test_functional_brightness_of_a_lamp(self):
        lamp = self.create_lamp()
        assert lamp.request_value("switch", True) == True
        assert lamp.request_value("brightness", 50) == True

        # the protocol reads what it must send, then the lamp answers
        orders = {value.homeAutomationDeviceValueKey: value.homeAutomationDeviceValueRequested for value in lamp.get_waiting_values()}
        assert orders == {"switch": True, "brightness": 50}
        for key, content in orders.items():
            assert lamp.confirm_value(key, content) == True

        assert lamp.get_waiting_values() == []
        assert lamp.get_value("switch").is_on() == True
        assert lamp.get_value("brightness").homeAutomationDeviceValueConfirmed == 50

    def test_functional_page_of_the_values(self):
        writableValues = self.create_lamp().get_writable_values()
        assert [value.homeAutomationDeviceValueKey for value in writableValues if value.homeAutomationDeviceValueIsAdvanced == False] == ["switch", "brightness"]
        assert [value.homeAutomationDeviceValueKey for value in writableValues if value.homeAutomationDeviceValueIsAdvanced] == ["fadeDuration"]

    def test_functional_value_of_a_mod(self):
        lamp = self.create_lamp()
        assert lamp.add_value(ColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueIsWritable=True, readOnly=False)) == True
        assert lamp.request_value("color", "red") == False
        assert lamp.request_value("color", "#ff0000") == True

        received = HomeAutomationDevice.__init_from_bytes__(lamp.to_bytes())
        assert received == lamp
        assert received.checksum == lamp.checksum
        assert type(received.get_value("color")) is ColorValue
        assert received.get_value("color").homeAutomationDeviceValueRequested == "#ff0000"

    def test_functional_events_of_a_lamp(self):
        lamp = self.create_lamp()
        lamp.confirm_value("brightness", 20)
        lamp.request_value("brightness", 50)
        lamp.confirm_value("brightness", 50)

        event = HomeAutomationDeviceValueConfirmed(readOnly=False)
        assert event.set_change(lamp.get_value("brightness"), 20, 50) == True
        assert event.set_device(lamp) == True

        received = HomeAutomationDeviceValueConfirmed.__init_from_json__(event.to_json())
        assert (received.targetHomeAutomationDeviceName, received.targetHomeAutomationDeviceValueKey) == ("ceiling", "brightness")
        assert (received.oldValue, received.newValue) == (20, 50)

        # the lamp is unplugged: the event tells it, then an order fails
        lamp.set_unreachable()
        event = HomeAutomationDeviceUnreachable(readOnly=False)
        assert event.set_target_from_instance(lamp) == True
        assert (event.targetHomeAutomationDeviceName, event.stateName, event.oldState, event.newState) == ("ceiling", "homeAutomationDeviceIsReachable", "True", "False")

        with self.assertRaises(HomeAutomationDeviceNotReachable) as context:
            raise HomeAutomationDeviceNotReachable(homeAutomationDeviceValueKey="brightness")
        assert context.exception.homeAutomationDeviceAction == "sendOrder"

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
