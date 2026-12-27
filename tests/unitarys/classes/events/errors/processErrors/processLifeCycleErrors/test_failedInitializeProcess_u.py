"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedInitializeProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProcess
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "failed initialize process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize process error",
        "classDescription": "class contained all basic information/functinality of a failed initialize process error"
    }
