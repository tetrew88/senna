"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceEvent, ClassError)
    defaultValues = {
        "eventType": "homeAutomationDeviceError",
        "event": "home automation device error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device error",
        "classDescription": "class contained all basic information/functinality of all home automation device error of the core"
    }
