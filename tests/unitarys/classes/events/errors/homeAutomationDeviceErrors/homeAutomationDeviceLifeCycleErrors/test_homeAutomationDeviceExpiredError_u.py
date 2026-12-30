"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.homeAutomationDeviceExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceExpiredError
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "home automation device expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of home automation device expired error",
        "classDescription": "class contained all basic information/functinality of a home automation device expired error"
    }
