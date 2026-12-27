"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedLockOperatingSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockOperatingSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockOperatingSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockOperatingSystem
    target = OperatingSystemTarget()
    mothers = (FailedLockSystemComponent, OperatingSystemStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateError",
        "event": "failed lock operating system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock operating system error",
        "classDescription": "class contained all basic information/functinality of a failed lock operating system error"
    }
