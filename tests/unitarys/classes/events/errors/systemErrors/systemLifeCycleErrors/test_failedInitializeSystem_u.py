"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedInitializeSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSystem
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "failed initialize system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize system error",
        "classDescription": "class contained all basic information/functinality of a failed initialize system error"
    }
