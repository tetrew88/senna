"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedUpdateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "failed update home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager error"
    }