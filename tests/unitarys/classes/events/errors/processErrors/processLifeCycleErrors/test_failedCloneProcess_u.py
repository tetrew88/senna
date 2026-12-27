"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedCloneProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProcess
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "failed clone process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone process error",
        "classDescription": "class contained all basic information/functinality of a failed clone process error"
    }
