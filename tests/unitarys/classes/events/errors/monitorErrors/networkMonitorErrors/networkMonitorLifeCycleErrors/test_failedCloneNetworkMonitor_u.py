"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedCloneNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedCloneMonitor, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "failed clone network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone network monitor error"
    }
