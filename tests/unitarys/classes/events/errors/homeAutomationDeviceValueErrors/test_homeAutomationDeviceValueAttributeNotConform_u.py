"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueAttributeNotConform
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassAttributeNotConform, HomeAutomationDeviceValueError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "homeAutomationDeviceValueError",
        "event": "home automation device value attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of home automation device value attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device value attribute not conform error"
    }
