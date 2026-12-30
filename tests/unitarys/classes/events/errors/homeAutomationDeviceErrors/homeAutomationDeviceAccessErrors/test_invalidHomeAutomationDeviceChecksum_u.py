"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.invalidHomeAutomationDeviceChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidHomeAutomationDeviceChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidHomeAutomationDeviceChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidHomeAutomationDeviceChecksum
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceAccessError",
        "event": "invalid home automation device checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid home automation device checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid home automation device checksum error"
    }
