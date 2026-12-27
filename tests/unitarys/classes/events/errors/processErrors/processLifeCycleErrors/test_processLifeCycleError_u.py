"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.processLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessLifeCycleError
    target = ProcessTarget()
    mothers = (ClassLifeCycleError, ProcessError)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "process life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process life cycle error",
        "classDescription": "class contained all basic information/functinality of all process life cycle error of the core"
    }
