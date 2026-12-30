"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.failedInspectHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationDeviceValueAccessError",
        "event": "failed inspect home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed inspect home automation device value error"
    }
