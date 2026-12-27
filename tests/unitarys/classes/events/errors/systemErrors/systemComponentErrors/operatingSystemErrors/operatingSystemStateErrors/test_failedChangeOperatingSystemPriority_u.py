"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeOperatingSystemPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeOperatingSystemPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeOperatingSystemPriority
    target = OperatingSystemTarget()
    mothers = (FailedChangeSystemComponentPriority, OperatingSystemStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "operatingSystemStateError",
        "event": "failed change operating system priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change operating system priority error",
        "classDescription": "class contained all basic information/functinality of a failed change operating system priority error"
    }
