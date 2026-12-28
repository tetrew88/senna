"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStateError
    target = SennaProcessTarget()
    mothers = (ProcessStateError, SennaProcessError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaProcessStateError",
        "event": "senna process state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process state error",
        "classDescription": "class contained all basic information/functinality of all senna process state error of the core"
    }
