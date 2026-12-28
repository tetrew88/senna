"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedCloneSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedCloneProcess, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed clone senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone senna process error",
        "classDescription": "class contained all basic information/functinality of a failed clone senna process error"
    }
