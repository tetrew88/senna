"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.homeAutomationDeviceValueExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueExpiredError
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleError",
        "event": "home automation device value expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of home automation device value expired error",
        "classDescription": "class contained all basic information/functinality of a home automation device value expired error"
    }
