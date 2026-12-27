"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedResetNetworkServerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetNetworkServerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetNetworkServerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetNetworkServerTimeToLive
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "failed reset network server time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset network server time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset network server time to live error"
    }
