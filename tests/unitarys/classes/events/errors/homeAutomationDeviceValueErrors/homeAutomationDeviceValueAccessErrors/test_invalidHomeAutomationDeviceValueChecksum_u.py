"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.invalidHomeAutomationDeviceValueChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidHomeAutomationDeviceValueChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidHomeAutomationDeviceValueChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidHomeAutomationDeviceValueChecksum
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceValueAccessError",
        "event": "invalid home automation device value checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid home automation device value checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid home automation device value checksum error"
    }
