"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedDisableOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedDisableSystemComponent, OperatingSystemStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateError",
        "event": "failed disable operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable operating system error",
        "classDescription": "class contained all basic information/functinality of a failed disable operating system error"
    }
