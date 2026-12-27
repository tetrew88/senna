"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedResetProcessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProcessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProcessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProcessTimeToLive
    target = ProcessTarget()
    mothers = (ProcessLifeCycleError,)
    defaultValues = {
        "eventType": "processLifeCycleError",
        "event": "failed reset process time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset process time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset process time to live error"
    }
