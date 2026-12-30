"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedCreateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "failed create home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed create home automation device error"
    }
