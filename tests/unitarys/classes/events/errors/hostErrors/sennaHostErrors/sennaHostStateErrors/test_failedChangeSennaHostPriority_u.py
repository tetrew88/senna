"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedChangeSennaHostPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSennaHostPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSennaHostPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSennaHostPriority
    target = SennaHostTarget()
    mothers = (FailedChangeHostPriority, SennaHostStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "sennaHostStateError",
        "event": "failed change senna host priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change senna host priority error",
        "classDescription": "class contained all basic information/functinality of a failed change senna host priority error"
    }
