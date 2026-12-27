"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostPriorityError
    target = SennaHostTarget()
    mothers = (HostPriorityError, SennaHostStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "sennaHostStateError",
        "event": "senna host priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna host priority error",
        "classDescription": "class contained all basic information/functinality of a senna host priority error"
    }
