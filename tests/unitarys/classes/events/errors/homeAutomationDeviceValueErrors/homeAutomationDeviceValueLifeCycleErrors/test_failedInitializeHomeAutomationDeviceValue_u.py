"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedInitializeHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleError",
        "event": "failed initialize home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed initialize home automation device value error"
    }
