"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessTimeout import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTimeout_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTimeout

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTimeout
    target = SennaProcessTarget()
    mothers = (ProcessTimeout, SennaProcessOperationError)
    defaultValues = {
        "waitedSeconds": 0.0,
        "processAction": "",
        "eventType": "sennaProcessOperationError",
        "event": "senna process timeout",
        "eventCode": 408,
        "eventLevel": 2,
        "description": "instance of senna process timeout error",
        "classDescription": "class contained all basic information/functinality of a senna process timeout error"
    }
