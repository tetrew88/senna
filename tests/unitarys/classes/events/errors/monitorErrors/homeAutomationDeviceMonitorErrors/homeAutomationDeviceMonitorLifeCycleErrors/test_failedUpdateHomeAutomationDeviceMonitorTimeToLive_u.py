"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedUpdateHomeAutomationDeviceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorTimeToLive
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, HomeAutomationDeviceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleError",
        "event": "failed update home automation device monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device monitor time to live error"
    }
