"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedResetHomeAutomationDeviceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetHomeAutomationDeviceMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetHomeAutomationDeviceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetHomeAutomationDeviceMonitorTimeToLive
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, HomeAutomationDeviceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleError",
        "event": "failed reset home automation device monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset home automation device monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset home automation device monitor time to live error"
    }
