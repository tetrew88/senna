"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostActiveError
    target = SennaHostTarget()
    mothers = (HostActiveError, SennaHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateError",
        "event": "senna host active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna host active error",
        "classDescription": "class contained all basic information/functinality of a senna host active error"
    }
