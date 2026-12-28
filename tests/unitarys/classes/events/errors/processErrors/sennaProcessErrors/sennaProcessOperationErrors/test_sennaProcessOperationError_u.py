"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessOperationError
    target = SennaProcessTarget()
    mothers = (ProcessOperationError, SennaProcessOperationEvent, SennaProcessError)
    defaultValues = {
        "processAction": "",
        "eventType": "sennaProcessOperationError",
        "event": "senna process operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process operation error",
        "classDescription": "class contained all basic information/functinality of all senna process operation error of the core"
    }
