"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedRefreshProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshProcess
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "failed refresh process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh process error",
        "classDescription": "class contained all basic information/functinality of a failed refresh process error"
    }
