"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedRefreshSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshSystem
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "failed refresh system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh system error",
        "classDescription": "class contained all basic information/functinality of a failed refresh system error"
    }
