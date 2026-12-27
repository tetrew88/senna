"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedResetSennaHostTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSennaHostTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSennaHostTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSennaHostTimeToLive
    target = SennaHostTarget()
    mothers = (FailedResetHostTimeToLive, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "failed reset senna host time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset senna host time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset senna host time to live error"
    }
