"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessRestartLimitReached import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessRestartLimitReached_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessRestartLimitReached
    target = ExternalProcessTarget()
    mothers = (ProcessRestartLimitReached, ExternalProcessOperationError)
    defaultValues = {
        "restartCount": 0,
        "restartPeriod": 0.0,
        "processAction": "restart",
        "eventType": "externalProcessOperationError",
        "event": "external process restart limit reached",
        "eventCode": 500,
        "eventLevel": 3,
        "description": "instance of external process restart limit reached error",
        "classDescription": "class contained all basic information/functinality of an external process restart limit reached error"
    }
