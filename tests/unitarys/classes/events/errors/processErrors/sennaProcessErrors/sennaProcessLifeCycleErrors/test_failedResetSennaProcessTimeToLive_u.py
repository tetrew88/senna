"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedResetSennaProcessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSennaProcessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSennaProcessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSennaProcessTimeToLive
    target = SennaProcessTarget()
    mothers = (FailedResetProcessTimeToLive, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed reset senna process time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset senna process time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset senna process time to live error"
    }
