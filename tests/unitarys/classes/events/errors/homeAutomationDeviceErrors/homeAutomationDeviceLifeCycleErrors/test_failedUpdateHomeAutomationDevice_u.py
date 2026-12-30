"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedUpdateHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "failed update home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device error"
    }
