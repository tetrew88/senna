"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedChangeSennaProcessPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSennaProcessPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSennaProcessPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSennaProcessPriority
    target = SennaProcessTarget()
    mothers = (FailedChangeProcessPriority, SennaProcessStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "sennaProcessStateError",
        "event": "failed change senna process priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change senna process priority error",
        "classDescription": "class contained all basic information/functinality of a failed change senna process priority error"
    }
