"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.homeAutomationDeviceValueLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueLifeCycleError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassLifeCycleError, HomeAutomationDeviceValueError)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleError",
        "event": "home automation device value life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device value life cycle error",
        "classDescription": "class contained all basic information/functinality of all home automation device value life cycle error of the core"
    }
