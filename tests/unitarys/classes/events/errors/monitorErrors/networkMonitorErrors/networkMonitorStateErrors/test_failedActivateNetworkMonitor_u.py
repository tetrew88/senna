"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedActivateNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedActivateMonitor, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateError",
        "event": "failed activate network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate network monitor error"
    }
