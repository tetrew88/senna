"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedUpdateSennaProcessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcessTimeToLive
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcessTimeToLive, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed update senna process time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process time to live error"
    }
