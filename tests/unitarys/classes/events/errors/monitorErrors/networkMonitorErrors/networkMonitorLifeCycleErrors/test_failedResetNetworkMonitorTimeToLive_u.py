"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedResetNetworkMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetNetworkMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetNetworkMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetNetworkMonitorTimeToLive
    target = NetworkMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "failed reset network monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset network monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset network monitor time to live error"
    }
