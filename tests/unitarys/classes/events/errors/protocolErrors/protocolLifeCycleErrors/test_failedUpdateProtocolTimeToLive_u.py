"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedUpdateProtocolTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolTimeToLive
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "failed update protocol time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol time to live error"
    }