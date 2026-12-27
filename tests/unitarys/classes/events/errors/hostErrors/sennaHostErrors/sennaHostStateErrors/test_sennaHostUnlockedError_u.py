"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostUnlockedError
    target = SennaHostTarget()
    mothers = (HostUnlockedError, SennaHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateError",
        "event": "senna host unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna host unlocked error",
        "classDescription": "class contained all basic information/functinality of a senna host unlocked error"
    }
