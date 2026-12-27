"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedUpdateSennaHostTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHostTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHostTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHostTimeToLive
    target = SennaHostTarget()
    mothers = (FailedUpdateHostTimeToLive, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "failed update senna host time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host time to live error"
    }
