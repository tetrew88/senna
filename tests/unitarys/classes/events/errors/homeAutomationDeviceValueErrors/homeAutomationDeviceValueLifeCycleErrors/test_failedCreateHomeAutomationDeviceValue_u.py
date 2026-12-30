"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedCreateHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleError",
        "event": "failed create home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed create home automation device value error"
    }
