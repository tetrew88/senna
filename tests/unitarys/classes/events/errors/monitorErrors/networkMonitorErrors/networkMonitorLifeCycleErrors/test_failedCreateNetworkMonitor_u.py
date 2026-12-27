"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedCreateNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedCreateMonitor, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "failed create network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create network monitor error"
    }
