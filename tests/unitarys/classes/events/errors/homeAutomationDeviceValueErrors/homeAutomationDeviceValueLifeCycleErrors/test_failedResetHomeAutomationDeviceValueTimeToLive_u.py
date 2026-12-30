"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedResetHomeAutomationDeviceValueTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetHomeAutomationDeviceValueTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetHomeAutomationDeviceValueTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetHomeAutomationDeviceValueTimeToLive
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleError",
        "event": "failed reset home automation device value time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset home automation device value time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset home automation device value time to live error"
    }
