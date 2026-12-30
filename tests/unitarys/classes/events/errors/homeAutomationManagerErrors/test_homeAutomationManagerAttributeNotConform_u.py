"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerAttributeNotConform
    target = HomeAutomationManagerTarget()
    mothers = (ClassAttributeNotConform, HomeAutomationManagerError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "homeAutomationManagerError",
        "event": "home automation manager attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of home automation manager attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation manager attribute not conform error"
    }