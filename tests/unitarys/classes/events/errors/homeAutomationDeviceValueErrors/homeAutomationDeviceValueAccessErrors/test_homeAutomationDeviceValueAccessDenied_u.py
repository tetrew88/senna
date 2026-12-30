"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueAccessDenied
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceValueAccessError",
        "event": "home automation device value access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of home automation device value access denied error",
        "classDescription": "class contained all basic information/functinality of a home automation device value access denied error"
    }
