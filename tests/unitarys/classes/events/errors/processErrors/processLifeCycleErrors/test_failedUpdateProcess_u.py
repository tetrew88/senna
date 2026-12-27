"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedUpdateProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcess
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "failed update process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process error",
        "classDescription": "class contained all basic information/functinality of a failed update process error"
    }
