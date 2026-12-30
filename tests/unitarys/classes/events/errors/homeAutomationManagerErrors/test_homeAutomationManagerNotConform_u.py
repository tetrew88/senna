"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerNotConform
    target = HomeAutomationManagerTarget()
    mothers = (ClassNotConform, HomeAutomationManagerError)
    defaultValues = {
        "eventType": "homeAutomationManagerError",
        "event": "home automation manager not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of home automation manager not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation manager not conform error"
    }