"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedUpdateNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitor, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "failed update network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor error"
    }
