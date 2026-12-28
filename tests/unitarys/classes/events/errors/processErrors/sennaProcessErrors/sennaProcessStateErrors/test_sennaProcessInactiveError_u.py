"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessInactiveError
    target = SennaProcessTarget()
    mothers = (ProcessInactiveError, SennaProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateError",
        "event": "senna process inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna process inactive error",
        "classDescription": "class contained all basic information/functinality of a senna process inactive error"
    }
