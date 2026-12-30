"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.homeAutomationDeviceLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceLifeCycleError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassLifeCycleError, HomeAutomationDeviceError)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleError",
        "event": "home automation device life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device life cycle error",
        "classDescription": "class contained all basic information/functinality of all home automation device life cycle error of the core"
    }
