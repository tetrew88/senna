"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueAccessError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassAccessError, HomeAutomationDeviceValueError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceValueAccessError",
        "event": "home automation device value access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device value access error",
        "classDescription": "class contained all basic information/functinality of all home automation device value access error of the core"
    }
