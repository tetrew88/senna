"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedRefreshSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedRefreshProcess, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed refresh senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh senna process error",
        "classDescription": "class contained all basic information/functinality of a failed refresh senna process error"
    }
