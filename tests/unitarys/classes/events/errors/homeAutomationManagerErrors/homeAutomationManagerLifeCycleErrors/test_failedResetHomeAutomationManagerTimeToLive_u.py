"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedResetHomeAutomationManagerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetHomeAutomationManagerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetHomeAutomationManagerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetHomeAutomationManagerTimeToLive
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "failed reset home automation manager time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset home automation manager time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset home automation manager time to live error"
    }