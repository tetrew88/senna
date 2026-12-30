"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedInitializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "failed initialize home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed initialize home automation manager error"
    }