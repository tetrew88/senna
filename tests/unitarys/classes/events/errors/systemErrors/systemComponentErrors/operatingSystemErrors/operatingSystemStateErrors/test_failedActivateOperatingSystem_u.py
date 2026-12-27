"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedActivateOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedActivateSystemComponent, OperatingSystemStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateError",
        "event": "failed activate operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate operating system error",
        "classDescription": "class contained all basic information/functinality of a failed activate operating system error"
    }
