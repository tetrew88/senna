"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedResetProtocolTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProtocolTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProtocolTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProtocolTimeToLive
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "failed reset protocol time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset protocol time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset protocol time to live error"
    }