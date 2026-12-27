"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedUpdateNetworkMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitorTimeToLive
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "failed update network monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor time to live error"
    }
