"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedUpdateNetworkServerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServerTimeToLive
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "failed update network server time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update network server time to live error"
    }
