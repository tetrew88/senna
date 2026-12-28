"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessUnlockedError
    target = SennaProcessTarget()
    mothers = (ProcessUnlockedError, SennaProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateError",
        "event": "senna process unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna process unlocked error",
        "classDescription": "class contained all basic information/functinality of a senna process unlocked error"
    }
