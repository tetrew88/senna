"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import *
from tests.commons.commonDeviceTests_u import *

class Test_sensor_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the Sensor

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                is recent
    """

    coreClass = Sensor

    def test_is_recent(self):
        sensor = self.coreClass(readOnly=False)
        assert sensor.is_recent(60) == False
        sensor.homeAutomationDeviceLastSeenDatetime = datetime.now(timezone.utc) - timedelta(seconds=30)
        assert (sensor.is_recent(60), sensor.is_recent(10), sensor.is_recent("60")) == (True, False, False)
