"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedResetHomeAutomationDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetHomeAutomationDeviceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetHomeAutomationDeviceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetHomeAutomationDeviceTimeToLive
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "failed reset home automation device time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset home automation device time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset home automation device time to live error"
    }
