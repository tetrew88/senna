"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessProtected import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessProtected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessProtected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessProtected
    target = SennaProcessTarget()
    mothers = (ProcessProtected, SennaProcessOperationError)
    defaultValues = {
        "processAction": "",
        "eventType": "sennaProcessOperationError",
        "event": "senna process protected",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna process protected error",
        "classDescription": "class contained all basic information/functinality of a senna process protected error"
    }
