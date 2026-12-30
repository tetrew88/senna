"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedCreateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "failed create home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed create home automation manager error"
    }