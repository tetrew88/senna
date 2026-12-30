"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.homeAutomationManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerLifeCycleError
    target = HomeAutomationManagerTarget()
    mothers = (ClassLifeCycleError, HomeAutomationManagerError)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "home automation manager life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation manager life cycle error",
        "classDescription": "class contained all basic information/functinality of all home automation manager life cycle error of the core"
    }