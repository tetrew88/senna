"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerEvent, ClassError)
    defaultValues = {
        "eventType": "homeAutomationManagerError",
        "event": "home automation manager error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager error",
        "classDescription": "class contained all basic information/functinality of all home automation manager error of the core"
    }