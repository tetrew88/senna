"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeOperatingSystemState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeOperatingSystemState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeOperatingSystemState
    target = OperatingSystemTarget()
    mothers = (FailedChangeSystemComponentState, OperatingSystemStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "operatingSystemStateError",
        "event": "failed change operating system state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change operating system state error",
        "classDescription": "class contained all basic information/functinality of a failed change operating system state error"
    }
