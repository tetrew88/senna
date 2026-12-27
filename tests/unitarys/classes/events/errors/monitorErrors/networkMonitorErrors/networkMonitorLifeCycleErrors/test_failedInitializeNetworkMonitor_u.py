"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedInitializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedInitializeMonitor, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "failed initialize network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize network monitor error"
    }
