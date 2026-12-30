"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.invalidHomeAutomationDeviceMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidHomeAutomationDeviceMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidHomeAutomationDeviceMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidHomeAutomationDeviceMonitorChecksum
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (InvalidMonitorChecksum, HomeAutomationDeviceMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceMonitorAccessError",
        "event": "invalid home automation device monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid home automation device monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid home automation device monitor checksum error"
    }
