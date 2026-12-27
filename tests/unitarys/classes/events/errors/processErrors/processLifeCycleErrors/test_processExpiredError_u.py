"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.processExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessExpiredError
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "process expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of process expired error",
        "classDescription": "class contained all basic information/functinality of a process expired error"
    }
