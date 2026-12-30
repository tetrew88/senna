"""extra import"""
import threading
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import *
from tests.commons.testHelpers.testDevices import *

class Test_homeAutomationDeviceManager_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceManager

            heritage:
                DevicesTests

            test scenarios:
                1. An address and a secret content are never in the log, the events, the manager or the file
                2. An old order is never done after a restart
                3. An error of on_event does not stop the manager
                4. Contents asked and confirmed by several threads
    """

    def test_security_private_informations(self):
        manager = self.create_domicile(self.create_file_storage())
        relay = self.relay.uuid
        manager.request_value(relay, "code", RELAY_CODE)
        manager.request_value(relay, "code", RELAY_CODE * 1000)
        manager.confirm_value(relay, "code", RELAY_CODE)
        manager.confirm_value(relay, "code", "other")
        manager.request_value(relay, "code", RELAY_CODE)
        manager.cancel_request(relay, "code")
        manager.update_device(relay, {"homeAutomationDeviceAddress": LAMP_ADDRESS, "homeAutomationDeviceName": "gate"})
        manager.update_device(relay, {"homeAutomationDeviceAddress": RELAY_ADDRESS * 100})
        manager.add_device(self.create_lamp())
        manager.save_devices()
        manager.remove_device(relay)
        assert len(self.receivedEvents) >= 10

        with open(manager.logFilePath, encoding=BYTES_ENCODING) as logFile:
            exported = [logFile.read(), str(manager), manager.to_json(), *[event.to_json() for event in self.receivedEvents], *[str(event) for event in self.receivedEvents]]
        with open(os.path.join(self.directory, "devices", "devices.sen"), "rb") as file:
            exported.append(file.read().decode("latin-1"))
        for text in exported:
            for secret in (RELAY_CODE, RELAY_ADDRESS, LAMP_ADDRESS):
                assert secret not in text, secret

    def test_security_old_order(self):
        manager = self.create_domicile(self.create_file_storage())
        assert manager.request_value(self.relay.uuid, "open", True) == True
        assert manager.save_devices() == True
        newManager = self.create_manager(self.create_file_storage())
        assert newManager.get_waiting_devices() == []
        assert newManager.request_value(self.relay.uuid, "open", True) == False

    def test_security_error_of_on_event(self):
        class BrokenManager(HomeAutomationDeviceManager):
            def on_event(self, event):
                raise RuntimeError(RELAY_CODE)

        manager = BrokenManager(logFilePath=os.path.join(self.directory, "devices.log"), readOnly=False)
        assert manager.open(ElementStorage(readOnly=False)) == True
        assert manager.add_device(self.create_lamp()) == True
        assert manager.devicesCount == 1

        with open(manager.logFilePath, encoding=BYTES_ENCODING) as logFile:
            assert RELAY_CODE not in logFile.read()

    def test_security_several_threads(self):
        manager = self.create_domicile()
        errors = []

        def use_lamp(number: int):
            try:
                for content in range(10):
                    assert manager.request_value(self.lamp.uuid, "brightness", content) == True
                    assert manager.confirm_value(self.lamp.uuid, "brightness", content) == True
                    device = HomeAutomationDevice(homeAutomationDeviceName=f"device {number}", readOnly=False)
                    assert manager.add_device(device) == True
                    assert manager.remove_device(device.uuid) == True
            except Exception as error:
                errors.append(error)

        threads = [threading.Thread(target=use_lamp, args=(number,), daemon=True) for number in range(4)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert [thread for thread in threads if thread.is_alive()] == []
        assert (errors, manager.devicesCount, len(manager._elementStorage.read_elements())) == ([], 2, 2)
