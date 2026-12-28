"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessError
    target = SennaProcessTarget()
    mothers = (SennaProcessEvent, ProcessError)
    defaultValues = {
        "eventType": "sennaProcessError",
        "event": "senna process error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process error",
        "classDescription": "class contained all basic information/functinality of all senna process error of the core"
    }
