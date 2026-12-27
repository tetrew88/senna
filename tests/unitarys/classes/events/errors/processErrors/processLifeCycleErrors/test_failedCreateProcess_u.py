"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedCreateProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProcess
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "failed create process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create process error",
        "classDescription": "class contained all basic information/functinality of a failed create process error"
    }
