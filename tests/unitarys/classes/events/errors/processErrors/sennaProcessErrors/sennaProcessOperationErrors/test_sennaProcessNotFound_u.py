"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessNotFound
    target = SennaProcessTarget()
    mothers = (ProcessNotFound, SennaProcessOperationError)
    defaultValues = {
        "processAction": "",
        "eventType": "sennaProcessOperationError",
        "event": "senna process not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of senna process not found error",
        "classDescription": "class contained all basic information/functinality of a senna process not found error"
    }
