"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueNotConform
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassNotConform, HomeAutomationDeviceValueError)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueError",
        "event": "home automation device value not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of home automation device value not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device value not conform error"
    }
