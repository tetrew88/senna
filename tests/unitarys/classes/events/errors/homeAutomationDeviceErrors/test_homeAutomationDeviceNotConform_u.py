"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceNotConform
    target = HomeAutomationDeviceTarget()
    mothers = (ClassNotConform, HomeAutomationDeviceError)
    defaultValues = {
        "eventType": "homeAutomationDeviceError",
        "event": "home automation device not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of home automation device not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device not conform error"
    }
