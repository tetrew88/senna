"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedUpdateHomeAutomationDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceTimeToLive
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "failed update home automation device time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device time to live error"
    }
