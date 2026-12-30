"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceAttributeNotConform
    target = HomeAutomationDeviceTarget()
    mothers = (ClassAttributeNotConform, HomeAutomationDeviceError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "homeAutomationDeviceError",
        "event": "home automation device attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of home automation device attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device attribute not conform error"
    }
