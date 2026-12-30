"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.failedCheckHomeAutomationDeviceValueChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDeviceValueChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceValueChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceValueChecksum
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceValueAccessError",
        "event": "failed check home automation device value checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device value checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device value checksum error"
    }
