"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueEvent, ClassError)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueError",
        "event": "home automation device value error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value error",
        "classDescription": "class contained all basic information/functinality of all home automation device value error of the core"
    }
