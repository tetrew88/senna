"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedInitializeHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "failed initialize home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed initialize home automation device error"
    }
