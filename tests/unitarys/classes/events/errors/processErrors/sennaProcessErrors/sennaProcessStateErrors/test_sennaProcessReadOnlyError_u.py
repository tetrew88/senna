"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessReadOnlyError
    target = SennaProcessTarget()
    mothers = (ProcessReadOnlyError, SennaProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateError",
        "event": "senna process read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna process read only error",
        "classDescription": "class contained all basic information/functinality of a senna process read only error"
    }
