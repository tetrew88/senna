"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.failedCheckHomeAutomationDeviceChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDeviceChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceChecksum
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceAccessError",
        "event": "failed check home automation device checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device checksum error"
    }
