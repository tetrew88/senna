"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystem
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "failed update system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system error",
        "classDescription": "class contained all basic information/functinality of a failed update system error"
    }
