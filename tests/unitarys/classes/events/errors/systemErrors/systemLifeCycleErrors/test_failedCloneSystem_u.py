"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCloneSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSystem
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "failed clone system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone system error",
        "classDescription": "class contained all basic information/functinality of a failed clone system error"
    }
