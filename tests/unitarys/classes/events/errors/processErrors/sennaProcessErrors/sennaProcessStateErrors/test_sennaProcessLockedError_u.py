"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessLockedError
    target = SennaProcessTarget()
    mothers = (ProcessLockedError, SennaProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateError",
        "event": "senna process locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of senna process locked error",
        "classDescription": "class contained all basic information/functinality of a senna process locked error"
    }
