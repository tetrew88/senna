"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.homeAutomationDeviceAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceAccessDenied
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceAccessError",
        "event": "home automation device access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of home automation device access denied error",
        "classDescription": "class contained all basic information/functinality of a home automation device access denied error"
    }
