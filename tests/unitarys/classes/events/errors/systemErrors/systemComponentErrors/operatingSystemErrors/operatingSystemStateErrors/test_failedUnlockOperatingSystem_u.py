"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedUnlockOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedUnlockSystemComponent, OperatingSystemStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateError",
        "event": "failed unlock operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock operating system error",
        "classDescription": "class contained all basic information/functinality of a failed unlock operating system error"
    }
