"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.homeAutomationDeviceAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceAccessError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassAccessError, HomeAutomationDeviceError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceAccessError",
        "event": "home automation device access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device access error",
        "classDescription": "class contained all basic information/functinality of all home automation device access error of the core"
    }
