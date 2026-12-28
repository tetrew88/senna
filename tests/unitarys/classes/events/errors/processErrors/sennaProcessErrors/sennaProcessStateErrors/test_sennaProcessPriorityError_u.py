"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessPriorityError
    target = SennaProcessTarget()
    mothers = (ProcessPriorityError, SennaProcessStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "sennaProcessStateError",
        "event": "senna process priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna process priority error",
        "classDescription": "class contained all basic information/functinality of a senna process priority error"
    }
