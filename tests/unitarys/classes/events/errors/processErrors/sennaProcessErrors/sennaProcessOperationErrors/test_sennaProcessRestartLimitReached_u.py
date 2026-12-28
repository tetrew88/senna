"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessRestartLimitReached import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessRestartLimitReached_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessRestartLimitReached
    target = SennaProcessTarget()
    mothers = (ProcessRestartLimitReached, SennaProcessOperationError)
    defaultValues = {
        "restartCount": 0,
        "restartPeriod": 0.0,
        "processAction": "restart",
        "eventType": "sennaProcessOperationError",
        "event": "senna process restart limit reached",
        "eventCode": 500,
        "eventLevel": 3,
        "description": "instance of senna process restart limit reached error",
        "classDescription": "class contained all basic information/functinality of a senna process restart limit reached error"
    }
