"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedChangeApplicationPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeApplicationPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeApplicationPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeApplicationPriority
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "applicationStateError",
        "event": "failed change application priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change application priority error",
        "classDescription": "class contained all basic information/functinality of a failed change application priority error"
    }
