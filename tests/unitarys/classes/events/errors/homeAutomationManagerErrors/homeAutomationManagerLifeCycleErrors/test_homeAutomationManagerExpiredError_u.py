"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.homeAutomationManagerExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerExpiredError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "home automation manager expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of home automation manager expired error",
        "classDescription": "class contained all basic information/functinality of a home automation manager expired error"
    }