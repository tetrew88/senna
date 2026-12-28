"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedInitializeSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedInitializeProcess, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed initialize senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize senna process error",
        "classDescription": "class contained all basic information/functinality of a failed initialize senna process error"
    }
