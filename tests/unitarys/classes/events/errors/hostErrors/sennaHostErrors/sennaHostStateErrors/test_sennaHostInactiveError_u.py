"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostInactiveError
    target = SennaHostTarget()
    mothers = (HostInactiveError, SennaHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateError",
        "event": "senna host inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna host inactive error",
        "classDescription": "class contained all basic information/functinality of a senna host inactive error"
    }
