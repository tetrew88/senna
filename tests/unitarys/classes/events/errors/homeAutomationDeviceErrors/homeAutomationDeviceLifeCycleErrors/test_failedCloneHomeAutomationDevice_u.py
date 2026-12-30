"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedCloneHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "failed clone home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed clone home automation device error"
    }
