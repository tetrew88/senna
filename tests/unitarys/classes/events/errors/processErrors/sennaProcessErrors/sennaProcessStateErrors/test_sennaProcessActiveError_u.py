"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessActiveError
    target = SennaProcessTarget()
    mothers = (ProcessActiveError, SennaProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateError",
        "event": "senna process active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna process active error",
        "classDescription": "class contained all basic information/functinality of a senna process active error"
    }
