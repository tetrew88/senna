"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.failedCloneHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleError",
        "event": "failed clone home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed clone home automation device value error"
    }
